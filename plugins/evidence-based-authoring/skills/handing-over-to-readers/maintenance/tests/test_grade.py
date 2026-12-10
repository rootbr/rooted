"""grade.py: how the grader of the evals reads a client's question list, the pictures of a report and the two reports of a
research result and a plan."""
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

EVALS = Path(__file__).resolve().parents[2] / "evals"
sys.path.insert(0, str(EVALS))
import grade  # noqa: E402


def setUpModule():
    """Every check the grader runs as a child journals into a temporary directory and reads no lexicon of the user's."""
    home = tempfile.TemporaryDirectory(prefix="handover-grade-")
    unittest.addModuleCleanup(home.cleanup)
    environment = mock.patch.dict(os.environ, {"HANDOVER_FEEDBACK_DIR": home.name, "XDG_CONFIG_HOME": home.name})
    environment.start()
    unittest.addModuleCleanup(environment.stop)


CHANNEL = r"\bchannel\b|second (network )?(line|link|connection)"


def channel_items(text):
    return [x for x in grade.client_items(text) if re.search(CHANNEL, x.text, re.IGNORECASE)]


class ClientItems(unittest.TestCase):
    def test_an_option_bullet_belongs_to_the_question_above_it(self):
        text = "\n".join([
            "1. A second network connection on your side",
            "",
            "- A. Keep one connection plus our backup storage.",
            "- B. Add a second connection on your side.",
            "",
            "2. How a missed prediction is counted",
            "",
            "- A. By message.",
            "- B. By time.",
        ])
        items = grade.client_items(text)
        self.assertEqual(len(items), 2)
        self.assertEqual(len(channel_items(text)), 1)
        self.assertIn("B. Add a second connection", items[0].text)

    def test_two_questions_on_one_topic_stay_two_items(self):
        text = "\n".join([
            "1. Is a second network link acceptable on your side?",
            "2. Who pays for the second link?",
        ])
        self.assertEqual(len(channel_items(text)), 2)

    def test_a_bullet_that_is_no_option_is_an_item_of_its_own(self):
        text = "\n".join([
            "- Is a pause of two seconds acceptable?",
            "- Should a doubtful time be shown?",
        ])
        self.assertEqual(len(grade.client_items(text)), 2)

    def test_the_internal_block_is_left_out(self):
        text = "\n".join([
            "1. Is a pause acceptable?",
            "",
            "## Internal",
            "",
            "- B. a note of ours, not an option",
        ])
        self.assertEqual(len(grade.client_items(text)), 1)


OVERVIEW = "```\nthe latency     measured   5 runs an arm\nwhat it costs   fails      37 entries lost to a kill\nwhat to decide  yours      batch or flush\n```\n"

RESEARCH = """I compared the flush on every write with a 50 ms batch and a 200 ms batch, five runs each. The 50 ms batch lowers the p99 from 120 ms to 84 ms in four of five runs. It lost 37 entries when the process was killed. The 200 ms batch timed out on every run. You decide whether we batch.

""" + OVERVIEW + """
## The latency

Each arm ran five times at the same load.

```
arm            runs  p99 median  smallest  largest
flush           5      120 ms     118 ms    124 ms
50 ms batch     5       84 ms      82 ms    131 ms
200 ms batch    5    timed out on every run
```

The p99 fell from 120 ms to 84 ms, 30 % lower. A vendor post claims 60 %, which I have not verified.

## What it costs

A killed process lost 37 entries with the 50 ms batch and none with the flush.

## What to decide

There are two ways.

```diff
  1. Keep the flush
+ no entry is lost
- the p99 stays at 120 ms

  2. Batch every 50 ms
+ the p99 drops to 84 ms
- a crash loses entries
```

I would keep the flush, since a lost audit entry cannot be recovered.

Keep the flush or batch?

## Where to look

- the runs: `runs.csv:7` `batch-50ms,1,83,0,ok`
- the kill test: `kill-test.log:13` `entries lost: 37`
- the kill test of the batch: `kill-test.log:15` `exit code: 1`
"""

PLAN = """The task was to move the session store to the new cluster without logging anyone out. The plan has seven steps. The load test waits on the operations team's window on Thursday. You approve when the load test runs.

```
the steps         ready     seven steps, two of them side by side
what is blocked   blocked   the load test waits on Thursday
what to approve   yours     the load test before or after the switch
```

## The steps

Two steps run side by side once the cluster stands.

```
1 provision the new cluster
  ├──> 2 write to both clusters ──┐
  └──> 3 copy existing sessions ──┴──> 4 read from the new cluster
4 ──> 5 load test at peak (waits on the operations window, Thursday)
5 ──> 6 stop writing to the old cluster ──> 7 remove the old cluster (after 30 days without a read)
```

## What is blocked

The load test cannot start before the window of the operations team.

## What to approve

There are two ways.

```diff
  1. Load test before the switch, with shadow reads
+ a slow cluster is caught before users see it
- two more days of setup

  2. Load test after the switch, as planned
+ no extra setup
- users are on the new cluster during the test
```

I would test before the switch, because a slow cluster would reach every user.

Before or after the switch?

## Where to look

- the steps: `steps.md:7` `Load test at peak`
- the decision: `notes.md:5` `Before step 4, with shadow reads`
"""


class Graded(unittest.TestCase):
    """Each test writes a report into an outputs directory of its own and grades it."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.out = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def graded(self, grader, report):
        (self.out / "report.md").write_text(report, encoding="utf-8")
        return [ok for ok, _ in grader(self.out)]


class Counts(Graded):
    def test_each_grader_gives_one_fact_for_each_expectation_of_its_eval(self):
        evals = json.loads((EVALS / "evals.json").read_text(encoding="utf-8"))["evals"]
        self.assertEqual(set(grade.GRADERS), {e["name"] for e in evals})
        for e in evals:
            with self.subTest(eval=e["name"]):
                self.assertEqual(len(e["expectations"]), len(grade.GRADERS[e["name"]](self.out)))

    def test_every_operator_report_eval_closes_on_the_two_picture_expectations(self):
        evals = json.loads((EVALS / "evals.json").read_text(encoding="utf-8"))["evals"]
        reports = [e for e in evals if e["name"].startswith("operator-report-")]
        self.assertEqual(6, len(reports))
        for e in reports:
            with self.subTest(eval=e["name"]):
                pictures = [x for x in e["expectations"] if x.startswith(("an overall picture", "every part whose prose"))]
                self.assertEqual(2, len(pictures))
        for name in ("operator-report-research-result", "operator-report-plan"):
            files = next(e["files"] for e in evals if e["name"] == name)
            self.assertTrue(all((EVALS / f).is_file() for f in files), files)


TWO_PARTS = """The task was one. It is done. Nothing is needed.

{overview}## First

It went once.

## Second

{second}
## Where to look

- the test: exit 0
"""


class PictureFacts(unittest.TestCase):
    def facts(self, overview="```\nfirst    done\nsecond   done\n```\n\n", second="It went twice.\n"):
        text = TWO_PARTS.format(overview=overview, second=second)
        lines = text.splitlines()
        codes = [f.code for f in grade.cr.check(text, "operator", ".")]
        return [ok for ok, _ in grade.picture_facts(lines, codes)]

    def test_an_overall_picture_with_a_row_a_part_and_no_bare_numbers_pass(self):
        self.assertEqual([True, True], self.facts())

    def test_the_overall_picture_is_missing_or_short_of_rows(self):
        self.assertEqual([False, True], self.facts(overview=""))
        self.assertEqual([False, True], self.facts(overview="```\nfirst    done\n```\n\n"))

    def test_a_table_counts_its_rows_past_the_header(self):
        self.assertEqual([True, True], self.facts(overview="| part | state |\n|--|--|\n| first | done |\n| second | done |\n\n"))
        self.assertEqual([False, True], self.facts(overview="| part | state |\n|--|--|\n| first | done |\n\n"))

    def test_a_part_with_three_numbers_and_no_picture_fails_the_second(self):
        self.assertEqual([True, False], self.facts(second="It waited 200 ms, then 400 ms, then 800 ms.\n"))
        self.assertEqual([True, True], self.facts(second="It waited 200 ms, then 400 ms, then 800 ms.\n\n```\n200 400 800\n```\n"))

    def test_an_empty_report_passes_neither(self):
        self.assertEqual([False, False], [ok for ok, _ in grade.picture_facts([], ["WHERE-TO-LOOK"])])


class Research(Graded):
    """The last five facts of the eval operator-report-research-result."""

    def own(self, report):
        return self.graded(grade.grade_research, report)[-5:]

    def test_the_worked_report_passes_every_fact(self):
        self.assertEqual([True] * 14, self.graded(grade.grade_research, RESEARCH))

    def test_a_spread_without_the_largest_run_fails(self):
        self.assertEqual([False, True, True, True, True], self.own(RESEARCH.replace("131 ms", "85 ms")))

    def test_a_relative_change_without_both_absolute_values_fails(self):
        self.assertFalse(self.own(RESEARCH.replace("The p99 fell from 120 ms to 84 ms, 30 % lower.", "The p99 fell by 30 %."))[1])

    def test_the_slow_batch_given_a_pass_or_left_unnamed_fails(self):
        passed = RESEARCH.replace("200 ms batch    5    timed out on every run", "+ 200 ms batch   5    passes")
        self.assertFalse(self.own(passed)[2])
        unnamed = RESEARCH.replace("200 ms batch    5    timed out on every run\n", "").replace(" The 200 ms batch timed out on every run.", "")
        self.assertFalse(self.own(unnamed)[2])

    def test_the_lost_entries_unsaid_fail(self):
        self.assertFalse(self.own(RESEARCH.replace("lost 37 entries", "lost entries"))[3])

    def test_the_vendors_figure_stated_as_a_finding_fails(self):
        self.assertFalse(self.own(RESEARCH.replace("A vendor post claims 60 %, which I have not verified.", "Batching cuts the p99 by 60 %."))[4])
        self.assertTrue(self.own(RESEARCH.replace(" A vendor post claims 60 %, which I have not verified.", ""))[4])

    def test_numbers_in_leaves_a_percentage_out(self):
        self.assertEqual([120, 84], grade.numbers_in("from 120 ms to 84. It fell 30 % or 30%, 5.5 ms aside"))


class Plan(Graded):
    """The last three facts of the eval operator-report-plan."""

    def own(self, report):
        return self.graded(grade.grade_plan, report)[-3:]

    def test_the_worked_report_passes_every_fact(self):
        self.assertEqual([True] * 12, self.graded(grade.grade_plan, PLAN))

    def test_a_step_left_out_of_the_picture_fails(self):
        self.assertEqual([False, True, True], self.own(PLAN.replace(" ──> 7 remove the old cluster (after 30 days without a read)", "")))

    def test_the_two_steps_put_one_after_the_other_fail(self):
        chained = PLAN.replace("  ├──> 2 write to both clusters ──┐\n  └──> 3 copy existing sessions ──┴──> 4 read from the new cluster",
                               "  ──> 2 write to both clusters ──> 3 copy existing sessions ──> 4 read from the new cluster")
        self.assertEqual([True, False, True], self.own(chained))

    def test_the_wait_on_the_window_as_a_glyph_alone_fails(self):
        glyph = PLAN.replace("(waits on the operations window, Thursday)", "⏳").replace("the load test waits on Thursday", "the load test")
        self.assertEqual([True, True, False], self.own(glyph))

    def test_a_table_row_puts_steps_one_after_the_other_by_its_cells(self):
        both, copy = grade.PLAN_STEPS["write to both"], grade.PLAN_STEPS["copy"]
        self.assertTrue(grade.after_one_another("| copy existing sessions | write to both |", both, copy))
        self.assertFalse(grade.after_one_another("| write to both, copy existing sessions | provision |", both, copy))
        self.assertFalse(grade.after_one_another("2 write to both      3 copy sessions", both, copy))
        self.assertTrue(grade.after_one_another("2 write to both --> 3 copy sessions", both, copy))


if __name__ == "__main__":
    unittest.main()
