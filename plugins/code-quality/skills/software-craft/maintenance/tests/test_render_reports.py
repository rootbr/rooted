#!/usr/bin/env python3
"""Unit tests for the one-line source pointer of a finding: cardlib.source_pointer on provenance
lines of each shape, and render-reports.py reading it from the provenance map of a card's
directory, on a fixture skill in a temporary directory; the severity layout of the review
report: critical findings beside major ones, their count, and the recommendation each sets with its
basis; unfinished work: a finding no agent judged to the end stands as unsettled and a finder job that
did not run as not reviewed, in both reports; the location's line and the minor findings' fenced code;
what was not searched and the jobs that ran clean; and bold on the recommendation's verdict alone.

Run:  python3 -m unittest discover -s maintenance/tests -p 'test_*.py'   (from the skill directory)
"""
import contextlib
import importlib.util
import io
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
SCRIPTS = os.path.join(SKILL, "scripts")
sys.path.insert(0, SCRIPTS)
import cardlib  # noqa: E402

spec = importlib.util.spec_from_file_location("render_reports", os.path.join(SCRIPTS, "render-reports.py"))
rr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rr)

TAIL = " · topic: errors (research/software-craft/errors.md) · formulation: none · reception: not contested · notes: confidence high"
LINES = {
    "ERR-01": ("- **ERR-01** · RFC 9110 §15.5.1 (https://www.rfc-editor.org/rfc/rfc9110#section-15.5.1), fetched — "
               "\"The 400 (Bad Request) status code indicates that the server cannot or will not process the request\"; "
               "CWE-20, fetched — \"The product receives input\"" + TAIL),
    "ERR-02": ("- **ERR-02** · Go project, \"Keeping Your Modules Compatible\" (golang/website _content/blog/module-compatibility.md) "
               "(fetched): \"add, don't change or remove\"" + TAIL),
    "ERR-03": ("- **ERR-03** · Soto, J.; McCall, J., SE-0117 \"Allow distinguishing between public access and public overridability\", "
               "**relayed** — \"a statement\"; Ruff B006" + TAIL),
    "ERR-04": "- **ERR-04** · " + "Python documentation, `Doc/library/" + "x" * 200 + ".rst`, fetched — \"a statement\"" + TAIL,
    "ERR-05": ("- **ERR-05** · SEI CERT Oracle Coding Standard for Java, LCK09-J \"Do not perform operations that can block "
               "while holding a lock\" — **unfetched** (wiki.sei.cmu.edu blocked); SpotBugs SWL_SLEEP_WITH_LOCK_HELD" + TAIL),
}


class SourcePointer(unittest.TestCase):
    def test_the_first_citation_is_cut_before_its_quoted_statement(self):
        self.assertEqual(cardlib.source_pointer(LINES["ERR-01"]),
                         "RFC 9110 §15.5.1 (https://www.rfc-editor.org/rfc/rfc9110#section-15.5.1)")

    def test_a_quoted_title_stays_and_a_statement_after_a_colon_is_cut(self):
        self.assertEqual(cardlib.source_pointer(LINES["ERR-02"]),
                         "Go project, \"Keeping Your Modules Compatible\" (golang/website _content/blog/module-compatibility.md)")

    def test_an_author_list_is_one_citation(self):
        self.assertEqual(cardlib.source_pointer(LINES["ERR-03"]),
                         "Soto, J.; McCall, J., SE-0117 \"Allow distinguishing between public access and public overridability\"")

    def test_a_status_set_off_by_a_dash_ends_the_pointer_and_the_quoted_title_stays(self):
        self.assertEqual(cardlib.source_pointer(LINES["ERR-05"]),
                         "SEI CERT Oracle Coding Standard for Java, LCK09-J \"Do not perform operations that can block while holding a lock\"")

    def test_a_long_citation_is_cut_at_160_characters_with_its_code_span_closed(self):
        pointer = cardlib.source_pointer(LINES["ERR-04"])
        self.assertEqual(len(pointer), 161)
        self.assertTrue(pointer.endswith("x…`"), pointer)

    def test_the_map_path_sits_in_the_maintainer_directory_of_the_skill(self):
        self.assertEqual(cardlib.provenance_map_path("references/craft-cards-python/"),
                         os.path.join("maintenance", "craft-cards-python-provenance.md"))
        self.assertEqual(cardlib.provenance_map_path("/s/skill/references/craft-cards"),
                         os.path.join("/s/skill", "maintenance", "craft-cards-provenance.md"))


class RenderedRuleLine(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        cards = os.path.join(self.tmp, "references", "craft-cards")
        os.makedirs(cards)
        os.makedirs(os.path.join(self.tmp, "maintenance"))
        with open(os.path.join(self.tmp, "maintenance", "craft-cards-provenance.md"), "w", encoding="utf-8") as handle:
            handle.write("# Craft-cards provenance map\n\n---\n\n## ERR — errors\n\n" + "\n".join(LINES.values()) + "\n")
        self.cards = {rid: {"rule_id": rid, "title": f"Title of {rid}", "path": os.path.join(cards, f"{rid.lower()}--card.md")}
                      for rid in ("ERR-01", "ERR-09")}
        rr.provenance_lines.cache_clear()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def finding(self, rule_id):
        return {"rule_id": rule_id, "id": f"{rule_id}.1", "severity": "major", "file": "app.py", "symbol": "f",
                "code": "raise ValueError()", "problem": "p", "fix": "raise ValueError(text)", "rationale": "r",
                "verdict": {"verdict": "confirmed", "final_severity": "major"}}

    def test_a_major_finding_carries_the_pointer_of_its_provenance_line(self):
        report, _rejections, _summary = rr.render([self.finding("ERR-01")], {"cards": list(self.cards.values())}, rr.ReportText("T", ""))
        grave_section = report[report.index("## Critical & Major Findings"):report.index("## Minor & Suggestions")]
        self.assertIn("- Rule: `ERR-01` — RFC 9110 §15.5.1 (https://www.rfc-editor.org/rfc/rfc9110#section-15.5.1)", grave_section)

    def test_a_card_without_a_provenance_line_shows_its_id_alone(self):
        self.assertEqual(rr.rule_line(self.finding("ERR-09"), self.cards), "`ERR-09`")


class SeverityLayout(unittest.TestCase):
    def logic_finding(self, severity):
        return {"rule_id": "LOGIC", "id": "LOGIC.1", "severity": severity, "file": "app.py", "symbol": "save",
                "code": "store.write(row)", "problem": "the row is written twice", "fix": "store.write_once(row)",
                "rationale": "a retry repeats the write", "verdict": {"verdict": "confirmed", "final_severity": severity}}

    def test_a_confirmed_critical_finding_blocks_and_is_shown_in_full(self):
        report, _rejections, summary = rr.render([self.logic_finding("critical")], {"cards": []}, rr.ReportText("T", ""))
        self.assertIn("- Findings: 1 (1 critical, 0 major, 0 minor, 0 suggestion)", report)
        self.assertIn("- Recommendation: **Block** — 1 critical finding(s)", summary)
        marks = ["## Critical & Major Findings", "### LOGIC.1: ", "- Severity: Critical", "## Minor & Suggestions"]
        positions = [report.index(mark) for mark in marks]
        self.assertEqual(positions, sorted(positions))

    def test_the_gravest_severity_shown_sets_the_recommendation(self):
        expected = {"critical": "**Block** — 1 critical finding(s)", "major": "**Fix before merge** — 1 major finding(s)",
                    "minor": "**Merge with fixes** — 1 minor finding(s)", "suggestion": "**Merge** — no critical, major or minor finding"}
        for severity, recommendation in expected.items():
            with self.subTest(severity=severity):
                report, _rejections, _summary = rr.render([self.logic_finding(severity)], {"cards": []}, rr.ReportText("T", ""))
                self.assertIn(f"- Recommendation: {recommendation}\n", report + "\n")


class UnfinishedWork(unittest.TestCase):
    """A finding no agent judged to the end, and a finder job that did not run, in both reports."""

    PLAN = {"cards": [], "project_cards": {"cards": [{"rule_id": "PROJ-1", "title": "Writes go through the store"}]}}
    NOT_REVIEWED = [{"stage": "find", "label": "PROJ-1:lib", "source": "PROJ-1"}, {"stage": "find", "label": "logic:app", "source": "LOGIC"}]

    @staticmethod
    def logic_finding(ordinal, severity="major", **outcome):
        return {"rule_id": "LOGIC", "id": f"LOGIC.{ordinal}", "severity": severity, "file": "app.py", "symbol": f"save{ordinal}",
                "code": "store.write(row)", "problem": f"problem {ordinal}", "fix": "store.write_once(row)", "rationale": "r", **outcome}

    @staticmethod
    def section(text, heading):
        start = text.index(heading)
        following = text.find("\n## ", start + len(heading))
        return text[start:following if following != -1 else len(text)]

    def render(self, findings, not_reviewed=()):
        return rr.render(findings, self.PLAN, rr.ReportText("T", ""), list(not_reviewed))

    def test_a_finding_without_a_verdict_is_unsettled_not_confirmed(self):
        for name, finding in {"no verdict": self.logic_finding(1),
                              "a verify mark": self.logic_finding(1, not_run={"stage": "verify", "label": "verify:LOGIC.1"})}.items():
            with self.subTest(name):
                report, rejections, _summary = self.render([finding])
                self.assertIn("- Findings: 0 (0 critical, 0 major, 0 minor, 0 suggestion)", report)
                self.assertIn("1 unsettled", report)
                self.assertIn("### LOGIC.1: ", self.section(report, "## Unsettled findings"))
                self.assertIn("- Not answered: the skeptic (verify)", self.section(report, "## Unsettled findings"))
                self.assertIn("### LOGIC.1: ", self.section(rejections, "## Unsettled Findings"))
                self.assertIn("- Unsettled (not judged): 1", rejections)

    def test_a_rejection_without_a_defense_or_ruling_is_unsettled_not_rejected(self):
        rejected = {"verdict": "rejected", "evidence": "a guard above", "final_severity": "major", "note": ""}
        cases = {"defend": ({}, "the second skeptic (defend)"),
                 "arbiter": ({"defense": {"refuted": True, "evidence": "the guard misses None", "note": ""}}, "the arbiter (arbiter)")}
        for stage, (extra, side) in cases.items():
            with self.subTest(stage):
                finding = self.logic_finding(1, verdict=rejected, not_run={"stage": stage, "label": f"{stage}:LOGIC.1"}, **extra)
                report, rejections, _summary = self.render([finding])
                self.assertIn("None.", self.section(rejections, "## Rejected Findings"))
                self.assertIn("- Rejected: 0", rejections)
                self.assertIn(f"- Not answered: {side}", self.section(report, "## Unsettled findings"))
                self.assertIn("- Rejection: a guard above", self.section(report, "## Unsettled findings"))
                self.assertIn(f"- Not answered: {side}", self.section(rejections, "## Unsettled Findings"))

    def test_a_finder_job_that_did_not_run_is_listed_as_not_reviewed_in_both_reports(self):
        report, rejections, _summary = self.render([], self.NOT_REVIEWED)
        for text, heading in ((report, "## Not reviewed"), (rejections, "## Not Reviewed")):
            listed = self.section(text, heading)
            self.assertIn("- `PROJ-1:lib` — `PROJ-1` · Writes go through the store", listed)
            self.assertIn("- `logic:app` — `LOGIC` · logic and correctness pass", listed)
        self.assertIn("- Finder jobs not reviewed: 2", rejections)

    # The calls the recommendation of an incomplete review names for NOT_REVIEWED and for LOGIC.1 unsettled.
    FIND_RUN = ("run the jobs again with `scripts/bundle-run.py <the run's options> --stage find --only 'PROJ-1:lib' --only 'logic:app'`"
                " and verify what they find")
    VERIFY_RUN = "settle the findings with `scripts/bundle-run.py <the run's options> --stage verify --findings craft/findings.json --only 'LOGIC.1'`"

    def confirmed(self, ordinal, severity):
        return self.logic_finding(ordinal, severity, verdict={"verdict": "confirmed", "final_severity": severity})

    def recommendation_of(self, findings, not_reviewed=()):
        _report, _rejections, summary = self.render(findings, not_reviewed)
        return [line for line in summary if line.startswith("- Recommendation:")]

    def test_the_not_reviewed_line_counts_the_gaps_and_stands_at_zero_on_a_complete_review(self):
        _report, _rejections, summary = self.render([self.logic_finding(1), self.confirmed(2, "minor")], self.NOT_REVIEWED)
        self.assertIn("- Not reviewed: 2 finder job(s); 1 finding(s) unsettled", summary)
        _report, _rejections, complete = self.render([self.confirmed(2, "minor")])
        self.assertIn("- Not reviewed: 0 finder job(s); 0 finding(s) unsettled", complete)
        self.assertEqual([line.split(":")[0] for line in summary], [line.split(":")[0] for line in complete])

    def test_an_incomplete_review_without_a_critical_or_major_finding_names_no_merge_verdict(self):
        cases = {"jobs and a finding": ([self.logic_finding(1), self.confirmed(2, "minor")], self.NOT_REVIEWED,
                                        f"2 finder job(s) not reviewed, 1 finding(s) unsettled; {self.FIND_RUN}; {self.VERIFY_RUN}"),
                 "jobs alone": ([], self.NOT_REVIEWED, f"2 finder job(s) not reviewed, 0 finding(s) unsettled; {self.FIND_RUN}"),
                 "a finding alone": ([self.logic_finding(1), self.confirmed(2, "suggestion")], (),
                                     f"0 finder job(s) not reviewed, 1 finding(s) unsettled; {self.VERIFY_RUN}")}
        for name, (findings, not_reviewed, note) in cases.items():
            with self.subTest(name):
                self.assertEqual(self.recommendation_of(findings, not_reviewed), [f"- Recommendation: **No merge verdict** — review incomplete: {note}"])

    def test_an_incomplete_review_keeps_the_verdict_of_a_critical_or_major_finding_beside_the_note(self):
        for severity, verdict in (("critical", "Block"), ("major", "Fix before merge")):
            with self.subTest(severity):
                recommended = self.recommendation_of([self.logic_finding(1), self.confirmed(2, severity)])
                self.assertEqual(recommended, [f"- Recommendation: **{verdict}** — 1 {severity} finding(s); review incomplete: 0 finder job(s) not reviewed, 1 finding(s) unsettled; {self.VERIFY_RUN}"])

    def test_a_complete_review_names_its_merge_verdict_alone(self):
        for findings, verdict in (([self.confirmed(2, "minor")], "**Merge with fixes** — 1 minor finding(s)"),
                                  ([self.confirmed(2, "suggestion")], "**Merge** — no critical, major or minor finding"),
                                  ([], "**Merge** — no critical, major or minor finding")):
            with self.subTest(verdict=verdict, findings=len(findings)):
                self.assertEqual(self.recommendation_of(findings), [f"- Recommendation: {verdict}"])

    def test_main_reads_the_find_gaps_from_the_findings_file_and_stops_when_it_is_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = {name: os.path.join(tmp, f"{name}.json") for name in ("verdicts", "findings", "plan")}
            contents = {"verdicts": {"findings": []}, "plan": self.PLAN,
                        "findings": {"findings": [], "not_run": self.NOT_REVIEWED + [{"stage": "verify", "label": "verify:X.1", "id": "X.1"}]}}
            for name, content in contents.items():
                with open(paths[name], "w", encoding="utf-8") as handle:
                    json.dump(content, handle)
            out = os.path.join(tmp, "review.md")
            argv = ["--verdicts", paths["verdicts"], "--findings", paths["findings"], "--plan", paths["plan"], "--out", out]
            with contextlib.redirect_stdout(io.StringIO()):
                rr.main(argv)
            with open(out, encoding="utf-8") as handle:
                report = handle.read()
            self.assertIn("- Not reviewed: 2 finder job(s); 0 finding(s) unsettled", report)
            os.remove(paths["findings"])
            with self.assertRaises(SystemExit) as stopped:
                rr.main(argv)
            self.assertIn("render-reports: --findings", str(stopped.exception.code))


def plan_with_hunks():
    """A plan whose inventory holds app.py with two hunks of added lines, a skipped file of each kind
    and one job the cap dropped."""
    hunks = [{"start": 10, "lines": [{"no": 10, "text": "def save(row):"}, {"no": 11, "text": "    store.write(row)"}]},
             {"start": 40, "lines": [{"no": 40, "text": "    store.write(row)"}, {"no": 41, "text": "    store.flush()"}]}]
    skipped = [{"path": "craft/plan.json", "reason": "review output"}, {"path": ".claude/software-craft/config.md", "reason": "review config"},
               {"path": "gen/api_pb2.py", "reason": "generated"}, {"path": "logo.png", "reason": "binary"},
               {"path": "gen/models_pb2.py", "reason": "generated"}]
    return {"cards": [], "inventory": {"files": [{"path": "app.py", "language": "python", "hunks": hunks}], "skipped": skipped},
            "dropped_jobs": [{"id": "CODE-01:all", "rule_id": "CODE-01", "severity": "suggestion", "added_lines": 2, "group": "craft-cards"}]}


def confirmed(ordinal, severity, code="store.write(row)", fix="store.write_once(row)"):
    return {"rule_id": "LOGIC", "id": f"LOGIC.{ordinal}", "severity": severity, "file": "app.py", "symbol": "save",
            "code": code, "problem": "the row is written twice", "fix": fix, "rationale": "r",
            "verdict": {"verdict": "confirmed", "final_severity": severity}}


class LocationAndCode(unittest.TestCase):
    """A finding's location carries the line of its code, and a minor finding's code keeps its lines."""

    def test_the_location_names_the_added_line_that_holds_the_code(self):
        plan = plan_with_hunks()
        self.assertEqual(rr.head_line(plan, "app.py", "store.write(row)"), 11)
        self.assertEqual(rr.head_line(plan, "app.py", "store.write(row)\nstore.flush()"), 40)
        self.assertIsNone(rr.head_line(plan, "app.py", "store.delete(row)"))
        self.assertIsNone(rr.head_line(plan, "other.py", "store.write(row)"))

    def test_a_full_finding_and_a_table_row_read_path_colon_line(self):
        report, _rejections, _summary = rr.render([confirmed(1, "major"), confirmed(2, "minor", code="store.flush()")],
                                                  plan_with_hunks(), rr.ReportText("T", ""))
        self.assertIn("- Location: `app.py:11` · `save`", report)
        self.assertIn("| LOGIC.2 | Minor | `LOGIC` | `app.py:41` · `save` | the row is written twice |", report)

    def test_code_no_added_line_holds_keeps_the_path_alone(self):
        report, _rejections, _summary = rr.render([confirmed(1, "major", code="store.delete(row)")], plan_with_hunks(), rr.ReportText("T", ""))
        self.assertIn("- Location: `app.py` · `save`", report)

    def test_a_minor_finding_prints_its_code_and_fix_as_fenced_blocks_below_the_table(self):
        fix = "with store.batch():\n    store.write_once(row)"
        report, _rejections, _summary = rr.render([confirmed(2, "minor", fix=fix)], plan_with_hunks(), rr.ReportText("T", ""))
        section = report[report.index("## Minor & Suggestions"):]
        self.assertIn("| # | Severity | Rule | Location | Finding |\n", section)
        block = section[section.index("### LOGIC.2"):]
        self.assertIn("- Suggested fix:\n  ```python\n  with store.batch():\n      store.write_once(row)\n  ```", block)
        self.assertIn("- Code:\n  ```python\n  store.write(row)\n  ```", block)


class SearchedAndClean(unittest.TestCase):
    """What the review did not search, and the jobs that ran clean."""

    def test_the_summary_counts_the_skipped_files_by_reason_and_the_dropped_jobs(self):
        _report, rejections, summary = rr.render([], plan_with_hunks(), rr.ReportText("T", ""))
        self.assertIn("- Not searched: 3 file(s) skipped (1 binary, 2 generated); 1 finder job(s) dropped by the job cap", summary)
        listed = rejections[rejections.index("## Not Searched"):]
        self.assertIn("- `gen/api_pb2.py` — skipped: generated", listed)
        self.assertIn("- `CODE-01:all` — dropped by the job cap (suggestion, 2 lines)", listed)
        self.assertNotIn("craft/plan.json", listed)
        self.assertNotIn("config.md", listed)

    def test_the_summary_holds_its_lines_in_their_fixed_order(self):
        report, _rejections, summary = rr.render([], {"cards": []}, rr.ReportText("T", ""))
        labels = [line.split(":", 1)[0] for line in summary[1:]]
        self.assertEqual(labels, ["- Reviewed", "- Passes", "- Not searched", "- Findings", "- Verification",
                                  "- Not reviewed", "- Recommendation"])
        self.assertNotIn("## What was built", report)
        self.assertNotIn("## What was implemented", report)

    def test_a_plan_with_nothing_left_out_prints_the_line_at_zero(self):
        _report, rejections, summary = rr.render([], {"cards": []}, rr.ReportText("T", ""))
        self.assertIn("- Not searched: 0 file(s) skipped; 0 finder job(s) dropped by the job cap", summary)
        self.assertNotIn("## Not Searched", rejections)

    def test_main_lists_the_jobs_with_an_empty_findings_array_as_ran_clean(self):
        raw = [{"source": "LOGIC", "label": "logic:app", "findings": []},
               {"source": "LOGIC", "label": "logic:lib", "findings": [confirmed(1, "minor")]},
               {"source": "LOGIC", "label": "logic:cli", "findings": None, "not_run": {"stage": "find", "label": "logic:cli"}}]
        with tempfile.TemporaryDirectory() as tmp:
            paths = {name: os.path.join(tmp, f"{name}.json") for name in ("verdicts", "findings", "plan")}
            contents = {"verdicts": {"findings": []}, "plan": {"cards": []}, "findings": {"findings": [], "not_run": [], "raw": raw}}
            for name, content in contents.items():
                with open(paths[name], "w", encoding="utf-8") as handle:
                    json.dump(content, handle)
            out = os.path.join(tmp, "review.md")
            with contextlib.redirect_stdout(io.StringIO()):
                rr.main(["--verdicts", paths["verdicts"], "--findings", paths["findings"], "--plan", paths["plan"], "--out", out])
            with open(os.path.join(tmp, "review-rejections.md"), encoding="utf-8") as handle:
                rejections = handle.read()
        self.assertIn("- Finder jobs that ran clean: 1", rejections)
        clean = rejections[rejections.index("## Ran Clean"):]
        self.assertIn("- `logic:app` — `LOGIC` · logic and correctness pass", clean)
        self.assertNotIn("logic:lib", clean)
        self.assertNotIn("logic:cli", clean)


class Emphasis(unittest.TestCase):
    def test_bold_marks_the_recommendation_verdict_alone(self):
        findings = [confirmed(1, "major"), confirmed(2, "minor"),
                    {**confirmed(3, "major"), "verdict": {"verdict": "rejected", "evidence": "e", "final_severity": "major", "note": ""}}]
        report, rejections, _summary = rr.render(findings, plan_with_hunks(), rr.ReportText("T", ""))
        self.assertEqual([line for line in report.split("\n") if "**" in line], ["- Recommendation: **Fix before merge** — 1 major finding(s)"])
        self.assertNotIn("**", rejections)


if __name__ == "__main__":
    unittest.main()
