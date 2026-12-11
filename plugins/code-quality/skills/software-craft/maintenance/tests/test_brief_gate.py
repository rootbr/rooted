#!/usr/bin/env python3
"""Unit tests for brief-gate.py: a brief in the shape SKILL.md §Phase 3 states passes; each
shape defect — a section missing, repeated, out of order, empty or outside the six (`## Stack`
among them), a solution without a `path:Symbol` anchor, a missing `### Decisions`, a decision in
neither the taken nor the operator-owned form or short of a field of its form, a taken decision
that lists options, a missing, repeated, misplaced or malformed `Cards:` line, a step without its
kind or its file, an `irreversible:` marker before the kind and file or without what it makes
irreversible, a failure path over several lines, a test entry without a location, without
`guards:`, `catches:` or `size:`, or with a size other than `small` or `larger` with its reason, a
task without a write-zone path — is reported on one line; the data flow of a solution with three
components or more — its absence, its place, an edge line, its two closing lines, a component in
no edge, a node the prose does not name, a cycle no decision names; the word count; the plain and
JSON outputs — the operator-owned decisions, the irreversible steps and the word count among them —
and the exit statuses, through the script as a subprocess.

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
GATE = os.path.join(SCRIPTS, "brief-gate.py")
sys.path.insert(0, SCRIPTS)
spec = importlib.util.spec_from_file_location("brief_gate", GATE)
bg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bg)

BRIEF = """# Design brief

## Task
Add a token-bucket rate limiter to the public API. Write zone: `src/api/limits.py`, `tests/test_limits.py`.

## Design
- `src/api/limits.py:TokenBucket` — holds the tokens of one client and refills them by the clock it is given; hides the refill arithmetic.
  Operations: `try_acquire(n: int) -> bool`, n >= 1; `tokens_at(now: float) -> float`.
- Data flow: the middleware calls `try_acquire` once per request.
- Invariant: the token count never exceeds the capacity.

### Decisions
1. Where the clock comes from — chosen: the constructor takes a `clock` callable; because: the tests of `tests/test_orders.py` inject time the same way and run with no sleep.

Cards: API-01, TST-14

## Failure paths
- `n < 1` raises `ValueError` naming n.
- A clock that goes backwards keeps the last reading and refills nothing.

## Tests
- `tests/test_limits.py::test_refill_after_interval` — guards: a bucket emptied at t refills at t + interval; catches: a refill that waits a second interval; size: small.
- `tests/test_limits.py::test_rejects_zero` — guards: `n < 1` raises `ValueError`; catches: the bound `n >= 1` shifted to `n >= 0`; size: small.

## Steps
1. implement — `src/api/limits.py`: the `TokenBucket` type with `try_acquire` and `tokens_at`.
2. handle-errors — `src/api/limits.py`: the two failure paths.
3. test — `tests/test_limits.py`: the two behaviours above.

## Out of scope
none
"""


def section(title):
    """The text of one `##` section of BRIEF, heading included."""
    start = BRIEF.index("## " + title)
    end = BRIEF.find("\n## ", start + 1)
    return BRIEF[start:] if end == -1 else BRIEF[start:end + 1]


def replaced(title, body):
    return BRIEF.replace(section(title), "## %s\n%s\n\n" % (title, body))


def messages(text):
    return [message for _, message in bg.defects(text)]


class Shape(unittest.TestCase):
    def test_a_brief_in_the_contract_shape_has_no_defect(self):
        self.assertEqual(bg.defects(BRIEF), [])

    def test_a_missing_section_is_named(self):
        text = BRIEF.replace(section("Tests"), "")
        self.assertIn("section `## Tests` is missing", messages(text))

    def test_a_section_outside_the_six_is_named(self):
        text = BRIEF + "\n## Notes\nsome\n"
        self.assertIn("section `## Notes` is not a section of the brief", messages(text))

    def test_a_stack_section_is_not_a_section_of_the_brief(self):
        text = BRIEF.replace("## Design", "## Stack\n- pytest from `pyproject.toml`.\n\n## Design")
        self.assertEqual(messages(text), ["section `## Stack` is not a section of the brief"])

    def test_sections_out_of_order_are_reported(self):
        text = BRIEF.replace(section("Steps"), "").replace("## Tests", section("Steps") + "## Tests")
        self.assertTrue(any(m.startswith("sections are out of order") for m in messages(text)), messages(text))

    def test_a_repeated_section_is_counted(self):
        text = BRIEF + "\n" + section("Tests")
        self.assertIn("section `## Tests` appears 2 times", messages(text))

    def test_an_empty_section_is_reported_and_none_is_accepted(self):
        self.assertIn("the section is empty; an empty one says none", messages(replaced("Failure paths", "")))
        self.assertEqual(messages(replaced("Failure paths", "none")), [])

    def test_a_fenced_heading_is_not_a_section(self):
        text = replaced("Out of scope", "```\n## Not a section\n```\nthe metrics export.")
        self.assertEqual(messages(text), [])


class Sections(unittest.TestCase):
    def test_a_task_without_a_write_zone_path_is_reported(self):
        self.assertIn("no write-zone path is named", messages(replaced("Task", "Add a limiter.")))

    def test_a_design_without_an_anchor_is_reported(self):
        text = replaced("Design", "A bucket type.\n\n### Decisions\nnone\n\nCards: none")
        self.assertIn("no module or type is anchored by `path:Symbol`", messages(text))

    def test_a_design_without_decisions_is_reported(self):
        text = replaced("Design", SOLE + "\nCards: none")
        self.assertEqual(messages(text), ["`### Decisions` is missing"])

    def test_decisions_may_say_none(self):
        self.assertEqual(messages(decided("none")), [])

    def test_decisions_that_are_not_items_are_reported(self):
        self.assertEqual(messages(decided("the clock is injected")), ["`### Decisions` holds text that is not a list item"])

    def test_a_subsection_after_decisions_is_reported(self):
        text = replaced("Design", SOLE + "\n### Decisions\nnone\n\n### Flow\nmore\n\nCards: none")
        self.assertIn("`### Flow` sits after `### Decisions`", messages(text))

    def test_a_failure_path_over_several_lines_is_reported(self):
        text = replaced("Failure paths", "- `n < 1` raises `ValueError`\n  naming n.\n- a second path, one line.")
        self.assertEqual(messages(text), ["path 1 spans 2 lines"])

    def test_a_test_entry_without_a_location_is_reported(self):
        text = replaced("Tests", "- a bucket refills — guards: the refill; catches: no refill; size: small.\n"
                                 "- `tests/test_limits.py::test_rejects_zero` — guards: zero raises; catches: zero accepted; size: small.")
        self.assertEqual(messages(text), ["entry 1 names no test location"])


SOLE = "- `src/api/limits.py:TokenBucket` — the bucket.\n"
TAKEN = "1. the clock — chosen: an injected `clock` callable; because: the tests inject time and run with no sleep."
OWNED = ("1. where the buckets live — operator decides; options: in process → lost on restart; "
         "Redis → survives restarts and adds a service to run; recommended: in process")


def decided(decisions, cards="Cards: none"):
    """BRIEF with a one-component solution, these `### Decisions` and this closing `Cards:` line."""
    return replaced("Design", "%s\n### Decisions\n%s\n\n%s" % (SOLE, decisions, cards))


class Decisions(unittest.TestCase):
    def test_a_taken_decision_passes(self):
        self.assertEqual(messages(decided(TAKEN)), [])

    def test_an_operator_owned_decision_passes(self):
        self.assertEqual(messages(decided(OWNED)), [])

    def test_an_ascii_arrow_names_a_consequence(self):
        self.assertEqual(messages(decided(OWNED.replace("→", "->"))), [])

    def test_a_taken_decision_without_its_reason_is_reported(self):
        self.assertEqual(messages(decided(TAKEN.split("; because:")[0] + ".")), ["decision 1 lacks because:"])

    def test_a_reason_without_the_field_is_missing(self):
        self.assertEqual(messages(decided(TAKEN.replace("; because:", ", because"))), ["decision 1 lacks because:"])

    def test_a_taken_decision_that_lists_options_is_reported(self):
        for offered in ("; alternative: reading the system clock", "; options: a → b; c → d"):
            with self.subTest(offered=offered):
                self.assertEqual(messages(decided(TAKEN.rstrip(".") + offered)),
                                 ["decision 1 is taken and lists options; options belong to a decision the operator owns"])

    def test_an_operator_owned_decision_without_a_recommendation_is_reported(self):
        self.assertEqual(messages(decided(OWNED.split("; recommended:")[0])), ["decision 1 lacks recommended:"])

    def test_an_operator_owned_decision_without_options_is_reported(self):
        text = decided("1. where the buckets live — operator decides; recommended: in process")
        self.assertEqual(messages(text), ["decision 1 lacks options:"])

    def test_an_operator_owned_decision_with_one_option_is_reported(self):
        text = decided("1. where the buckets live — operator decides; options: in process → lost on restart; recommended: in process")
        self.assertEqual(messages(text), ["decision 1 lists one option; an operator-owned decision lists two or more"])

    def test_an_option_without_its_consequence_is_reported(self):
        text = decided(OWNED.replace("Redis → survives restarts and adds a service to run", "Redis"))
        self.assertEqual(messages(text), ["decision 1 option 2 names no consequence after `→`"])

    def test_an_entry_in_neither_form_is_reported(self):
        self.assertEqual(messages(decided("1. the store — in memory.")),
                         ["decision 1 is neither taken (`chosen:`, `because:`) nor operator-owned "
                          "(`operator decides`, `options:`, `recommended:`)"])

    def test_an_entry_in_both_forms_is_reported(self):
        text = decided(OWNED.replace("operator decides", "operator decides; chosen: in process"))
        self.assertEqual(messages(text), ["decision 1 is both chosen and left to the operator"])

    def test_an_entry_that_names_no_decision_is_reported(self):
        self.assertEqual(messages(decided("1. chosen: an injected clock; because: the tests inject time.")),
                         ["decision 1 names no decision before `chosen:`"])

    def test_each_entry_is_numbered_in_its_report(self):
        text = decided(TAKEN + "\n2. the store — chosen: in memory.")
        self.assertEqual(messages(text), ["decision 2 lacks because:"])


class CardsLine(unittest.TestCase):
    def test_ids_or_none_pass(self):
        for cards in ("Cards: none", "Cards: API-01, TST-14", "Cards: `API-01`, `TST-14`."):
            with self.subTest(cards=cards):
                self.assertEqual(messages(decided(TAKEN, cards)), [])

    def test_a_missing_cards_line_is_reported(self):
        self.assertEqual(messages(decided(TAKEN, "")), ["the `Cards:` line is missing"])

    def test_a_cards_line_that_does_not_close_the_section_is_reported(self):
        text = replaced("Design", "%s\nCards: none\n\n### Decisions\n%s" % (SOLE, TAKEN))
        self.assertEqual(messages(text), ["the `Cards:` line does not close the section"])

    def test_a_repeated_cards_line_is_counted(self):
        self.assertEqual(messages(decided(TAKEN, "Cards: API-01\nCards: none")), ["the `Cards:` line appears 2 times"])

    def test_a_name_that_is_not_a_card_id_is_reported(self):
        self.assertEqual(messages(decided(TAKEN, "Cards: API-01, the naming card")),
                         ["the `Cards:` line names `the naming card`, which is not a card id"])

    def test_an_empty_cards_line_is_reported(self):
        self.assertEqual(messages(decided(TAKEN, "Cards:")), ["the `Cards:` line names no card id and does not say none"])


TEST_ENTRY = "- `tests/test_limits.py::test_rejects_zero` — guards: `n < 1` raises; catches: the bound shifted to 0; size: small."


class TestEntries(unittest.TestCase):
    def test_an_entry_with_its_three_fields_passes(self):
        self.assertEqual(messages(replaced("Tests", TEST_ENTRY)), [])

    def test_an_entry_whose_fields_run_over_several_lines_passes(self):
        entry = TEST_ENTRY.replace("; catches:", ";\n  catches:").replace("; size:", ";\n  size:")
        self.assertEqual(messages(replaced("Tests", entry)), [])

    def test_an_entry_without_guards_is_reported(self):
        entry = TEST_ENTRY.replace("guards: `n < 1` raises; ", "")
        self.assertEqual(messages(replaced("Tests", entry)), ["entry 1 lacks guards:"])

    def test_an_entry_without_catches_is_reported(self):
        entry = TEST_ENTRY.replace("catches: the bound shifted to 0; ", "")
        self.assertEqual(messages(replaced("Tests", entry)), ["entry 1 lacks catches:"])

    def test_an_entry_without_size_is_reported(self):
        entry = TEST_ENTRY.replace("; size: small.", ".")
        self.assertEqual(messages(replaced("Tests", entry)), ["entry 1 lacks size:"])

    def test_a_field_without_a_value_is_missing(self):
        entry = TEST_ENTRY.replace("size: small.", "size:")
        self.assertEqual(messages(replaced("Tests", entry)), ["entry 1 lacks size:"])

    def test_an_entry_without_any_field_names_all_three(self):
        entry = "- `tests/test_limits.py::test_rejects_zero` — rejects zero."
        self.assertEqual(messages(replaced("Tests", entry)), ["entry 1 lacks guards: and catches: and size:"])

    def test_a_size_other_than_small_or_larger_is_reported(self):
        entry = TEST_ENTRY.replace("size: small.", "size: medium.")
        self.assertEqual(messages(replaced("Tests", entry)),
                         ["entry 1 has size `medium`; the size is `small`, or `larger` followed by its reason"])

    def test_larger_without_a_reason_is_reported(self):
        entry = TEST_ENTRY.replace("size: small.", "size: larger.")
        self.assertEqual(messages(replaced("Tests", entry)),
                         ["entry 1 is `larger` without the reason no small test can observe its fault"])

    def test_larger_with_its_reason_passes(self):
        entry = TEST_ENTRY.replace("size: small.", "size: larger — the fault lives in the socket timeout of the real server.")
        self.assertEqual(messages(replaced("Tests", entry)), [])

    def test_a_size_in_backticks_passes(self):
        for size in ("size: `small`.", "size: `larger` — the fault lives in the socket timeout of the real server."):
            with self.subTest(size=size):
                entry = TEST_ENTRY.replace("size: small.", size)
                self.assertEqual(messages(replaced("Tests", entry)), [])

    def test_larger_in_backticks_without_a_reason_is_reported(self):
        entry = TEST_ENTRY.replace("size: small.", "size: `larger`.")
        self.assertEqual(messages(replaced("Tests", entry)),
                         ["entry 1 is `larger` without the reason no small test can observe its fault"])

    def test_a_step_without_a_kind_or_a_file_is_reported(self):
        text = replaced("Steps", "1. write the bucket in `src/api/limits.py`.\n2. test — the behaviours.")
        self.assertEqual(messages(text), ["step 1 names no kind (implement, handle-errors, test, refactor, document)",
                                          "step 2 names no file"])

    def test_a_step_may_run_over_several_lines(self):
        text = replaced("Steps", "1. implement —\n   `src/api/limits.py`: the type.")
        self.assertEqual(messages(text), [])

    def test_steps_that_are_bullets_are_reported(self):
        text = replaced("Steps", "- implement — `src/api/limits.py`: the type.")
        self.assertEqual(messages(text), ["the steps are not numbered items"])

    def test_an_empty_steps_section_is_reported(self):
        self.assertEqual(messages(replaced("Steps", "none")), ["no step is listed"])

    def test_the_kind_is_a_whole_word(self):
        text = replaced("Steps", "1. the tests of `tests/test_limits.py`.")
        self.assertEqual(messages(text), ["step 1 names no kind (implement, handle-errors, test, refactor, document)"])

    def test_an_irreversible_step_with_its_marker_after_kind_and_file_passes(self):
        self.assertEqual(messages(replaced("Steps", IRREVERSIBLE_STEP)), [])

    def test_an_irreversible_marker_before_the_kind_and_file_is_reported(self):
        text = replaced("Steps", "1. irreversible: deletes the rows of `legacy_orders` — implement `db/migrations/0042_drop.sql`.")
        self.assertEqual(messages(text), ["step 1 carries `irreversible:` before its kind and file"])

    def test_an_irreversible_marker_without_what_is_reported(self):
        text = replaced("Steps", "1. implement — `db/migrations/0042_drop.sql`: drop the legacy table; irreversible:")
        self.assertEqual(messages(text), ["step 1 carries `irreversible:` without what it makes irreversible"])


IRREVERSIBLE_STEP = ("1. implement — `db/migrations/0042_drop.sql`: drop the legacy table; "
                     "irreversible: deletes the rows of `legacy_orders`.")


class Words(unittest.TestCase):
    def test_a_word_holds_a_letter_or_a_digit(self):
        self.assertEqual(bg.words("## Task\nAdd a limiter — `src/a.py`, 2 → 3.\n"), 7)


FLOW = """### Data flow
```
src/api/middleware.py:RateLimit --> src/api/limits.py:TokenBucket : one acquire per request
src/api/limits.py:TokenBucket --> src/api/clock.py:Clock : a reading per refill
```
Drawn from: `src/api/middleware.py`, `src/api/limits.py`
Leaves out: none

"""
SOLUTION = """- `src/api/middleware.py:RateLimit` — asks the bucket once per request.
- `src/api/limits.py:TokenBucket` — holds the tokens of one client; operations: `try_acquire(n: int) -> bool`.
- `src/api/clock.py:Clock` — a monotonic reading the bucket is given.
"""


def design(flow=FLOW, solution=SOLUTION, decisions="none"):
    return replaced("Design", "%s%s\n### Decisions\n%s\n\nCards: none" % (flow, solution, decisions))


class DataFlow(unittest.TestCase):
    def test_three_components_with_their_flow_pass(self):
        self.assertEqual(messages(design()), [])

    def test_three_components_without_a_flow_are_reported(self):
        self.assertEqual(messages(design(flow="")), ["the solution names 3 components and `### Data flow` is missing"])

    def test_an_operation_of_a_component_is_not_a_component_of_its_own(self):
        solution = SOLUTION.replace("- `src/api/clock.py:Clock` — a monotonic reading the bucket is given.\n",
                                    "- `src/api/limits.py:TokenBucket#refill` — adds the tokens due.\n")
        self.assertEqual(messages(design(flow="", solution=solution)), [])

    def test_the_flow_opens_the_section(self):
        self.assertIn("`### Data flow` does not open the section", messages(design(flow="Intro.\n\n" + FLOW)))

    def test_a_line_that_is_not_an_edge_is_reported(self):
        flow = FLOW.replace("src/api/limits.py:TokenBucket --> src/api/clock.py:Clock : a reading per refill",
                            "TokenBucket -> Clock")
        self.assertIn("data flow line 2 is not `<path:Symbol> --> <path:Symbol> : <what flows>`", messages(design(flow=flow)))

    def test_the_drawn_from_and_leaves_out_lines_are_required(self):
        flow = FLOW.replace("Drawn from: `src/api/middleware.py`, `src/api/limits.py`\n", "").replace("Leaves out: none\n", "")
        self.assertEqual(messages(design(flow=flow)), ["the data flow lacks its `Drawn from:` line", "the data flow lacks its `Leaves out:` line"])

    def test_a_component_in_no_edge_is_reported_unless_left_out_by_name(self):
        solution = SOLUTION + "- `src/api/errors.py:RateLimited` — raised when the bucket is empty.\n"
        self.assertEqual(messages(design(solution=solution)),
                         ["component `src/api/errors.py:RateLimited` stands in no edge and `Leaves out:` does not name it"])
        flow = FLOW.replace("Leaves out: none", "Leaves out: `src/api/errors.py:RateLimited`, raised and not passed on")
        self.assertEqual(messages(design(flow=flow, solution=solution)), [])

    def test_a_node_the_prose_does_not_name_is_reported(self):
        solution = SOLUTION.replace("- `src/api/clock.py:Clock` — a monotonic reading the bucket is given.\n", "")
        self.assertEqual(messages(design(solution=solution)), ["node `src/api/clock.py:Clock` is not named in the prose of the section"])

    def test_a_cycle_no_decision_names_is_reported(self):
        flow = FLOW.replace("```\nDrawn", "src/api/clock.py:Clock --> src/api/middleware.py:RateLimit : a tick\n```\nDrawn")
        self.assertEqual(messages(design(flow=flow)),
                         ["the data flow has a cycle through `src/api/clock.py:Clock`, `src/api/limits.py:TokenBucket`, "
                          "`src/api/middleware.py:RateLimit` that no decision names"])
        decision = ("1. the tick — chosen: `src/api/clock.py:Clock` ticks `src/api/middleware.py:RateLimit`, which asks "
                    "`src/api/limits.py:TokenBucket`; because: the bucket refills on a tick.")
        self.assertEqual(messages(design(flow=flow, decisions=decision)), [])


class Script(unittest.TestCase):
    def run_gate(self, text, *flags):
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "design.md")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return subprocess.run([sys.executable, GATE, path, *flags], capture_output=True, text=True), path

    def test_a_passing_brief_exits_zero_and_prints_its_word_count(self):
        result, _ = self.run_gate(BRIEF)
        self.assertEqual((result.returncode, result.stdout), (0, "words: %d\n" % bg.words(BRIEF)))

    def test_a_failing_brief_exits_one_with_one_line_per_defect_then_its_word_count(self):
        text = replaced("Steps", "none")
        result, path = self.run_gate(text)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "%s: Steps: no step is listed\nwords: %d\n" % (path, bg.words(text)))

    def test_json_output_carries_the_defects_and_the_word_count(self):
        text = replaced("Steps", "none")
        result, path = self.run_gate(text, "--json")
        self.assertEqual(json.loads(result.stdout),
                         {"path": path, "defects": [{"section": "Steps", "message": "no step is listed"}],
                          "operator_decisions": [], "irreversible_steps": [], "words": bg.words(text)})

    def test_json_output_lists_the_operator_decisions_and_the_irreversible_steps(self):
        text = decided(TAKEN + "\n2." + OWNED[2:]).replace(section("Steps"), "## Steps\n%s\n\n" % IRREVERSIBLE_STEP)
        result, _ = self.run_gate(text, "--json")
        record = json.loads(result.stdout)
        self.assertEqual((result.returncode, record["defects"]), (0, []))
        self.assertEqual(record["operator_decisions"], [OWNED[3:]])
        self.assertEqual(record["irreversible_steps"], [IRREVERSIBLE_STEP[3:]])

    def test_a_missing_file_exits_two(self):
        result = subprocess.run([sys.executable, GATE, "/nonexistent/design.md"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("cannot read", result.stderr)


if __name__ == "__main__":
    unittest.main()
