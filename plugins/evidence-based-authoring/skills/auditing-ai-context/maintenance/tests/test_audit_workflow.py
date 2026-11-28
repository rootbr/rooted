"""audit-workflow.js run through audit_workflow_harness.mjs: an auditor that returned nothing, its retry
and the cards reported as not run; the default tiers, their overrides and "inherit"; and skipCards."""
from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
SKILL = TESTS.parents[1]
WORKFLOW = SKILL / "scripts" / "audit-workflow.js"
HARNESS = TESTS / "audit_workflow_harness.mjs"
NODE = shutil.which("node")

CARDS_DIR = "/plugins/evidence-based-authoring/skills/auditing-ai-context/references/rule-cards"


def card(rule_id, check_kind, *target_types):
    return {"rule_id": rule_id, "path": f"{CARDS_DIR}/{rule_id.lower()}.md", "applies_to_target": list(target_types),
            "check_kind": check_kind, "severity_default": "medium"}


# Five jobs: SKILL.md runs R-20 and R-43, guide.md runs R-20, R-43 and D-01.
INDEX = {"cards": [card("R-20", "mechanical", "skill", "doc"), card("R-43", "semantic", "skill", "doc"),
                   card("D-01", "semantic", "doc")]}
AUDITOR = "evidence-based-authoring:audit-subagent"
SKILL_MD = {"path": "/work/SKILL.md", "name": "SKILL.md", "tier": "skill", "target_type": "skill"}
GUIDE_MD = {"path": "/work/guide.md", "name": "guide.md", "tier": "doc", "target_type": "doc"}


def workflow_args(**overrides):
    return {"cardsDir": CARDS_DIR, "invPath": "tmp/audit-inventory.md", "targets": [SKILL_MD, GUIDE_MD], **overrides}


def patches(rule_id, current):
    return {"patches": [{"rule_id": rule_id, "location": {"section": "Intro"}, "current": current, "proposed": None,
                         "justification": f"{rule_id} flags this", "severity": "medium", "needs_human": True}]}


@unittest.skipIf(NODE is None, "the workflow script runs under Node alone, and node is not on the PATH")
class Workflow(unittest.TestCase):
    """One run of the script per call of run_workflow, each answer of agent() queued under its call's label."""

    def run_workflow(self, args, answers=None, **runtime):
        """runtime: the harness's keys for parallel(), empty_slots and rejected_thunks_as_empty."""
        with tempfile.TemporaryDirectory() as tmp:
            scenario = Path(tmp) / "scenario.json"
            scenario.write_text(json.dumps({"args": args, "index": INDEX, "answers": answers or {}, **runtime}),
                                encoding="utf-8")
            done = subprocess.run([NODE, str(HARNESS), str(WORKFLOW), str(scenario)],
                                  capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(done.returncode, 0, done.stderr)
        outcome = json.loads(done.stdout)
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
    def options(outcome, label):
        return next(call["options"] for call in outcome["calls"] if call["label"] == label)


class NothingReturned(Workflow):
    def test_every_auditor_returns_so_no_card_is_reported_as_not_run(self):
        result = self.result_of(workflow_args())["result"]
        self.assertEqual(result["not_run"], [])
        self.assertEqual((result["agents_run"], result["agents_returned"]), (5, 5))
        self.assertFalse([entry for entry in result["main_agent_followups"] if entry.startswith("Not audited")])

    def test_results_returned_as_copies_are_still_matched_to_their_jobs(self):
        jobs = [("SKILL.md", "R-20"), ("SKILL.md", "R-43"), ("guide.md", "R-20"), ("guide.md", "R-43"), ("guide.md", "D-01")]
        answers = {f"{rule_id}:{file}": [patches(rule_id, f"{rule_id} in {file}")] for file, rule_id in jobs}
        result = self.result_of(workflow_args(), answers)["result"]
        self.assertEqual(result["not_run"], [])
        self.assertEqual(result["agents_returned"], 5)
        self.assertCountEqual([(p["file"], p["rule_id"], p["current"]) for p in result["patches"]],
                              [(file, rule_id, f"{rule_id} in {file}") for file, rule_id in jobs])

    def test_an_auditor_that_returns_nothing_twice_stands_in_not_run_without_a_patch(self):
        answers = {"R-43:SKILL.md": [None], "R-43:SKILL.md:retry": [None], "R-43:guide.md": [patches("R-43", "kept")]}
        outcome = self.result_of(workflow_args(), answers)
        result = outcome["result"]
        self.assertEqual(result["not_run"], [{"file": "SKILL.md", "rule_id": "R-43"}])
        self.assertEqual([label for label in self.labels(outcome) if label.startswith("R-43:SKILL.md")],
                         ["R-43:SKILL.md", "R-43:SKILL.md:retry"])
        self.assertEqual([(p["file"], p["rule_id"]) for p in result["patches"]], [("guide.md", "R-43")])
        self.assertEqual((result["agents_run"], result["agents_returned"]), (5, 4))
        self.assertIn("WARNING: 1 of 5 auditor(s) returned no patches after a retry — their cards were not audited; "
                      "see not_run", outcome["logs"])

    def test_the_retry_repeats_the_prompt_and_options_under_a_retry_label(self):
        outcome = self.result_of(workflow_args(), {"R-20:guide.md": [None]})
        first, retry = (next(call for call in outcome["calls"] if call["label"] == label)
                        for label in ("R-20:guide.md", "R-20:guide.md:retry"))
        self.assertEqual(retry["prompt"], first["prompt"])
        self.assertEqual({**retry["options"], "label": first["label"]}, first["options"])

    def test_each_kind_of_nothing_is_retried_and_then_reported(self):
        nothing = {"null": None, "no patches key": {}, "patches not a list": {"patches": "none"},
                   "a rejected call": {"reject": "usage limit reached"}}
        for name, answer in nothing.items():
            with self.subTest(name):
                answers = {"D-01:guide.md": [answer], "D-01:guide.md:retry": [answer]}
                result = self.result_of(workflow_args(), answers)["result"]
                self.assertEqual(result["not_run"], [{"file": "guide.md", "rule_id": "D-01"}])

    def test_a_rejected_call_is_logged_with_its_message(self):
        answers = {"D-01:guide.md": [{"reject": "usage limit reached"}], "D-01:guide.md:retry": [None]}
        logs = self.result_of(workflow_args(), answers)["logs"]
        self.assertIn("D-01:guide.md: agent() rejected — usage limit reached", logs)

    def test_an_auditor_that_returns_on_the_retry_keeps_its_patches(self):
        answers = {"R-43:SKILL.md": [None], "R-43:SKILL.md:retry": [patches("R-43", "found on the retry")]}
        result = self.result_of(workflow_args(), answers)["result"]
        self.assertEqual(result["not_run"], [])
        self.assertEqual([(p["file"], p["rule_id"], p["current"]) for p in result["patches"]],
                         [("SKILL.md", "R-43", "found on the retry")])
        self.assertEqual(result["agents_returned"], 5)

    def test_an_unregistered_agent_type_ends_the_run_naming_the_type_without_a_retry(self):
        not_found = {"reject": f"agent type '{AUDITOR}' not found"}
        for name, runtime in {"parallel() rejects": {}, "parallel() empties the slot": {"rejected_thunks_as_empty": True}}.items():
            with self.subTest(name):
                outcome = self.error_of(workflow_args(agentType=AUDITOR), {"R-43:SKILL.md": [not_found]}, **runtime)
                self.assertIn(f'agent type "{AUDITOR}" is not registered in this session', outcome["error"])
                self.assertNotIn("R-43:SKILL.md:retry", self.labels(outcome))

    def test_any_other_rejection_is_retried_and_then_listed_in_not_run(self):
        usage_limit = {"reject": "usage limit reached"}
        answers = {"R-43:SKILL.md": [usage_limit], "R-43:SKILL.md:retry": [usage_limit]}
        outcome = self.result_of(workflow_args(agentType=AUDITOR), answers)
        self.assertIn("R-43:SKILL.md:retry", self.labels(outcome))
        self.assertEqual(outcome["result"]["not_run"], [{"file": "SKILL.md", "rule_id": "R-43"}])

    def test_a_job_whose_parallel_slot_comes_back_empty_stands_in_not_run(self):
        result = self.result_of(workflow_args(), empty_slots=[0])["result"]
        self.assertEqual(result["not_run"], [{"file": "SKILL.md", "rule_id": "R-20"}])
        self.assertEqual(result["agents_returned"], 4)

    def test_the_first_followup_names_the_cards_not_run_by_file(self):
        answers = {label: [None] for job in ("R-20:SKILL.md", "R-43:SKILL.md", "D-01:guide.md")
                   for label in (job, f"{job}:retry")}
        first = self.result_of(workflow_args(), answers)["result"]["main_agent_followups"][0]
        self.assertTrue(first.startswith("Not audited: 3 auditor(s) returned no patches after a retry"), first)
        self.assertIn("SKILL.md: R-20, R-43; guide.md: D-01", first)
        self.assertIn("missing, not clean", first)
        self.assertIn("each target's `cards` set to its listed rule ids", first)


class Tiers(Workflow):
    @staticmethod
    def tier(options):
        return {key: options[key] for key in ("model", "effort") if key in options}

    def test_without_tier_keys_each_call_runs_on_its_default_tier(self):
        outcome = self.result_of(workflow_args())
        tiers = {label: self.tier(self.options(outcome, label)) for label in ("index-cards", "R-20:SKILL.md", "R-43:SKILL.md")}
        self.assertEqual(tiers, {"index-cards": {"model": "haiku", "effort": "low"},
                                 "R-20:SKILL.md": {"model": "haiku", "effort": "low"},
                                 "R-43:SKILL.md": {"model": "sonnet", "effort": "medium"}})

    def test_an_override_replaces_its_key_alone_and_inherit_leaves_the_key_out_of_the_call(self):
        args = workflow_args(modelByCheckKind={"semantic": "opus"}, effortByCheckKind={"mechanical": "inherit"},
                             indexModel="inherit")
        outcome = self.result_of(args)
        tiers = {label: self.tier(self.options(outcome, label)) for label in ("index-cards", "R-20:SKILL.md", "R-43:SKILL.md")}
        self.assertEqual(tiers, {"index-cards": {"effort": "low"},
                                 "R-20:SKILL.md": {"model": "haiku"},
                                 "R-43:SKILL.md": {"model": "opus", "effort": "medium"}})

    def test_a_tier_value_outside_its_list_stops_the_run_before_any_agent(self):
        cases = {"a model by check kind": ({"modelByCheckKind": {"semantic": "gpt"}}, 'modelByCheckKind.semantic = "gpt"'),
                 "an effort by check kind": ({"effortByCheckKind": {"mechanical": "huge"}},
                                             'effortByCheckKind.mechanical = "huge"'),
                 "the index model": ({"indexModel": "large"}, 'indexModel = "large"'),
                 "the index effort": ({"indexEffort": None}, "indexEffort = null"),
                 "a map that is no object": ({"modelByCheckKind": "haiku"}, 'modelByCheckKind = "haiku"')}
        for name, (override, named) in cases.items():
            with self.subTest(name):
                outcome = self.error_of(workflow_args(**override))
                self.assertIn(named, outcome["error"])
                self.assertEqual(outcome["calls"], [])


    def test_a_key_that_names_no_check_kind_stops_the_run_before_any_agent(self):
        for key, value in (("modelByCheckKind", "haiku"), ("effortByCheckKind", "low")):
            with self.subTest(key):
                outcome = self.error_of(workflow_args(**{key: {"mechnical": value}}))
                self.assertIn(f"{key}.mechnical names no check_kind", outcome["error"])
                self.assertEqual(outcome["calls"], [])


class SkipCards(Workflow):
    def test_a_skipped_card_is_dropped_for_every_target_after_its_allowlist(self):
        guide = {**GUIDE_MD, "cards": ["R-20", "D-01"]}
        outcome = self.result_of(workflow_args(targets=[SKILL_MD, guide], skipCards=["R-20"]))
        self.assertCountEqual(self.labels(outcome), ["index-cards", "R-43:SKILL.md", "D-01:guide.md"])
        self.assertEqual(outcome["result"]["agents_run"], 2)
        self.assertIn("skipCards dropped 2 job(s) across 2 file(s): R-20", outcome["logs"])

    def test_an_id_the_index_does_not_hold_stops_the_run_after_the_index(self):
        outcome = self.error_of(workflow_args(skipCards=["R-99"]))
        self.assertIn('skipCards names unknown rule_id "R-99"', outcome["error"])
        self.assertEqual(self.labels(outcome), ["index-cards"])

    def test_skipcards_that_is_not_a_list_of_ids_stops_the_run_before_any_agent(self):
        for skip in ("R-20", ["R-20", 20], {"R-20": True}):
            with self.subTest(skip=skip):
                outcome = self.error_of(workflow_args(skipCards=skip))
                self.assertIn(f"skipCards = {json.dumps(skip, separators=(',', ':'))}", outcome["error"])
                self.assertEqual(outcome["calls"], [])

    def test_a_target_left_with_no_card_stops_the_run(self):
        outcome = self.error_of(workflow_args(targets=[SKILL_MD], skipCards=["R-20", "R-43"]))
        self.assertIn('target "SKILL.md" (target_type "skill") has no card left after skipCards dropped 2',
                      outcome["error"])
        self.assertEqual(self.labels(outcome), ["index-cards"])

    def test_allow_no_cards_lets_a_target_left_with_no_card_pass_with_a_warning(self):
        skill = {**SKILL_MD, "allow_no_cards": True}
        outcome = self.result_of(workflow_args(targets=[skill, GUIDE_MD], skipCards=["R-20", "R-43"]))
        self.assertCountEqual(self.labels(outcome), ["index-cards", "D-01:guide.md"])
        self.assertIn('WARNING: target "SKILL.md" (target_type "skill") has no card left after skipCards dropped 2 '
                      "— nothing would be audited for it", outcome["logs"])


if __name__ == "__main__":
    unittest.main()
