"""scripts/craft-review-workflow.js run through craft_review_harness.mjs: a finder, skeptic, second
skeptic or arbiter that returned nothing, its retry and the jobs and findings reported as not run;
`only`, which runs the listed jobs or findings and skips the rest; an agent type the session does
not register, which falls back to the default agent; the options each call keeps; the follow-ups.

Run:  python3 -m unittest discover -s maintenance/tests -p 'test_*.py'   (from the skill directory)
"""
import json
import os
import shutil
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
WORKFLOW = os.path.join(SKILL, "scripts", "craft-review-workflow.js")
HARNESS = os.path.join(HERE, "craft_review_harness.mjs")
NODE = shutil.which("node")

CARDS_DIR = "/repo/plugins/code-quality/skills/software-craft/references/craft-cards"
FINDER = "code-quality:craft-finder"
VERIFIER = "code-quality:craft-verifier"


def card(rule_id, check_kind, domain, severity):
    return {"rule_id": rule_id, "path": f"{CARDS_DIR}/{rule_id.lower()}--card.md", "scope": "hunk",
            "severity_default": severity, "check_kind": check_kind, "domain": domain}


def changed_file(path, line, text):
    return {"path": path, "language": "python", "kind": "source", "status": "modified", "signals": {},
            "hunks": [{"start": line, "lines": [{"no": line, "text": text}], "signals": {}}]}


def card_job(rule_id, slice_name, path):
    return {"id": f"{rule_id}:{slice_name}", "rule_id": rule_id, "slice": {"name": slice_name, "files": [{"path": path, "hunks": [0]}]}}


# Six finder jobs, in dispatch order: ERR-01:app, CODE-03:lib, logic:app, logic:lib, PROJ-1:app, PROJ-1:lib.
PLAN = {
    "inventory": {"mode": "committed", "base_sha": "b1", "head_sha": "h1", "diff_ref": "b1...h1",
                  "files": [changed_file("app/main.py", 10, "except Exception: pass"), changed_file("lib/util.py", 3, "n = 1")]},
    "cards": [card("ERR-01", "semantic", "errors", "major"), card("CODE-03", "mechanical", "code", "minor")],
    "jobs": [card_job("ERR-01", "app", "app/main.py"), card_job("CODE-03", "lib", "lib/util.py")],
    "slices": [{"name": "app", "files": ["app/main.py"], "languages": ["python"]},
               {"name": "lib", "files": ["lib/util.py"], "languages": ["python"]}],
    "candidates": [],
    "project_cards": {"cards": [{"rule_id": "PROJ-1", "title": "Writes go through the store", "thesis": "t", "validator": "v", "rationale": ""}]},
}
JOBS = [("ERR-01:app", "ERR-01"), ("CODE-03:lib", "CODE-03"), ("logic:app", "LOGIC"), ("logic:lib", "LOGIC"),
        ("PROJ-1:app", "PROJ-1"), ("PROJ-1:lib", "PROJ-1")]


def finding(rule_id, file, problem, severity="major"):
    return {"rule_id": rule_id, "severity": severity, "file": file, "symbol": "f", "code": f"code of {problem}",
            "problem": problem, "fix": f"fix of {problem}", "rationale": "r"}


def found(*items):
    return {"findings": list(items)}


def verdict(name, severity="major"):
    return {"verdict": name, "evidence": "opened", "final_severity": severity, "note": ""}


def refutation(refuted):
    return {"refuted": refuted, "evidence": "defended", "note": ""}


def ruling(name="upheld"):
    return {"ruling": name, "evidence": "ruled", "final_severity": "major", "note": ""}


DEFAULTS = {"findings": found(), "verdict": verdict("confirmed"), "refuted": refutation(False), "ruling": ruling()}


def aggregated(rule_id, severity, file):
    return {**finding(rule_id, file, f"{rule_id} problem", severity), "id": f"{rule_id}.1", "domain": "errors", "card_path": ""}


# The aggregated findings of stage verify: a Major one (ERR-01.1) and a Minor one (CODE-03.1).
VERIFY_FINDINGS = [aggregated("ERR-01", "major", "app/main.py"), aggregated("CODE-03", "minor", "lib/util.py")]


def workflow_args(**overrides):
    return {"root": "/repo", "stage": "all", "plan": PLAN, "design_intent": "Adds a cache.", "project_context": "",
            "agentTypes": {"finder": "craft-finder", "verifier": "craft-verifier"}, **overrides}


def call_shape_scenario():
    """Stage all in which every call answers and every call family runs once at least: ERR-01.1 is
    found, rejected, defended and ruled on; CODE-03.1 is found and confirmed."""
    answers = {"ERR-01:app": [found(finding("ERR-01", "app/main.py", "swallowed error"))],
               "CODE-03:lib": [found(finding("CODE-03", "lib/util.py", "one-letter name", "minor"))],
               "verify:ERR-01.1": [verdict("rejected")], "defend:ERR-01.1": [refutation(True)]}
    return workflow_args(), answers


def run_harness(script, args, answers=None, **runtime):
    """runtime: the harness's keys for the stubs (unregistered_types, empty_slots, pipeline_empty_slots,
    rejected_thunks_as_empty, concurrency)."""
    with tempfile.TemporaryDirectory() as tmp:
        scenario = os.path.join(tmp, "scenario.json")
        with open(scenario, "w", encoding="utf-8") as handle:
            json.dump({"args": args, "answers": answers or {}, "defaults": DEFAULTS, **runtime}, handle)
        done = subprocess.run([NODE, HARNESS, script, scenario], capture_output=True, text=True, encoding="utf-8")
    if done.returncode != 0:
        raise AssertionError(done.stderr)
    return json.loads(done.stdout)


@unittest.skipIf(NODE is None, "the workflow script runs under Node alone, and node is not on the PATH")
class Workflow(unittest.TestCase):
    """One run of the script per call of run_workflow, each answer of agent() queued under its call's label."""

    def run_workflow(self, args, answers=None, **runtime):
        outcome = run_harness(WORKFLOW, args, answers, **runtime)
        self.assertEqual(outcome["unused"], {}, "an answer queued for a label that was called fewer times")
        return outcome

    def result_of(self, args, answers=None, **runtime):
        outcome = self.run_workflow(args, answers, **runtime)
        self.assertIsNone(outcome["error"])
        return outcome

    def error_of(self, args, answers=None, **runtime):
        outcome = self.run_workflow(args, answers, **runtime)
        self.assertIsNotNone(outcome["error"], "the run was expected to stop")
        return outcome

    @staticmethod
    def labels(outcome):
        return [call["label"] for call in outcome["calls"]]

    @staticmethod
    def call(outcome, label):
        return next(call for call in outcome["calls"] if call["label"] == label)

    @staticmethod
    def by_id(result):
        return {f["id"]: f for f in result["findings"]}

    @staticmethod
    def nothing_twice(label, answer=None):
        return {label: [answer], f"{label}:retry": [answer]}


class FindStage(Workflow):
    def test_every_finder_answers_so_nothing_is_reported_as_not_run(self):
        outcome = self.result_of(workflow_args(stage="find"))
        self.assertCountEqual(self.labels(outcome), [label for label, _ in JOBS])
        self.assertEqual(outcome["result"]["not_run"], [])
        self.assertTrue(outcome["result"]["main_agent_followups"][0].startswith("Integrity"))

    def test_results_returned_as_copies_are_matched_to_their_jobs(self):
        files = {"app": "app/main.py", "lib": "lib/util.py"}
        answers = {label: [found(finding(source, files[label.split(":")[1]], label))] for label, source in JOBS}
        result = self.result_of(workflow_args(stage="find"), answers)["result"]
        self.assertCountEqual([(f["rule_id"], f["problem"]) for f in result["findings"]], [(source, label) for label, source in JOBS])

    def test_a_finder_that_returns_nothing_twice_is_not_run_not_clean(self):
        for label, source in (("ERR-01:app", "ERR-01"), ("logic:lib", "LOGIC"), ("PROJ-1:app", "PROJ-1")):
            with self.subTest(label):
                kept = "CODE-03:lib"
                answers = {**self.nothing_twice(label), kept: [found(finding("CODE-03", "lib/util.py", "kept", "minor"))]}
                outcome = self.result_of(workflow_args(stage="find"), answers)
                result = outcome["result"]
                self.assertEqual(result["not_run"], [{"stage": "find", "label": label, "source": source}])
                self.assertEqual([f["problem"] for f in result["findings"]], ["kept"])
                self.assertIn("WARNING: 1 of 6 finder job(s) returned nothing after a retry — not reviewed; see not_run", outcome["logs"])

    def test_each_kind_of_nothing_is_retried_and_then_reported(self):
        nothing = {"null": None, "no findings key": {}, "findings not a list": {"findings": "none"},
                   "a rejected call": {"reject": "usage limit reached"}}
        for name, answer in nothing.items():
            with self.subTest(name):
                result = self.result_of(workflow_args(stage="find"), self.nothing_twice("CODE-03:lib", answer))["result"]
                self.assertEqual(result["not_run"], [{"stage": "find", "label": "CODE-03:lib", "source": "CODE-03"}])

    def test_the_retry_repeats_the_prompt_and_options_under_a_retry_label(self):
        outcome = self.result_of(workflow_args(stage="find"), {"logic:app": [None]})
        first, retry = self.call(outcome, "logic:app"), self.call(outcome, "logic:app:retry")
        self.assertEqual(retry["prompt"], first["prompt"])
        self.assertEqual({**retry["options"], "label": "logic:app"}, first["options"])

    def test_a_rejected_call_is_logged_with_its_message(self):
        answers = {"CODE-03:lib": [{"reject": "usage limit reached"}], "CODE-03:lib:retry": [found()]}
        logs = self.result_of(workflow_args(stage="find"), answers)["logs"]
        self.assertIn("CODE-03:lib: agent() rejected — usage limit reached", logs)
        self.assertIn("CODE-03:lib: returned nothing — dispatched once more", logs)

    def test_a_finder_that_answers_on_the_retry_keeps_its_findings(self):
        answers = {"ERR-01:app": [None], "ERR-01:app:retry": [found(finding("ERR-01", "app/main.py", "found on the retry"))]}
        result = self.result_of(workflow_args(stage="find"), answers)["result"]
        self.assertEqual(result["not_run"], [])
        self.assertEqual([f["problem"] for f in result["findings"]], ["found on the retry"])

    def test_a_job_whose_parallel_slot_comes_back_empty_is_not_run(self):
        result = self.result_of(workflow_args(stage="find"), empty_slots=[0])["result"]
        self.assertEqual(result["not_run"], [{"stage": "find", "label": "ERR-01:app", "source": "ERR-01"}])

    def test_a_find_part_returns_a_job_not_run_as_a_raw_entry_with_null_findings(self):
        result = self.result_of(workflow_args(stage="find", part={"index": 1, "of": 2}), self.nothing_twice("logic:app"))["result"]
        self.assertEqual([entry["label"] for entry in result["raw"]], ["ERR-01:app", "logic:app", "PROJ-1:app"])
        self.assertIn({"source": "LOGIC", "label": "logic:app", "findings": None, "not_run": {"stage": "find", "label": "logic:app"}},
                      result["raw"])
        self.assertEqual(result["not_run"], [{"stage": "find", "label": "logic:app", "source": "LOGIC"}])

    def test_a_plan_error_stops_the_run_before_any_agent(self):
        plan = {**PLAN, "jobs": PLAN["jobs"] + [card_job("ERR-99", "app", "app/main.py")]}
        outcome = self.error_of(workflow_args(stage="find", plan=plan))
        self.assertIn('names rule_id "ERR-99"', outcome["error"])
        self.assertEqual(outcome["calls"], [])


class Only(Workflow):
    def test_only_runs_the_listed_jobs_and_skips_the_rest(self):
        outcome = self.result_of(workflow_args(stage="find", only=["CODE-03:lib", "logic:app"]))
        self.assertCountEqual(self.labels(outcome), ["CODE-03:lib", "logic:app"])
        self.assertIn("only: 2 of 6 job label(s) selected; the rest are skipped", outcome["logs"])
        self.assertEqual(outcome["result"]["only"], ["CODE-03:lib", "logic:app"])

    def test_only_runs_the_listed_findings_in_stage_verify(self):
        outcome = self.result_of(workflow_args(stage="verify", findings=VERIFY_FINDINGS, only=["CODE-03.1"]))
        self.assertEqual(self.labels(outcome), ["verify:CODE-03.1"])
        self.assertEqual([f["id"] for f in outcome["result"]["findings"]], ["CODE-03.1"])

    def test_an_only_that_names_an_unknown_job_or_finding_stops_the_run_before_any_agent(self):
        cases = {"a job label": (workflow_args(stage="find", only=["ERR-01:nowhere"]), "job label(s) the stage does not hold: ERR-01:nowhere"),
                 "a finding id": (workflow_args(stage="verify", findings=VERIFY_FINDINGS, only=["ERR-01.9"]),
                                  "finding id(s) the stage does not hold: ERR-01.9")}
        for name, (args, named) in cases.items():
            with self.subTest(name):
                outcome = self.error_of(args)
                self.assertIn(named, outcome["error"])
                self.assertEqual(outcome["calls"], [])

    def test_only_is_refused_outside_stage_find_and_verify(self):
        for stage, extra in (("all", {}), ("aggregate", {"raw": []})):
            with self.subTest(stage):
                outcome = self.error_of(workflow_args(stage=stage, only=["CODE-03:lib"], **extra))
                self.assertIn(f'never in stage "{stage}"', outcome["error"])
                self.assertEqual(outcome["calls"], [])


class AggregateStage(Workflow):
    RAN = {"source": "ERR-01", "label": "ERR-01:app", "findings": [finding("ERR-01", "app/main.py", "ran")]}
    NOT_RUN = {"source": "LOGIC", "label": "logic:lib", "findings": None, "not_run": {"stage": "find", "label": "logic:lib"}}
    RERUN = {"source": "LOGIC", "label": "logic:lib", "findings": [finding("LOGIC", "lib/util.py", "found on the re-run")]}

    def test_the_aggregate_stage_lists_the_not_run_entries_of_its_raw_input(self):
        outcome = self.result_of(workflow_args(stage="aggregate", raw=[self.RAN, self.NOT_RUN]))
        result = outcome["result"]
        self.assertEqual(result["not_run"], [{"stage": "find", "label": "logic:lib", "source": "LOGIC"}])
        self.assertEqual([f["problem"] for f in result["findings"]], ["ran"])
        self.assertEqual(result["raw"], [self.RAN, self.NOT_RUN])
        self.assertEqual(outcome["calls"], [])

    def test_a_rerun_joined_after_its_run_settles_the_job(self):
        for name, raw in {"the re-run after the gap": [self.RAN, self.NOT_RUN, self.RERUN],
                          "a gap after the result": [self.RAN, self.RERUN, self.NOT_RUN]}.items():
            with self.subTest(name):
                result = self.result_of(workflow_args(stage="aggregate", raw=raw))["result"]
                self.assertEqual(result["not_run"], [])
                self.assertCountEqual([f["problem"] for f in result["findings"]], ["ran", "found on the re-run"])

    def test_a_raw_entry_that_is_neither_a_result_nor_a_not_run_record_stops_the_run(self):
        malformed = {"findings missing": {"source": "ERR-01"},
                     "findings null without a mark": {"source": "LOGIC", "findings": None},
                     "a mark of another stage": {"source": "LOGIC", "findings": None, "not_run": {"stage": "verify", "label": "x"}}}
        for name, entry in malformed.items():
            with self.subTest(name):
                outcome = self.error_of(workflow_args(stage="aggregate", raw=[self.RAN, entry]))
                self.assertIn(f'raw entry 1 (source "{entry["source"]}") holds neither a findings array nor a not-run record', outcome["error"])


class VerifyStage(Workflow):
    def verify_args(self, findings=None):
        return workflow_args(stage="verify", findings=findings or VERIFY_FINDINGS)

    def test_a_skeptic_that_returns_nothing_twice_leaves_the_finding_unsettled(self):
        outcome = self.result_of(self.verify_args(), self.nothing_twice("verify:CODE-03.1"))
        result = outcome["result"]
        unsettled = self.by_id(result)["CODE-03.1"]
        self.assertNotIn("verdict", unsettled)
        self.assertEqual(unsettled["not_run"], {"stage": "verify", "label": "verify:CODE-03.1"})
        self.assertNotIn("defend:CODE-03.1", self.labels(outcome))
        self.assertEqual((result["tally"]["unsettled"], result["tally"]["confirmed"]), (1, 1))
        self.assertNotIn("unverified", result["tally"])
        self.assertEqual(result["not_run"], [{"stage": "verify", "label": "verify:CODE-03.1", "id": "CODE-03.1"}])
        self.assertIn("WARNING: 1 finding(s) unsettled after a retry (1 without a verdict, 0 without a defense, 0 without a ruling)"
                      " — not judged; see not_run", outcome["logs"])

    def test_a_finding_whose_pipeline_slot_comes_back_empty_is_unsettled(self):
        result = self.result_of(self.verify_args(), pipeline_empty_slots=[1])["result"]
        self.assertEqual(self.by_id(result)["CODE-03.1"]["not_run"], {"stage": "verify", "label": "verify:CODE-03.1"})
        self.assertEqual(self.by_id(result)["ERR-01.1"]["verdict"]["verdict"], "confirmed")

    def test_results_returned_as_copies_are_matched_to_their_findings(self):
        answers = {"verify:ERR-01.1": [verdict("downgraded", "minor")], "verify:CODE-03.1": [verdict("upgraded", "major")]}
        findings = self.by_id(self.result_of(self.verify_args(), answers)["result"])
        self.assertEqual((findings["ERR-01.1"]["verdict"]["verdict"], findings["CODE-03.1"]["verdict"]["verdict"]),
                         ("downgraded", "upgraded"))

    def test_a_finding_entering_verify_drops_the_outcome_of_an_earlier_run(self):
        stale = {**VERIFY_FINDINGS[0], "verdict": verdict("rejected"), "defense": refutation(True), "ruling": ruling("refuted"),
                 "not_run": {"stage": "defend", "label": "defend:ERR-01.1"}}
        result = self.result_of(self.verify_args([stale]), self.nothing_twice("verify:ERR-01.1"))["result"]
        out = self.by_id(result)["ERR-01.1"]
        self.assertFalse({"verdict", "defense", "ruling"} & set(out))
        self.assertEqual(out["not_run"], {"stage": "verify", "label": "verify:ERR-01.1"})


class RefuteStage(Workflow):
    def run_rejected(self, answers):
        return self.result_of(workflow_args(stage="verify", findings=VERIFY_FINDINGS),
                              {"verify:ERR-01.1": [verdict("rejected")], **answers})

    def test_a_defense_that_returns_nothing_twice_leaves_the_rejection_unsettled_not_upheld(self):
        outcome = self.run_rejected(self.nothing_twice("defend:ERR-01.1"))
        result = outcome["result"]
        out = self.by_id(result)["ERR-01.1"]
        self.assertEqual(out["verdict"]["verdict"], "rejected")
        self.assertFalse({"defense", "ruling"} & set(out))
        self.assertEqual(out["not_run"], {"stage": "defend", "label": "defend:ERR-01.1"})
        self.assertNotIn("arbiter:ERR-01.1", self.labels(outcome))
        self.assertEqual((result["tally"]["rejected"], result["tally"]["unsettled"]), (0, 1))

    def test_a_ruling_that_returns_nothing_twice_leaves_the_rejection_unsettled(self):
        outcome = self.run_rejected({"defend:ERR-01.1": [refutation(True)], **self.nothing_twice("arbiter:ERR-01.1")})
        out = self.by_id(outcome["result"])["ERR-01.1"]
        self.assertEqual(out["defense"], refutation(True))
        self.assertNotIn("ruling", out)
        self.assertEqual(out["not_run"], {"stage": "arbiter", "label": "arbiter:ERR-01.1"})
        self.assertEqual(outcome["result"]["tally"]["unsettled"], 1)

    def test_a_defense_that_does_not_refute_upholds_the_rejection(self):
        result = self.run_rejected({})["result"]
        out = self.by_id(result)["ERR-01.1"]
        self.assertEqual(out["defense"], refutation(False))
        self.assertNotIn("not_run", out)
        self.assertEqual((result["tally"]["rejected"], result["tally"]["unsettled"]), (1, 0))

    def test_a_defense_that_answers_on_the_retry_goes_on_to_the_arbiter(self):
        outcome = self.run_rejected({"defend:ERR-01.1": [None], "defend:ERR-01.1:retry": [refutation(True)]})
        self.assertIn("arbiter:ERR-01.1", self.labels(outcome))
        self.assertEqual(self.by_id(outcome["result"])["ERR-01.1"]["ruling"], ruling())


class UnregisteredType(Workflow):
    FALLBACK = f"agent type {FINDER} is not registered in this session; its calls run on the default agent"

    def test_a_type_the_session_does_not_register_falls_back_to_the_default_agent_once(self):
        outcome = self.result_of(workflow_args(stage="find"), unregistered_types=[FINDER])
        for label, _ in JOBS:
            calls = [call["options"].get("agentType") for call in outcome["calls"] if call["label"] == label]
            self.assertEqual(calls, [FINDER, None], label)
        self.assertEqual(outcome["logs"].count(self.FALLBACK), 1)
        self.assertFalse([label for label in self.labels(outcome) if label.endswith(":retry")])
        self.assertEqual(outcome["result"]["unregistered_types"], [FINDER])
        self.assertEqual(outcome["result"]["not_run"], [])

    def test_after_the_first_refusal_every_call_of_the_type_goes_straight_to_the_default_agent(self):
        outcome = self.result_of(workflow_args(stage="find"), unregistered_types=[FINDER], concurrency=1)
        self.assertEqual(sum(1 for call in outcome["calls"] if call["options"].get("agentType") == FINDER), 1)
        self.assertEqual(len(outcome["calls"]), len(JOBS) + 1)

    def test_a_fallback_call_that_returns_nothing_is_retried_on_the_default_agent_and_reported(self):
        outcome = self.result_of(workflow_args(stage="find"), self.nothing_twice("ERR-01:app"), unregistered_types=[FINDER])
        self.assertNotIn("agentType", self.call(outcome, "ERR-01:app:retry")["options"])
        self.assertEqual(outcome["result"]["not_run"], [{"stage": "find", "label": "ERR-01:app", "source": "ERR-01"}])

    def test_a_registered_type_keeps_its_calls_when_another_type_falls_back(self):
        outcome = self.result_of(workflow_args(), {"ERR-01:app": [found(finding("ERR-01", "app/main.py", "kept"))]},
                                 unregistered_types=[VERIFIER])
        finder_types = {call["options"].get("agentType") for call in outcome["calls"] if call["options"]["phase"] == "Find"}
        verify_types = [call["options"].get("agentType") for call in outcome["calls"] if call["label"] == "verify:ERR-01.1"]
        self.assertEqual(finder_types, {FINDER})
        self.assertEqual(verify_types, [VERIFIER, None])
        self.assertEqual(outcome["result"]["unregistered_types"], [VERIFIER])

    def test_a_rejection_naming_something_else_not_found_is_a_failed_call_not_a_missing_type(self):
        outcome = self.result_of(workflow_args(stage="find"), self.nothing_twice("CODE-03:lib", {"reject": "file not found"}))
        types = [call["options"].get("agentType") for call in outcome["calls"] if call["label"].startswith("CODE-03:lib")]
        self.assertEqual(types, [FINDER, FINDER])
        self.assertEqual(outcome["result"]["not_run"], [{"stage": "find", "label": "CODE-03:lib", "source": "CODE-03"}])
        self.assertFalse([line for line in outcome["logs"] if "is not registered" in line])


class CallShape(Workflow):
    def test_each_first_call_keeps_its_options(self):
        args, answers = call_shape_scenario()
        outcome = self.result_of(args, answers)

        def options(label, phase, effort, agent_type):
            return {"label": label, "phase": phase, "model": "opus", "effort": effort, "agentType": agent_type}

        expected = {"CODE-03:lib": options("CODE-03:lib", "Find", "high", FINDER),
                    "ERR-01:app": options("ERR-01:app", "Find", "xhigh", FINDER),
                    "logic:app": options("logic:app", "Find", "xhigh", FINDER),
                    "PROJ-1:lib": options("PROJ-1:lib", "Find", "xhigh", FINDER),
                    "verify:ERR-01.1": options("verify:ERR-01.1", "Verify", "xhigh", VERIFIER),
                    "verify:CODE-03.1": options("verify:CODE-03.1", "Verify", "xhigh", VERIFIER),
                    "defend:ERR-01.1": options("defend:ERR-01.1", "Refute", "xhigh", VERIFIER),
                    "arbiter:ERR-01.1": options("arbiter:ERR-01.1", "Refute", "xhigh", VERIFIER)}
        self.assertEqual({label: self.call(outcome, label)["options"] for label in expected}, expected)


class Followups(Workflow):
    def test_the_first_followup_names_every_gap_and_the_calls_that_run_them_again(self):
        answers = {"ERR-01:app": [found(finding("ERR-01", "app/main.py", "rejected one"))],
                   "CODE-03:lib": [found(finding("CODE-03", "lib/util.py", "unverified one", "minor"))],
                   **self.nothing_twice("logic:lib"), **self.nothing_twice("verify:CODE-03.1"),
                   "verify:ERR-01.1": [verdict("rejected")], **self.nothing_twice("defend:ERR-01.1")}
        first = self.result_of(workflow_args(), answers)["result"]["main_agent_followups"][0]
        self.assertTrue(first.startswith("Not reviewed: 1 finder job(s) returned nothing after a retry — logic:lib; "
                                         "2 finding(s) unsettled after a retry — ERR-01.1 (defend), CODE-03.1 (verify)"), first)
        self.assertIn("missing, not clean", first)
        self.assertIn("--stage find --only 'logic:lib'", first)
        self.assertIn("--stage aggregate --raw <this run's output> --raw <that run's output>", first)
        self.assertIn("--stage verify --findings craft/findings.json --only 'ERR-01.1' --only 'CODE-03.1'", first)
        self.assertIn("scripts/merge-parts.py --stage verify --out craft/verdicts.json craft/verdicts.json <that run's output>", first)

    def test_an_unregistered_type_adds_the_degraded_followup(self):
        followups = self.result_of(workflow_args(stage="find"), unregistered_types=[FINDER])["result"]["main_agent_followups"]
        self.assertTrue(followups[0].startswith(f"Degraded: agent type(s) {FINDER} are not registered in this session"), followups[0])
        self.assertIn("name that in the report's Passes line", followups[0])

    def test_a_run_without_a_gap_opens_its_followups_with_the_integrity_check(self):
        followups = self.result_of(workflow_args())["result"]["main_agent_followups"]
        self.assertTrue(followups[0].startswith("Integrity"), followups[0])
        self.assertFalse([line for line in followups if line.startswith(("Not reviewed", "Degraded"))])


if __name__ == "__main__":
    unittest.main()
