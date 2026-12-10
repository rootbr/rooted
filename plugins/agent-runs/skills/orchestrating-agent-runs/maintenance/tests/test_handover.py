"""Tests of the handover tools: journal_done, queue, checkpoint, the checkpoint hook and its registration.

Run from the skill directory: python3 -m unittest discover -s maintenance/tests -q
"""
import gzip
import importlib.util
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

SKILL = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCRIPTS = os.path.join(SKILL, "scripts")
PLUGIN = os.path.abspath(os.path.join(SKILL, "..", ".."))
HOOK = os.path.join(SCRIPTS, "hook_checkpoint.py")
sys.path.insert(0, SCRIPTS)
import journal_done  # noqa: E402


def load_script(name, module_name):
    # By path: queue.py shares its name with a standard-library module.
    spec = importlib.util.spec_from_file_location(module_name, os.path.join(SCRIPTS, name))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


queue_mod = load_script("queue.py", "agent_runs_queue")
checkpoint_mod = load_script("checkpoint.py", "agent_runs_checkpoint")

# Runs a script as __main__ with the import of fcntl failing, as on a platform without it.
WITHOUT_FCNTL = (
    "import runpy, sys\n"
    "sys.modules['fcntl'] = None\n"
    "script = sys.argv[1]\n"
    "sys.argv = sys.argv[1:]\n"
    "runpy.run_path(script, run_name='__main__')\n"
)

# One writer of the concurrency test: announces itself and waits for the start signal, so both
# writers run at once; then sets its unit to alternating states, and before each write checks that
# its previous write is still in the file, so a lost update shows at once. A pause before each save
# widens the span between read and write, where a lost update happens without the lock.
SET_LOOP = (
    "import importlib.util, json, os, sys, time\n"
    "spec = importlib.util.spec_from_file_location('agent_runs_queue', sys.argv[1])\n"
    "queue = importlib.util.module_from_spec(spec); spec.loader.exec_module(queue)\n"
    "save = queue.save\n"
    "def slow_save(path, q):\n"
    "    time.sleep(0.001)\n"
    "    save(path, q)\n"
    "queue.save = slow_save\n"
    "path, unit, final, go, rounds = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], int(sys.argv[6])\n"
    "open(go + '.' + unit, 'w').close()\n"
    "while not os.path.exists(go):\n"
    "    time.sleep(0.001)\n"
    "states, lost = ('running', 'cut'), 0\n"
    "for i in range(rounds):\n"
    "    if i:\n"
    "        with open(path, encoding='utf-8') as fh:\n"
    "            mine = [u for u in json.load(fh)['units'] if u['id'] == unit][0]\n"
    "        lost += mine['state'] != states[(i - 1) % 2]\n"
    "    queue.main([path, 'set', unit, states[i % 2]])\n"
    "queue.main([path, 'set', unit, final])\n"
    "print(lost)\n"
)


def clean_env(**extra):
    """The process environment without the variables the tools read, git kept to the test repository."""
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("GIT_", "HANDOVER_", "AGENT_RUNS_", "CLAUDE_CONFIG_DIR"))}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    env.update(extra)
    return env


def run(script, *args, cwd=None, stdin="", env=None):
    return subprocess.run([sys.executable, os.path.join(SCRIPTS, script), *args], input=stdin,
                          capture_output=True, text=True, cwd=cwd, env=env or clean_env())


def write_lines(path, records):
    with open(path, "w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec) + "\n")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


class JournalDoneTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.journal = os.path.join(self.dir, "journal.jsonl")
        write_lines(self.journal, [
            {"type": "launched"},
            {"type": "started", "key": "k1", "agentId": "a1", "label": "draft:one", "phase": "Draft"},
            {"type": "started", "key": "k2", "agentId": "a2", "label": "draft:two", "phase": "Draft"},
            {"type": "started", "key": "k3", "agentId": "a3", "label": "verify:one", "phase": "Verify"},
            {"type": "started", "key": "k4", "agentId": "a4", "label": "verify:two", "phase": "Verify"},
            {"type": "result", "key": "k1", "agentId": "a1", "result": {"card": "one"}},
            {"type": "result", "key": "k2", "agentId": "a2", "result": None},
            {"type": "result", "key": "k3", "agentId": "a3", "result": "I cannot help with that."},
        ])

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_counts_and_map(self):
        done, counts = journal_done.collect([self.journal])
        self.assertEqual(set(done), {"draft:one", "verify:one"})
        self.assertEqual(counts["done"], 2)
        self.assertEqual(counts["failed"], 1)
        self.assertEqual(counts["open"], 1)

    def test_drop_strings_and_phase_and_gzip(self):
        gz = self.journal + ".gz"
        with open(self.journal, "rb") as src, gzip.open(gz, "wb") as dst:
            dst.write(src.read())
        done, counts = journal_done.collect([gz], phases=["Verify"], drop_strings=True)
        self.assertEqual(done, {})
        self.assertEqual(counts["strings_dropped"], 1)
        r = run("journal_done.py", gz, "--wrap", "done", "--drop-strings")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(json.loads(r.stdout), {"done": {"draft:one": {"card": "one"}}})
        self.assertIn("1 failed", r.stderr)

    def test_later_journal_wins(self):
        second = os.path.join(self.dir, "j2.jsonl")
        write_lines(second, [
            {"type": "started", "key": "k2", "label": "draft:two", "phase": "Draft"},
            {"type": "result", "key": "k2", "result": {"card": "two"}},
        ])
        done, _ = journal_done.collect([self.journal, second])
        self.assertEqual(done["draft:two"], {"card": "two"})

    def test_lines_without_started_record_exit_2_and_print_nothing(self):
        foreign = os.path.join(self.dir, "foreign.jsonl")
        write_lines(foreign, [{"kind": "spawn", "id": "x"}, {"kind": "finish", "id": "x", "output": {}}])
        r = run("journal_done.py", self.journal, foreign)
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")
        self.assertIn(f"journal_done: {foreign}: lines but no started record; this journal's layout is not the one the script reads", r.stderr)

    def test_empty_file_counts_zero_started_and_exits_0(self):
        empty = os.path.join(self.dir, "empty.jsonl")
        open(empty, "w").close()
        r = run("journal_done.py", empty)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout), {})
        self.assertIn("0 started", r.stderr)


class QueueTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.q = os.path.join(self.dir, "queue.json")

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_next_respects_cap_and_states(self):
        self.assertEqual(run("queue.py", self.q, "init", "--cap", "2").returncode, 0)
        run("queue.py", self.q, "add", "a", "b", "c", "d")
        self.assertEqual(run("queue.py", self.q, "next").stdout.split(), ["a", "b"])
        run("queue.py", self.q, "set", "a", "running", "--wf", "wf_1")
        self.assertEqual(run("queue.py", self.q, "next").stdout.split(), ["b"])
        run("queue.py", self.q, "set", "b", "running", "--wf", "wf_2")
        self.assertEqual(run("queue.py", self.q, "next").stdout.split(), [])
        run("queue.py", self.q, "set", "a", "cut")
        self.assertEqual(run("queue.py", self.q, "next").stdout.split(), ["c"])
        run("queue.py", self.q, "cap", "0")
        self.assertEqual(run("queue.py", self.q, "next").stdout.split(), [])
        q = queue_mod.load(self.q)
        self.assertEqual(queue_mod.find(q, "a")["state"], "cut")
        self.assertIn("ended", queue_mod.find(q, "a"))
        self.assertEqual(queue_mod.find(q, "a")["wf"], "wf_1")

    def test_set_unknown_unit_fails(self):
        run("queue.py", self.q, "init", "--cap", "1")
        self.assertEqual(run("queue.py", self.q, "set", "zz", "done").returncode, 2)

    def test_next_waits_for_the_units_a_unit_is_queued_after(self):
        run("queue.py", self.q, "init", "--cap", "3")
        run("queue.py", self.q, "add", "a", "b")
        self.assertEqual(run("queue.py", self.q, "add", "c", "--after", "a", "--after", "b").returncode, 0)
        run("queue.py", self.q, "add", "d")
        self.assertEqual(queue_mod.find(queue_mod.load(self.q), "c")["after"], ["a", "b"])
        self.assertEqual(run("queue.py", self.q, "next").stdout.split(), ["a", "b", "d"])
        run("queue.py", self.q, "set", "a", "done")
        run("queue.py", self.q, "set", "b", "cut")
        self.assertEqual(run("queue.py", self.q, "next").stdout.split(), ["d"])
        run("queue.py", self.q, "set", "b", "done")
        self.assertEqual(run("queue.py", self.q, "next").stdout.split(), ["c", "d"])

    def test_after_a_unit_not_yet_queued_fails_and_writes_nothing(self):
        run("queue.py", self.q, "init", "--cap", "1")
        run("queue.py", self.q, "add", "a")
        before = read(self.q)
        for args in (("b", "--after", "zz"), ("b", "--after", "b")):
            with self.subTest(args=args):
                r = run("queue.py", self.q, "add", *args)
                self.assertEqual(r.returncode, 2)
                self.assertIn("not queued before this command", r.stderr)
                self.assertEqual(read(self.q), before)

    def test_show_json(self):
        run("queue.py", self.q, "init", "--cap", "1")
        run("queue.py", self.q, "add", "a")
        out = json.loads(run("queue.py", self.q, "show", "--json").stdout)
        self.assertEqual(out["next"], ["a"])
        self.assertEqual(out["counts"]["pending"], 1)

    def test_init_writes_the_format_and_set_keeps_it(self):
        run("queue.py", self.q, "init", "--cap", "1")
        self.assertEqual(json.loads(read(self.q))["format"], "agent-runs-queue-1")
        run("queue.py", self.q, "add", "a")
        self.assertEqual(run("queue.py", self.q, "set", "a", "running", "--wf", "wf_1").returncode, 0)
        self.assertEqual(json.loads(read(self.q))["format"], "agent-runs-queue-1")

    def test_two_writers_on_two_units_lose_no_update(self):
        run("queue.py", self.q, "init", "--cap", "2")
        run("queue.py", self.q, "add", "a", "b")
        go = os.path.join(self.dir, "go")
        writers = [subprocess.Popen([sys.executable, "-c", SET_LOOP, os.path.join(SCRIPTS, "queue.py"), self.q, unit, final, go, "200"],
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=clean_env())
                   for unit, final in (("a", "done"), ("b", "failed"))]
        deadline = time.monotonic() + 60
        while not all(os.path.exists(f"{go}.{unit}") for unit in ("a", "b")) and time.monotonic() < deadline:
            time.sleep(0.005)
        open(go, "w").close()
        results = [w.communicate(timeout=120) for w in writers]
        for writer, (out, err) in zip(writers, results):
            self.assertEqual(writer.returncode, 0, err)
            self.assertEqual(out.strip(), "0", "a write of this writer was overwritten by the other")
        q = queue_mod.load(self.q)
        self.assertEqual((queue_mod.find(q, "a")["state"], queue_mod.find(q, "b")["state"]), ("done", "failed"))

    def test_commands_work_without_fcntl(self):
        def without_fcntl(*args):
            return subprocess.run([sys.executable, "-c", WITHOUT_FCNTL, os.path.join(SCRIPTS, "queue.py"), self.q, *args],
                                  capture_output=True, text=True, env=clean_env())
        for args in (("init", "--cap", "1"), ("add", "a"), ("set", "a", "running", "--wf", "wf_1"), ("cap", "2")):
            r = without_fcntl(*args)
            self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(without_fcntl("next").stdout.split(), [])
        q = queue_mod.load(self.q)
        self.assertEqual((q["cap"], queue_mod.find(q, "a")["state"]), (2, "running"))

    @unittest.skipIf(queue_mod.fcntl is None, "no fcntl on this platform")
    def test_a_refused_lock_leaves_the_writer_unlocked_and_working(self):
        def refuse(fd, operation):
            raise OSError("advisory locks are not supported here")
        real = queue_mod.fcntl.flock
        queue_mod.fcntl.flock = refuse
        try:
            os.makedirs(os.path.dirname(self.q), exist_ok=True)
            with queue_mod.locked(self.q):
                queue_mod.save(self.q, {"format": queue_mod.FORMAT, "cap": 3, "units": []})
        finally:
            queue_mod.fcntl.flock = real
        self.assertEqual(queue_mod.load(self.q)["cap"], 3)


class RunDirCase(unittest.TestCase):
    """A git repository with a run directory at work/topic/.state and one workflow journal outside it."""

    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.tmp = tempfile.mkdtemp()
        self.config = os.path.join(self.tmp, "config")
        os.makedirs(self.config)
        self.env = clean_env(CLAUDE_CONFIG_DIR=self.config)
        self.git("init", "-q")
        self.git("config", "user.email", "t@example.com")
        self.git("config", "user.name", "t")
        with open(os.path.join(self.root, "README.md"), "w") as fh:
            fh.write("x\n")
        self.git("add", ".")
        self.git("commit", "-q", "-m", "init")
        self.run_dir = os.path.join(self.root, "work", "topic", ".state")
        os.makedirs(self.run_dir)
        self.wf_root = os.path.join(self.tmp, "workflows")
        self.wf = os.path.join(self.wf_root, "wf_abc")
        os.makedirs(self.wf)
        write_lines(os.path.join(self.wf, "journal.jsonl"), [
            {"type": "started", "key": "k1", "label": "draft:a", "phase": "Draft"},
            {"type": "result", "key": "k1", "result": {"ok": 1}},
            {"type": "started", "key": "k2", "label": "draft:b", "phase": "Draft"},
        ])
        self.queue = os.path.join(self.run_dir, "queue.json")
        self.handover = os.path.join(self.run_dir, "HANDOVER.md")
        self.snapshot = os.path.join(self.run_dir, "journals", "topic-a.journal.jsonl.gz")
        self.queue_py("init", "--cap", "2")
        self.queue_py("add", "topic-a", "topic-b")
        self.queue_py("set", "topic-a", "running", "--wf", "wf_abc")

    def tearDown(self):
        shutil.rmtree(self.root)
        shutil.rmtree(self.tmp)

    def git(self, *args):
        return subprocess.run(["git", "-C", self.root, *args], capture_output=True, text=True, check=True, env=self.env)

    def queue_py(self, *args):
        return run("queue.py", self.queue, *args, env=self.env)

    def checkpoint(self, *extra):
        return run("checkpoint.py", "--run-dir", self.run_dir, "--workflows-dir", self.wf_root, "--only-workflows-dir", "--commit", *extra, env=self.env)

    def commits(self):
        return self.git("rev-list", "--count", "HEAD").stdout.strip()

    def hook(self, payload, cwd=None, **env):
        text = payload if isinstance(payload, str) else json.dumps(payload)
        return subprocess.run([sys.executable, HOOK], input=text, capture_output=True, text=True,
                              cwd=cwd or self.root, env=dict(self.env, **env))


class CheckpointTests(RunDirCase):
    def test_first_checkpoint_snapshots_renders_and_commits(self):
        with open(os.path.join(self.root, "untracked-elsewhere.txt"), "w") as fh:
            fh.write("not part of the run\n")
        r = self.checkpoint()
        self.assertEqual(r.returncode, 0, r.stderr)
        out = json.loads(r.stdout)
        self.assertTrue(out["changed"])
        self.assertIsNotNone(out["committed"])
        self.assertEqual(self.commits(), "2")
        self.assertTrue(os.path.exists(self.snapshot))
        text = read(self.handover)
        self.assertIn("# Handover — topic", text)
        self.assertIn("| `topic-a` | running | wf_abc | 1/0/1 |", text)
        self.assertIn("## Next action", text)
        q = json.loads(read(self.queue))
        self.assertEqual(q["units"][0]["agents"], {"done": 1, "failed": 0, "open": 1})
        status = self.git("status", "--porcelain").stdout
        self.assertIn("?? untracked-elsewhere.txt", status)
        self.assertNotIn(".state", status)

    def test_second_checkpoint_without_change_commits_nothing(self):
        self.checkpoint()
        events_before = read(os.path.join(self.run_dir, "events.jsonl"))
        r = self.checkpoint()
        out = json.loads(r.stdout)
        self.assertFalse(out["changed"])
        self.assertIsNone(out["committed"])
        self.assertEqual(self.commits(), "2")
        self.assertEqual(read(os.path.join(self.run_dir, "events.jsonl")), events_before)

    def test_journal_growth_is_snapshotted_and_min_interval_defers_commit(self):
        self.checkpoint()
        with open(os.path.join(self.wf, "journal.jsonl"), "a") as fh:
            fh.write(json.dumps({"type": "result", "key": "k2", "result": None}) + "\n")
        r = self.checkpoint("--min-interval", "3600")
        out = json.loads(r.stdout)
        self.assertTrue(out["changed"])
        self.assertIsNone(out["committed"])
        self.assertEqual(self.commits(), "2")
        r = self.checkpoint()
        self.assertIsNotNone(json.loads(r.stdout)["committed"])
        self.assertEqual(self.commits(), "3")
        self.assertIn("| 1/1/0 |", read(self.handover))

    def test_hand_written_sections_survive_a_refresh(self):
        self.checkpoint()
        text = read(self.handover).replace("## Next action\n", "## Next action\n\nLaunch topic-b.\n")
        with open(self.handover, "w") as fh:
            fh.write(text)
        self.queue_py("set", "topic-b", "running", "--task", "t9")
        self.checkpoint()
        text = read(self.handover)
        self.assertIn("Launch topic-b.", text)
        self.assertIn("| `topic-b` | running | t9 |", text)

    def test_the_state_block_draws_the_dependencies_with_each_state(self):
        self.queue_py("add", "topic-c", "--after", "topic-a", "--after", "topic-b")
        self.checkpoint()
        text = read(self.handover)
        self.assertIn("Dependencies (`A --> B`: B starts once A is done):\n\n```\n"
                      "topic-a [running] --> topic-c [pending]\ntopic-b [pending] --> topic-c [pending]\n```", text)

    def test_a_hand_edited_cycle_or_unknown_unit_is_named_in_place_of_the_figure(self):
        q = json.loads(read(self.queue))
        q["units"][0]["after"] = ["topic-b"]
        q["units"][1]["after"] = ["topic-a", "topic-z"]
        with open(self.queue, "w", encoding="utf-8") as fh:
            json.dump(q, fh)
        r = self.checkpoint()
        self.assertEqual(r.returncode, 0, r.stderr)
        text = read(self.handover)
        self.assertNotIn("Dependencies (`A --> B`", text)
        self.assertIn("- `topic-b` waits for `topic-z`, which the queue does not hold", text)
        self.assertIn("- `topic-a` waits for itself through a cycle", text)
        self.assertEqual(self.commits(), "2")

    def test_markers_appear_in_the_state_block(self):
        status = os.path.join(self.run_dir, "_status")
        run("write_marker.py", "--dir", status, "--id", "p1--x", "--status", "done", stdin="{}")
        with open(os.path.join(status, "p1.expected"), "w") as fh:
            fh.write("p1--x\np1--y\n")
        self.checkpoint()
        self.assertIn("`p1`: expected 2: 1 done, 0 failed, 0 partial, 1 missing", read(self.handover))

    def test_a_queue_command_between_read_and_write_survives_the_checkpoint(self):
        # The checkpoint's steps as functions: read and snapshot, then a queue command, then the locked merge.
        updates, _ = checkpoint_mod.snapshot_journals(self.run_dir, checkpoint_mod.load_json(self.queue, None),
                                                      [self.wf_root], lambda line: None)
        self.queue_py("set", "topic-b", "running", "--task", "t9")
        self.queue_py("cap", "5")
        queue, changed = checkpoint_mod.merge_queue(self.queue, updates)
        self.assertTrue(changed)
        on_disk = json.loads(read(self.queue))
        self.assertEqual(on_disk, queue)
        self.assertEqual(on_disk["cap"], 5)
        a, b = on_disk["units"]
        self.assertEqual((b["state"], b["task"]), ("running", "t9"))
        self.assertEqual(a["agents"], {"done": 1, "failed": 0, "open": 1})
        self.assertEqual(a["journal"], os.path.join("journals", "topic-a.journal.jsonl.gz"))

    def test_checkpoint_works_without_fcntl(self):
        r = subprocess.run([sys.executable, "-c", WITHOUT_FCNTL, os.path.join(SCRIPTS, "checkpoint.py"),
                            "--run-dir", self.run_dir, "--workflows-dir", self.wf_root, "--only-workflows-dir", "--commit"],
                           capture_output=True, text=True, env=self.env)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIsNotNone(json.loads(r.stdout)["committed"])
        self.assertEqual(json.loads(read(self.queue))["units"][0]["agents"], {"done": 1, "failed": 0, "open": 1})

    def test_a_failed_git_add_is_logged_and_commits_nothing(self):
        self.checkpoint()
        self.queue_py("set", "topic-b", "done")
        before = self.commits()
        lock = os.path.join(self.root, ".git", "index.lock")
        with open(lock, "w"):
            pass
        try:
            r = self.checkpoint()
        finally:
            os.remove(lock)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("git add failed", r.stderr)
        self.assertEqual(self.commits(), before)

    def test_commit_skipped_while_a_merge_is_in_progress_from_any_working_directory(self):
        head = self.git("rev-parse", "HEAD").stdout.strip()
        with open(os.path.join(self.root, ".git", "MERGE_HEAD"), "w") as fh:
            fh.write(head + "\n")
        r = run("checkpoint.py", "--run-dir", self.run_dir, "--workflows-dir", self.wf_root, "--only-workflows-dir",
                "--commit", cwd=self.tmp, env=self.env)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("a git operation is in progress; commit skipped", r.stderr)
        self.assertEqual(self.commits(), "1")

    def test_unreadable_journal_marks_the_unit_and_the_state_block(self):
        write_lines(os.path.join(self.wf, "journal.jsonl"), [{"kind": "spawn", "id": "x"}, {"kind": "finish", "id": "x"}])
        r = self.checkpoint()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("has lines but no started record", r.stderr)
        unit = json.loads(read(self.queue))["units"][0]
        self.assertEqual(unit["journal"], os.path.join("journals", "topic-a.journal.jsonl.gz"))
        self.assertIs(unit["journal_unreadable"], True)
        self.assertNotIn("agents", unit)
        self.assertIn("| `topic-a` | running | wf_abc | journal unreadable |", read(self.handover))
        self.assertEqual(self.commits(), "2")

    def test_a_readable_journal_clears_the_unreadable_mark(self):
        journal = os.path.join(self.wf, "journal.jsonl")
        readable = read(journal)
        write_lines(journal, [{"kind": "spawn", "id": "x"}])
        self.checkpoint()
        self.assertIs(json.loads(read(self.queue))["units"][0]["journal_unreadable"], True)
        with open(journal, "w", encoding="utf-8") as fh:
            fh.write(readable)
        r = self.checkpoint()
        self.assertEqual(r.returncode, 0, r.stderr)
        unit = json.loads(read(self.queue))["units"][0]
        self.assertNotIn("journal_unreadable", unit)
        self.assertEqual(unit["agents"], {"done": 1, "failed": 0, "open": 1})
        self.assertIn("| `topic-a` | running | wf_abc | 1/0/1 |", read(self.handover))

    def test_default_message_of_a_run_without_units_says_no_units(self):
        empty_run = os.path.join(self.root, "work", "empty", ".state")
        run("queue.py", os.path.join(empty_run, "queue.json"), "init", "--cap", "1", env=self.env)
        r = run("checkpoint.py", "--run-dir", empty_run, "--only-workflows-dir", "--commit", env=self.env)
        self.assertIsNotNone(json.loads(r.stdout)["committed"], r.stderr)
        self.assertEqual(self.git("log", "-1", "--format=%s").stdout.strip(), "chore(empty): checkpoint: no units")


class JournalLookupTests(RunDirCase):
    def checkpoint_default_lookup(self, *extra, **env):
        return run("checkpoint.py", "--run-dir", self.run_dir, *extra, env=dict(self.env, **env))

    def test_journal_found_through_claude_config_dir(self):
        workflows = os.path.join(self.config, "projects", "-repo", "session-1", "subagents", "workflows")
        shutil.copytree(self.wf, os.path.join(workflows, "wf_abc"))
        r = self.checkpoint_default_lookup()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(os.path.exists(self.snapshot))
        self.assertEqual(json.loads(read(self.queue))["units"][0]["agents"], {"done": 1, "failed": 0, "open": 1})

    def test_journal_found_through_agent_runs_workflow_dirs(self):
        entries = os.pathsep.join([os.path.join(self.tmp, "absent"), os.path.join(self.tmp, "work*")])
        r = self.checkpoint_default_lookup(AGENT_RUNS_WORKFLOW_DIRS=entries)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(os.path.exists(self.snapshot))

    def test_only_workflows_dir_ignores_the_environment_and_the_config_dir(self):
        workflows = os.path.join(self.config, "projects", "-repo", "session-1", "subagents", "workflows")
        shutil.copytree(self.wf, os.path.join(workflows, "wf_abc"))
        empty = os.path.join(self.tmp, "empty")
        os.makedirs(empty)
        r = self.checkpoint_default_lookup("--workflows-dir", empty, "--only-workflows-dir", AGENT_RUNS_WORKFLOW_DIRS=self.wf_root)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse(os.path.exists(self.snapshot))
        self.assertIn("no journal found for topic-a (wf_abc)", r.stderr)


class HookTests(RunDirCase):
    def test_hook_checkpoints_runs_under_cwd(self):
        # The hook passes no --workflows-dir; the HANDOVER.md must exist for it to act.
        self.checkpoint()
        self.queue_py("set", "topic-b", "done")
        r = self.hook({"cwd": self.root, "hook_event_name": "SessionEnd"}, cwd=self.tmp,
                      HANDOVER_MIN_INTERVAL="3600", AGENT_RUNS_WORKFLOW_DIRS=self.wf_root)
        self.assertEqual(r.returncode, 0)
        self.assertEqual(self.commits(), "3")
        self.assertIn("| `topic-b` | done |", read(self.handover))

    def test_hook_started_isolated_from_another_directory_still_checkpoints(self):
        # hooks.json starts the entry as `python3 -I`, which leaves the script's directory off sys.path.
        self.checkpoint()
        self.queue_py("set", "topic-b", "done")
        payload = json.dumps({"cwd": self.root, "hook_event_name": "SessionEnd"})
        r = subprocess.run([sys.executable, "-I", HOOK], input=payload, capture_output=True, text=True,
                           cwd=self.tmp, env=self.env)
        self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))
        self.assertEqual(self.commits(), "3")
        self.assertIn("| `topic-b` | done |", read(self.handover))

    def test_hook_commits_nothing_where_queue_lacks_the_format_or_does_not_parse(self):
        self.checkpoint()
        q = json.loads(read(self.queue))
        del q["format"]
        q["units"][1]["state"] = "done"
        with open(self.queue, "w") as fh:
            json.dump(q, fh)
        handover_before = read(self.handover)
        other = os.path.join(self.root, "work", "other", ".state")
        os.makedirs(other)
        with open(os.path.join(other, "queue.json"), "w") as fh:
            fh.write("{not json")
        with open(os.path.join(other, "HANDOVER.md"), "w") as fh:
            fh.write("# Someone else's file\n")
        r = self.hook({"cwd": self.root, "hook_event_name": "SessionEnd"})
        self.assertEqual(r.returncode, 0)
        self.assertEqual(self.commits(), "2")
        self.assertEqual(read(self.handover), handover_before)
        self.assertEqual(read(os.path.join(other, "HANDOVER.md")), "# Someone else's file\n")
        self.assertEqual(self.git("ls-files", "work/other").stdout, "")

    def test_hook_without_commit_refreshes_the_state_block(self):
        self.checkpoint()
        self.queue_py("set", "topic-b", "done")
        r = self.hook({"cwd": self.root, "hook_event_name": "SessionEnd"}, HANDOVER_HOOK_COMMIT="0")
        self.assertEqual(r.returncode, 0)
        self.assertIn("| `topic-b` | done |", read(self.handover))
        self.assertEqual(self.commits(), "2")

    def test_hook_is_silent_and_exits_0_on_bad_input_and_outside_git(self):
        outside = os.path.join(self.tmp, "outside")
        os.makedirs(outside)
        cases = [("", self.root), ("{not json", self.root), ("[1, 2]", self.root),
                 (json.dumps({"cwd": outside, "hook_event_name": "SessionEnd"}), outside)]
        for payload, cwd in cases:
            with self.subTest(payload=payload):
                r = self.hook(payload, cwd=cwd)
                self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))
        self.assertEqual(os.listdir(outside), [])


class HooksJsonTests(unittest.TestCase):
    def test_hooks_json_registers_the_entry_for_the_four_events(self):
        with open(os.path.join(PLUGIN, "hooks", "hooks.json"), encoding="utf-8") as fh:
            config = json.load(fh)
        self.assertEqual(set(config), {"hooks"})
        events = config["hooks"]
        self.assertEqual(set(events), {"SubagentStop", "TaskCompleted", "PreCompact", "SessionEnd"})
        for event, groups in events.items():
            for group in groups:
                for hook in group["hooks"]:
                    with self.subTest(event=event):
                        self.assertEqual(hook["type"], "command")
                        self.assertEqual(hook["timeout"], 20)
                        command = hook["command"].replace("${CLAUDE_PLUGIN_ROOT}", PLUGIN)
                        tokens = shlex.split(command)
                        self.assertEqual(tokens[:2], ["python3", "-I"])
                        script = tokens[-1]
                        self.assertEqual(os.path.realpath(script), os.path.realpath(HOOK))
                        self.assertTrue(os.path.isfile(script))


if __name__ == "__main__":
    unittest.main()
