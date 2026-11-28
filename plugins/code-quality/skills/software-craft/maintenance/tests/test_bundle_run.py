"""Tests for scripts/bundle-run.py: the bundle is the workflow script with the run's arguments
embedded after the meta block, nothing of the plan is lost on the way, and the bundle parses as
the runtime sees it (wrapped in an async function, the export keyword removed).

Run:  python3 -m unittest discover -s maintenance/tests -p 'test_*.py'   (from the skill directory)
"""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
SCRIPTS = os.path.join(SKILL, "scripts")
MAINTENANCE_SCRIPTS = os.path.join(SKILL, "maintenance", "scripts")
spec = importlib.util.spec_from_file_location("bundle_run", os.path.join(SCRIPTS, "bundle-run.py"))
br = importlib.util.module_from_spec(spec)
spec.loader.exec_module(br)

PLAN = {"inventory": {"mode": "worktree", "base_sha": "a", "head_sha": "worktree", "files": []}, "cards": [], "jobs": [], "slices": [],
        "candidates": [], "project_cards": {"cards": [], "card_paths": []}}


def wrap(src):
    return "async function __w(args, agent, parallel, pipeline, phase, log, budget, workflow){" + src.replace("export const meta", "const meta", 1) + "\n}"


class Bundle(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.repo = os.path.join(self.tmp, "repo")
        os.makedirs(os.path.join(self.repo, "craft"))
        with open(os.path.join(self.repo, "craft", "plan.json"), "w") as fh:
            json.dump(PLAN, fh)
        with open(os.path.join(self.tmp, "intent.txt"), "w") as fh:
            fh.write("Adds a cache.\n")

    def read_args(self):
        with open(os.path.join(self.repo, "craft", "run.js")) as fh:
            out = fh.read()
        line = out[out.index("\nconst EMBEDDED_ARGS = ") + 1:].split("\n", 1)[0]
        return out, json.loads(line[len("const EMBEDDED_ARGS = "):])

    def test_embedded_after_meta(self):
        rc = br.main(["--root", self.repo, "--intent", os.path.join(self.tmp, "intent.txt")])
        self.assertEqual(rc, 0)
        out, args = self.read_args()
        self.assertLess(out.index("export const meta = {"), out.index("\nconst EMBEDDED_ARGS = "))
        self.assertLess(out.index("\nconst EMBEDDED_ARGS = "), out.index("let A = args"))
        self.assertEqual(args["plan"], PLAN)
        self.assertEqual(args["root"], self.repo)
        self.assertEqual(args["stage"], "all")
        self.assertEqual(args["design_intent"], "Adds a cache.")
        self.assertEqual(args["project_context"], "")
        self.assertNotIn("findings", args)

    def test_verify_needs_findings(self):
        with self.assertRaises(SystemExit):
            br.main(["--root", self.repo, "--stage", "verify"])
        with open(os.path.join(self.repo, "craft", "findings.json"), "w") as fh:
            json.dump([{"id": "CODE-01.1"}], fh)
        rc = br.main(["--root", self.repo, "--stage", "verify", "--findings", "craft/findings.json"])
        self.assertEqual(rc, 0)
        _, args = self.read_args()
        self.assertEqual(args["stage"], "verify")
        self.assertEqual(args["findings"], [{"id": "CODE-01.1"}])

    def test_only_is_embedded_as_a_list_and_refused_outside_find_and_verify(self):
        rc = br.main(["--root", self.repo, "--stage", "find", "--only", "ERR-01:app", "--only", "logic:lib"])
        self.assertEqual(rc, 0)
        _, args = self.read_args()
        self.assertEqual(args["only"], ["ERR-01:app", "logic:lib"])
        raw = os.path.join(self.repo, "craft", "raw-1.json")
        with open(raw, "w") as fh:
            json.dump([], fh)
        for stage in ("all", "aggregate"):
            with self.subTest(stage), self.assertRaises(SystemExit) as stopped:
                br.main(["--root", self.repo, "--stage", stage, "--raw", raw, "--only", "ERR-01:app"])
            self.assertIn("--only selects job labels", str(stopped.exception.code))

    def test_malformed_plan_exits_2(self):
        with open(os.path.join(self.repo, "craft", "plan.json"), "w") as fh:
            fh.write("{}")
        with self.assertRaises(SystemExit):
            br.main(["--root", self.repo])

    def test_bundle_and_workflow_scripts_parse_as_javascript(self):
        node = subprocess.run(["node", "--version"], capture_output=True)
        if node.returncode != 0:
            self.skipTest("node is not installed")
        rc = br.main(["--root", self.repo])
        self.assertEqual(rc, 0)
        with open(os.path.join(self.repo, "craft", "run.js")) as fh:
            bundle_src = fh.read()
        with open(os.path.join(MAINTENANCE_SCRIPTS, "research-topic-workflow.js")) as fh:
            research_src = fh.read()
        for name, src in (("run.mjs", bundle_src), ("research.mjs", research_src)):
            path = os.path.join(self.tmp, name)
            with open(path, "w") as fh:
                fh.write(wrap(src))
            res = subprocess.run(["node", "--check", path], capture_output=True, text=True)
            self.assertEqual(res.returncode, 0, res.stderr)


class MergePartsTest(unittest.TestCase):
    def test_merges_find_and_verify_parts(self):
        import tempfile
        here = os.path.dirname(os.path.abspath(__file__))
        script = os.path.join(SCRIPTS, "merge-parts.py")
        with tempfile.TemporaryDirectory() as tmp:
            p1 = os.path.join(tmp, "p1.json"); p2 = os.path.join(tmp, "p2.json")
            with open(p1, "w") as fh:
                json.dump({"result": {"stage": "find", "part": {"index": 1, "of": 2}, "raw": [{"source": "X-01", "findings": [{"rule_id": "X-01"}]}]}}, fh)
            with open(p2, "w") as fh:
                json.dump({"stage": "find", "part": {"index": 2, "of": 2}, "raw": [{"source": "X-02", "findings": []}]}, fh)
            out = os.path.join(tmp, "raw.json")
            r = subprocess.run([sys.executable, script, "--stage", "find", "--out", out, p1, p2], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            with open(out) as fh:
                self.assertEqual(len(json.load(fh)), 2)
            v1 = os.path.join(tmp, "v1.json"); v2 = os.path.join(tmp, "v2.json")
            with open(v1, "w") as fh:
                json.dump({"stage": "verify", "part": {"index": 1, "of": 2}, "findings": [{"id": "X-01.2", "verdict": {"verdict": "confirmed"}}], "conflicts": [], "agents_run": 1}, fh)
            with open(v2, "w") as fh:
                json.dump({"stage": "verify", "part": {"index": 2, "of": 2}, "findings": [{"id": "X-01.1", "verdict": {"verdict": "rejected"}}], "agents_run": 1}, fh)
            out2 = os.path.join(tmp, "verdicts.json")
            r = subprocess.run([sys.executable, script, "--stage", "verify", "--out", out2, v1, v2], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            with open(out2) as fh:
                d = json.load(fh)
            self.assertEqual([f["id"] for f in d["findings"]], ["X-01.1", "X-01.2"])
            self.assertEqual(d["tally"]["confirmed"], 1)
            self.assertEqual(d["tally"]["rejected"], 1)
            self.assertEqual(d["agents_run"], 2)


class MergeUnfinished(unittest.TestCase):
    """merge-parts.py on unsettled findings and on the output of a run with `only` laid over the verdicts."""

    def merge(self, outputs):
        script = os.path.join(SCRIPTS, "merge-parts.py")
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for number, output in enumerate(outputs):
                paths.append(os.path.join(tmp, f"part-{number}.json"))
                with open(paths[-1], "w") as fh:
                    json.dump(output, fh)
            out = os.path.join(tmp, "verdicts.json")
            done = subprocess.run([sys.executable, script, "--stage", "verify", "--out", out, *paths], capture_output=True, text=True)
            merged = None
            if done.returncode == 0:
                with open(out) as fh:
                    merged = json.load(fh)
        return done, merged

    def test_the_tally_counts_a_finding_without_a_verdict_or_with_a_mark_as_unsettled(self):
        findings = [{"id": "X-01.1", "verdict": {"verdict": "confirmed"}},
                    {"id": "X-01.2"},
                    {"id": "X-01.3", "verdict": {"verdict": "rejected"}, "not_run": {"stage": "defend", "label": "defend:X-01.3"}}]
        done, merged = self.merge([{"stage": "verify", "part": None, "findings": findings}])
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual((merged["tally"]["confirmed"], merged["tally"]["rejected"], merged["tally"]["unsettled"]), (1, 0, 2))
        self.assertNotIn("unverified", merged["tally"])
        self.assertEqual(merged["not_run"], [{"stage": "defend", "label": "defend:X-01.3", "id": "X-01.3"}])

    def test_an_only_rerun_is_laid_over_the_verdicts_it_repairs(self):
        verdicts = {"stage": "verify", "findings": [{"id": "X-01.1", "verdict": {"verdict": "confirmed"}},
                                                     {"id": "X-01.2", "not_run": {"stage": "verify", "label": "verify:X-01.2"}}],
                    "conflicts": [{"file": "a.py"}], "unregistered_types": [], "agents_run": 0}
        rerun = {"stage": "verify", "part": None, "only": ["X-01.2"], "findings": [{"id": "X-01.2", "verdict": {"verdict": "rejected"}}],
                 "unregistered_types": ["code-quality:craft-verifier"], "agents_run": 0}
        done, merged = self.merge([verdicts, rerun])
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual([(f["id"], f["verdict"]["verdict"]) for f in merged["findings"]], [("X-01.1", "confirmed"), ("X-01.2", "rejected")])
        self.assertEqual(merged["not_run"], [])
        self.assertEqual((merged["tally"]["rejected"], merged["tally"]["unsettled"]), (1, 0))
        self.assertEqual(merged["unregistered_types"], ["code-quality:craft-verifier"])
        self.assertEqual(merged["conflicts"], [{"file": "a.py"}])

    def test_two_inputs_of_one_part_index_without_only_still_stop_the_join(self):
        part = {"stage": "verify", "part": {"index": 1, "of": 2}, "findings": []}
        done, _merged = self.merge([part, part])
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("part 1 appears twice", done.stderr)


if __name__ == "__main__":
    unittest.main()
