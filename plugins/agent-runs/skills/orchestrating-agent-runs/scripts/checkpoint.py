#!/usr/bin/env python3
"""Checkpoint a long run: snapshot its workflow journals, refresh its state block, commit the run directory.

The run directory lives inside the repository and holds everything a continuation needs:

    <run_dir>/
      HANDOVER.md          commission, generated state block, next action, runbook
      queue.json           the units, their states and the cap (scripts/queue.py)
      events.jsonl         append-only log of checkpoints and state changes
      _status/             per-agent markers of Agent-tool fan-outs (write_marker.py, scan_markers.py)
      journals/<id>.journal.jsonl.gz   snapshots of the workflow journals of running and cut units

One call does, in order: copy the journal of every running or cut unit that names a workflow run
(`wf`) into `journals/` as gzip with a zero mtime, so an unchanged journal snapshots to identical
bytes; count each journal's agents (done, failed = null result, open = started without result) into
the unit; classify every `_status/<phase>.expected` set with scan_markers; rewrite the block between
`<!-- state:begin -->` and `<!-- state:end -->` in HANDOVER.md (created from the template when
missing), the dependency figure drawn from the units' `after` lists included; append an event to events.jsonl when anything changed; and with `--commit`, stage the run
directory and commit it alone, leaving the rest of the index as it was. Nothing is pushed.

The checkpoint takes the run directory's lock, the one scripts/queue.py holds while it writes, only
after the snapshots and counts are done, to read `queue.json` again and write into it the `agents`,
`journal` and `journal_unreadable` fields of the units it computed, so a queue command made in the
meantime keeps its change; where `fcntl` is unavailable it writes without the lock.

The journal layout belongs to Claude Code and may change between its releases. A journal that holds
lines but no `started` record with a `key` is not counted as an empty run: the unit gets
`"journal_unreadable": true` beside its `journal` path, its agent counts are dropped, its line of
the state block says `journal unreadable`, one line goes to the log, and the checkpoint goes on. A
later checkpoint that reads the journal removes the field.

`--min-interval SEC` skips the commit when the run directory's last commit is younger than SEC; a
hook passes it so a fan-out of short agents does not commit every minute. The snapshot and the
state block are refreshed regardless.

A unit's journal is `<root>/<wf>/journal.jsonl` under the first search root that holds it; a root
may be a glob. The roots, in order:

    1. each --workflows-dir, in the order given;
    2. each entry of the environment variable AGENT_RUNS_WORKFLOW_DIRS, entries separated by
       os.pathsep (":" on POSIX);
    3. <config>/projects/*/*/subagents/workflows, where <config> is CLAUDE_CONFIG_DIR when that
       variable is set and non-empty, and ~/.claude otherwise.

--only-workflows-dir searches the first group alone.

Examples
--------
    checkpoint.py --run-dir work/topic/.state --commit
    checkpoint.py --run-dir work/topic/.state --commit --min-interval 300 --quiet
"""
import argparse
import datetime as _dt
import glob
import gzip
import importlib.util
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import scan_markers  # noqa: E402


def _load_queue_module():
    # By path: the module's file name is also the name of a standard-library module.
    spec = importlib.util.spec_from_file_location("agent_runs_queue", os.path.join(HERE, "queue.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


queue_tool = _load_queue_module()
OWNED_FIELDS = ("agents", "journal", "journal_unreadable")

STATE_BEGIN = "<!-- state:begin -->"
STATE_END = "<!-- state:end -->"
WORKFLOW_DIRS_ENV = "AGENT_RUNS_WORKFLOW_DIRS"
CONFIG_DIR_ENV = "CLAUDE_CONFIG_DIR"
IN_PROGRESS = ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply")


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Snapshot, refresh and commit a long run's state directory.",
                                formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    p.add_argument("--run-dir", required=True, help="The run's state directory inside the repository.")
    p.add_argument("--workflows-dir", action="append", default=[], help="A directory holding <wf>/journal.jsonl (glob allowed; repeatable).")
    p.add_argument("--only-workflows-dir", action="store_true", help="Search only the --workflows-dir roots.")
    p.add_argument("--run-name", default=None, help="Name written into a HANDOVER.md created from the template.")
    p.add_argument("--commit", action="store_true", help="Commit the run directory when it changed.")
    p.add_argument("--min-interval", type=int, default=0, help="Skip the commit when the run directory's last commit is younger than this many seconds.")
    p.add_argument("--message", default=None, help="Commit message; default names the run and the state counts.")
    p.add_argument("--quiet", action="store_true")
    return p.parse_args(argv)


def now():
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_json(path, default):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def save_json(path, obj):
    tmp = f"{path}.tmp.{os.getpid()}"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, path)


def default_run_name(run_dir):
    """The run's name for the template and the commit message: the directory's name, or its parent's when the directory is a dot-folder or a generic state name."""
    base = os.path.basename(run_dir)
    if base.startswith(".") or base in ("state", "_state", "run", "handover"):
        return os.path.basename(os.path.dirname(run_dir)) or base
    return base


def journal_roots(workflows_dirs, only_workflows_dirs, environ):
    """The search roots of the journal lookup in their order; see the module docstring."""
    roots = list(workflows_dirs)
    if only_workflows_dirs:
        return roots
    roots += [os.path.expanduser(entry) for entry in environ.get(WORKFLOW_DIRS_ENV, "").split(os.pathsep) if entry]
    config = environ.get(CONFIG_DIR_ENV) or os.path.expanduser("~/.claude")
    roots.append(os.path.join(config, "projects", "*", "*", "subagents", "workflows"))
    return roots


def find_journal(wf, roots):
    for root in roots:
        for d in sorted(glob.glob(root)):
            path = os.path.join(d, wf, "journal.jsonl")
            if os.path.exists(path):
                return path
    return None


def journal_counts(path):
    """The journal's agent counts, or None when it holds lines but no `started` record with a `key`."""
    started, results, lines = set(), {}, 0
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            lines += 1
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(rec, dict):
                continue
            if rec.get("type") == "started" and "key" in rec:
                started.add(rec["key"])
            elif rec.get("type") == "result" and "key" in rec:
                results[rec["key"]] = rec.get("result")
    if lines and not started:
        return None
    done = sum(1 for k in started if k in results and results[k] is not None)
    failed = sum(1 for k in started if k in results and results[k] is None)
    return {"done": done, "failed": failed, "open": len(started) - done - failed}


def snapshot_gzip(src, dst):
    """Write src gzipped to dst with mtime 0; return True when dst changed."""
    with open(src, "rb") as fh:
        raw = fh.read()
    tmp = f"{dst}.tmp.{os.getpid()}"
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(tmp, "wb") as out, gzip.GzipFile(filename="", fileobj=out, mode="wb", mtime=0) as gz:
        gz.write(raw)
    if os.path.exists(dst):
        with open(dst, "rb") as a, open(tmp, "rb") as b:
            if a.read() == b.read():
                os.remove(tmp)
                return False
    os.replace(tmp, dst)
    return True


def snapshot_journals(run_dir, queue, roots, log):
    """Snapshot the journals of the queue's running and cut units; leave the queue untouched.

    Returns (updates, snapshots_changed). `updates` maps a unit id to the values of the
    OWNED_FIELDS this call computed for it, None marking a field to remove.
    """
    updates, snapshots_changed = {}, False
    for unit in queue.get("units", []):
        wf = unit.get("wf")
        if not wf or unit.get("state") not in ("running", "cut"):
            continue
        src = find_journal(wf, roots)
        dst = os.path.join(run_dir, "journals", f"{unit['id']}.journal.jsonl.gz")
        rel = os.path.relpath(dst, run_dir)
        if src is None:
            # The snapshot is all that is left of the journal; journal_unreadable keeps the last read's verdict.
            if os.path.exists(dst):
                updates[unit["id"]] = {"journal": rel}
            else:
                log(f"checkpoint: no journal found for {unit['id']} ({wf})")
            continue
        if snapshot_gzip(src, dst):
            snapshots_changed = True
        counts = journal_counts(src)
        if counts is None:
            log(f"checkpoint: journal of {unit['id']} ({wf}) has lines but no started record; "
                "its layout is not the one this script reads")
            updates[unit["id"]] = {"journal": rel, "journal_unreadable": True, "agents": None}
        else:
            updates[unit["id"]] = {"journal": rel, "journal_unreadable": None, "agents": counts}
    return updates, snapshots_changed


def apply_updates(queue, updates):
    """Write the computed fields into the units of `queue` by id; a unit no longer queued is skipped."""
    for unit in queue.get("units", []):
        for field, value in updates.get(unit.get("id"), {}).items():
            if value is None:
                unit.pop(field, None)
            else:
                unit[field] = value
    return queue


def merge_queue(queue_path, updates):
    """Under the run directory's lock, read queue.json again and write the computed fields into it.

    Returns (queue, changed): the queue as written, or as read when nothing changed; a missing
    queue.json reads as an empty queue and is not created.
    """
    with queue_tool.locked(queue_path):
        queue = load_json(queue_path, {"cap": 0, "units": []})
        before = json.dumps(queue, sort_keys=True)
        apply_updates(queue, updates)
        changed = json.dumps(queue, sort_keys=True) != before
        if changed:
            save_json(queue_path, queue)
    return queue, changed


def marker_summary(run_dir):
    status_dir = os.path.join(run_dir, "_status")
    rows = []
    if not os.path.isdir(status_dir):
        return rows
    for name in sorted(os.listdir(status_dir)):
        if not name.endswith(".expected"):
            continue
        phase = name[: -len(".expected")]
        expected = scan_markers.load_expected(argparse.Namespace(expected=[os.path.join(status_dir, name)], expected_id=[]))
        markers, invalid = scan_markers.read_markers(status_dir, None)
        buckets = scan_markers.classify(expected, markers)
        # Several phases share one _status directory, so a marker of another phase is not
        # stale for this one: where this phase's ids carry the `<phase>--` prefix, only a
        # marker under that prefix can be its leftover.
        prefix = f"{phase}--"
        if expected and all(task_id.startswith(prefix) for task_id in expected):
            buckets["stale"] = [task_id for task_id in buckets["stale"] if task_id.startswith(prefix)]
        rows.append({"phase": phase, "expected": len(expected), **{k: len(v) for k, v in buckets.items()}, "invalid": len(invalid)})
    return rows


def state_counts(queue):
    c = {s: 0 for s in ("pending", "running", "cut", "failed", "done")}
    for u in queue.get("units", []):
        c[u.get("state", "pending")] = c.get(u.get("state", "pending"), 0) + 1
    return c


def dependency_defects(units):
    """The edges that name a unit the queue lacks, and the units that wait on themselves through a
    cycle, each as one line; queue.py writes neither, so they come from a queue edited by hand."""
    ids = {u["id"] for u in units}
    out = [f"`{u['id']}` waits for `{a}`, which the queue does not hold" for u in units for a in u.get("after", []) if a not in ids]
    after = {u["id"]: [a for a in u.get("after", []) if a in ids] for u in units}
    for start in after:
        seen, stack = set(), list(after[start])
        while stack:
            node = stack.pop()
            if node == start:
                out.append(f"`{start}` waits for itself through a cycle")
                break
            if node not in seen:
                seen.add(node)
                stack.extend(after.get(node, []))
    return out


def render_dependencies(units):
    """The run's dependency figure: one edge per line from the unit waited for to the unit that waits,
    each with its state, or the defects that keep the figure from being drawn."""
    edges = [(a, u["id"]) for u in units for a in u.get("after", [])]
    if not edges:
        return []
    defects = dependency_defects(units)
    if defects:
        return ["", "Dependencies not drawn; `queue.py next` launches no unit of a cycle:"] + [f"- {d}" for d in defects]
    state = {u["id"]: u.get("state", "pending") for u in units}
    return ["", "Dependencies (`A --> B`: B starts once A is done):", "", "```"] + [
        f"{a} [{state[a]}] --> {b} [{state[b]}]" for a, b in edges] + ["```"]


def render_state(queue, markers):
    c = state_counts(queue)
    units = queue.get("units", [])
    lines = [f"Cap: {queue.get('cap', 0)} active. Units: {len(units)}: " + ", ".join(f"{c[s]} {s}" for s in c) + "."]
    if units:
        lines += ["", "| Unit | State | Run | Agents done/failed/open | Journal |", "|--|--|--|--|--|"]
        for u in units:
            a = u.get("agents")
            agents = f"{a['done']}/{a['failed']}/{a['open']}" if a else "-"
            if u.get("journal_unreadable"):
                agents = "journal unreadable"
            run = u.get("wf") or u.get("task") or "-"
            lines.append(f"| `{u['id']}` | {u.get('state', 'pending')} | {run} | {agents} | {u.get('journal', '-')} |")
    lines += render_dependencies(units)
    if markers:
        lines += ["", "Markers (`_status/<phase>.expected`):"]
        for m in markers:
            lines.append(f"- `{m['phase']}`: expected {m['expected']}: {m['done']} done, {m['failed']} failed, {m['partial']} partial, {m['missing']} missing" + (f", {m['invalid']} invalid" if m['invalid'] else ""))
    return "\n".join(lines)


def write_state_block(run_dir, run_name, state_text):
    path = os.path.join(run_dir, "HANDOVER.md")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as fh:
            text = fh.read()
    else:
        with open(os.path.join(HERE, "..", "assets", "HANDOVER.template.md"), "r", encoding="utf-8") as fh:
            text = fh.read().replace("{run_name}", run_name or default_run_name(run_dir))
    if STATE_BEGIN not in text or STATE_END not in text:
        text = text.rstrip("\n") + f"\n\n## State\n\n{STATE_BEGIN}\n{STATE_END}\n"
    head, rest = text.split(STATE_BEGIN, 1)
    _, tail = rest.split(STATE_END, 1)
    new = f"{head}{STATE_BEGIN}\n{state_text}\n{STATE_END}{tail}"
    if new == text and os.path.exists(path):
        return False
    tmp = f"{path}.tmp.{os.getpid()}"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(new)
    os.replace(tmp, path)
    return True


def git(root, *args, check=False):
    return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, check=check)


def git_root(run_dir):
    r = git(run_dir, "rev-parse", "--show-toplevel")
    return os.path.realpath(r.stdout.strip()) if r.returncode == 0 else None


def last_commit_age(root, rel):
    r = git(root, "log", "-1", "--format=%ct", "--", rel)
    if r.returncode != 0 or not r.stdout.strip():
        return None
    return int(_dt.datetime.now(_dt.timezone.utc).timestamp()) - int(r.stdout.strip())


def operation_in_progress(root):
    # --absolute-git-dir: the plain --git-dir answer is relative to `root`, not to this process's
    # working directory, so a relative answer would be looked up in the wrong place.
    git_dir = git(root, "rev-parse", "--absolute-git-dir").stdout.strip()
    return bool(git_dir) and any(os.path.exists(os.path.join(git_dir, name)) for name in IN_PROGRESS)


def commit(root, rel, message, min_interval, log):
    if operation_in_progress(root):
        log("checkpoint: a git operation is in progress; commit skipped")
        return None
    age = last_commit_age(root, rel)
    if min_interval and age is not None and age < min_interval:
        log(f"checkpoint: last commit {age}s ago, under --min-interval {min_interval}; commit skipped")
        return None
    staged = git(root, "add", "-A", "--", rel)
    if staged.returncode != 0:
        log(f"checkpoint: git add failed: {staged.stderr.strip()}")
        return None
    if git(root, "diff", "--cached", "--quiet", "--", rel).returncode == 0:
        log("checkpoint: nothing to commit")
        return None
    r = git(root, "commit", "-q", "-m", message, "--", rel)
    if r.returncode != 0:
        log(f"checkpoint: commit failed: {r.stderr.strip()}")
        return None
    sha = git(root, "rev-parse", "--short", "HEAD").stdout.strip()
    log(f"checkpoint: committed {sha}")
    return sha


def main(argv=None):
    args = parse_args(argv)
    log = (lambda s: None) if args.quiet else (lambda s: sys.stderr.write(s + "\n"))
    run_dir = os.path.realpath(args.run_dir)
    os.makedirs(run_dir, exist_ok=True)
    roots = journal_roots(args.workflows_dir, args.only_workflows_dir, os.environ)
    queue_path = os.path.join(run_dir, "queue.json")
    updates, snapshots_changed = snapshot_journals(run_dir, load_json(queue_path, {"cap": 0, "units": []}), roots, log)
    queue, queue_changed = merge_queue(queue_path, updates)
    changed = snapshots_changed or queue_changed
    markers = marker_summary(run_dir)
    state_text = render_state(queue, markers)
    if write_state_block(run_dir, args.run_name, state_text):
        changed = True
    counts = state_counts(queue)
    if changed:
        with open(os.path.join(run_dir, "events.jsonl"), "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"at": now(), "kind": "checkpoint", "units": counts, "markers": markers}, ensure_ascii=False) + "\n")
    log("checkpoint: " + state_text.splitlines()[0])
    sha = None
    if args.commit:
        root = git_root(run_dir)
        if root is None:
            log("checkpoint: not inside a git repository; commit skipped")
        else:
            rel = os.path.relpath(run_dir, root)
            name = args.run_name or default_run_name(run_dir)
            summary = ", ".join(f"{counts[s]} {s}" for s in counts if counts[s]) or "no units"
            message = args.message or f"chore({name}): checkpoint: {summary}"
            sha = commit(root, rel, message, args.min_interval, log)
    print(json.dumps({"changed": changed, "committed": sha, "units": counts, "markers": markers}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
