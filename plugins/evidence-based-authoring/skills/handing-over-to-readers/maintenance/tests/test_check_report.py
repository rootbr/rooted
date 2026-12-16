"""These tests check check_report.py: the story form of the operator profile and the list form of the client profile."""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import check_report as cr  # noqa: E402


def setUpModule():
    """Every run of a script in this module, in process or as a child, journals into a temporary directory, never the user's own."""
    feedback = tempfile.TemporaryDirectory(prefix="handover-feedback-")
    unittest.addModuleCleanup(feedback.cleanup)
    environment = mock.patch.dict(os.environ, {"HANDOVER_FEEDBACK_DIR": feedback.name})
    environment.start()
    unittest.addModuleCleanup(environment.stop)


SOURCE = "package x;\n\nclass Router {\n    boolean retryOnTimeout = false;\n    int limit = 3;\n}\n"

STORY = """The task was to switch retries off after a timeout. That is done: an order now goes out once, and the tests pass. Nothing is needed from you.

## How it works

The router repeated a request after a timeout, so a slow server got it twice. It now sends once.

```
attempt 1   order sent      `Router` waits
attempt 2   no resend       wf_abcdef12 is a label in a picture
```

## Where to look

- the switch: `src/Router.java:4` `retryOnTimeout = false`
- the tests: 3 of 3 passed in 12 s, `./gradlew test` exit 0
"""

GOOD_CLIENT = """# Questions on the arrival feed

1. The feed now runs over one channel, and a channel drop loses data. If you need a second channel, we build it on your side. Do you need a second channel?
2. The time format in your file differs from the tracker's by a time zone. The answer decides where we convert it. In which time zone do you want the time?
"""

FOREIGN_HEADING = "Где смотреть"


def run_script(*args, config_home: Path | None = None):
    """Run the script as a caller does. The default lexicon resolves under config_home, never under the user's own directory."""
    env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HANDOVER_FEEDBACK_DIR": os.environ["HANDOVER_FEEDBACK_DIR"], "XDG_CONFIG_HOME": str(config_home or Path(tempfile.gettempdir()) / "check-report-no-config")}
    return subprocess.run([sys.executable, "-I", str(SCRIPTS / "check_report.py"), *args], capture_output=True, text=True, env=env)


def words(count, end="."):
    """Return a sentence of `count` words."""
    return " ".join(["word"] * count) + end


SENTENCE_MESSAGE = "a sentence of {} words in the story, past 20: one claim per sentence, the way it is said aloud"
PARAGRAPH_MESSAGE = "the paragraph holds {} sentences, more than 6: start a new paragraph where the topic changes"
SEMICOLON_MESSAGE = "the story holds a semicolon: write the clauses that it joins as separate sentences, or write a series of long items as a list"
ABBREVIATION_MESSAGE = '"{}" is an abbreviation: write its words in full, or give every item of the list that it shortens'


class StoryForm(unittest.TestCase):
    """These tests check the story above "Where to look". A case that adds a block puts it on line 7 of STORY, after its
    line 5 and a blank line."""

    PLACE = "It now sends once.\n"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "src").mkdir()
        (self.root / "src" / "Router.java").write_text(SOURCE, encoding="utf-8")
        self.addCleanup(cr.build_patterns)

    def tearDown(self):
        self.tmp.cleanup()

    def codes(self, text, level=None):
        return [f.code for f in cr.check(text, "operator", self.root) if level is None or f.level == level]

    def found(self, text, code):
        return [(f.line, f.message) for f in cr.check(text, "operator", self.root) if f.code == code]

    def with_block(self, block):
        return STORY.replace(self.PLACE, self.PLACE + "\n" + block + "\n")

    def test_good_story_has_no_findings(self):
        self.assertEqual([], self.codes(STORY))

    def test_operator_is_the_default_profile(self):
        self.assertEqual([], [f.code for f in cr.check(STORY, root=self.root)])

    def test_code_in_the_story_is_an_error(self):
        self.assertIn("STORY-CODE", self.codes(STORY.replace("The router repeated", "`Router` repeated"), cr.ERROR))
        self.assertIn("STORY-CODE", self.codes(STORY.replace("It now sends once.", "The build ended with exit code 1."), cr.ERROR))
        self.assertIn("STORY-CODE", self.codes(STORY.replace("## How it works", "## How `Router` works"), cr.ERROR))

    def test_missing_list_is_an_error(self):
        self.assertIn("WHERE-TO-LOOK", self.codes(STORY.split("## Where to look")[0], cr.ERROR))

    def test_list_heading_forms(self):
        for heading in ("Where to look:", "**Where to look**", "### where to look"):
            self.assertNotIn("WHERE-TO-LOOK", self.codes(STORY.replace("## Where to look", heading)))

    def test_anchor_file_line_and_fragment(self):
        self.assertIn("ANCHOR", self.codes(STORY.replace("src/Router.java:4", "src/Gone.java:4"), cr.ERROR))
        self.assertIn("ANCHOR", self.codes(STORY.replace("src/Router.java:4", "src/Router.java:40"), cr.ERROR))
        self.assertIn("ANCHOR-FRAGMENT", self.codes(STORY.replace("`retryOnTimeout = false`", "`retryOnTimeout = true`"), cr.ERROR))
        self.assertIn("ANCHOR-FRAGMENT", self.codes(STORY.replace("src/Router.java:4", "src/Router.java:5"), cr.WARNING))
        self.assertIn("ANCHOR-FRAGMENT", self.codes(STORY.replace(" `retryOnTimeout = false`", ""), cr.WARNING))

    def test_long_list_is_a_warning(self):
        long_list = STORY + "".join(f"- place {n}: exit 0\n" for n in range(4))
        self.assertIn("WHERE-TO-LOOK", self.codes(long_list, cr.WARNING))

    def test_thin_or_missing_opening_is_a_warning(self):
        thin = STORY.replace("That is done: an order now goes out once, and the tests pass. Nothing is needed from you.", "That is done.")
        self.assertIn("OPENING-SHORT", self.codes(thin, cr.WARNING))
        headed = "## Summary\n\n" + STORY
        self.assertIn("OPENING-SHORT", self.codes(headed, cr.WARNING))

    def test_long_story_sentence_is_a_warning(self):
        long_sentence = "The router repeated " + "the same request to the same gateway " * 4 + "and never looked at its kind."
        self.assertIn("STORY-SENTENCE", self.codes(STORY.replace("It now sends once.", long_sentence), cr.WARNING))

    def test_a_heading_carries_no_sentence_warning(self):
        long_heading = STORY.replace("## How it works", "## " + "a heading named at length " * 6)
        self.assertNotIn("STORY-SENTENCE", self.codes(long_heading))

    def test_three_numbers_in_a_story_sentence_is_a_warning(self):
        numbers = STORY.replace("It now sends once.", "It waited 200, 400 and 800 ms.")
        self.assertIn("NUMBERS", self.codes(numbers, cr.WARNING))

    def test_self_report_needs_an_exit_code_under_the_list(self):
        self.assertNotIn("SELF-REPORT", self.codes(STORY))
        no_exit = STORY.replace(", `./gradlew test` exit 0", "")
        self.assertIn("SELF-REPORT", self.codes(no_exit, cr.WARNING))

    def test_identifiers_flagged_but_commit_hash_allowed(self):
        with_agent_id = STORY.replace("It now sends once.", "Agent a9facb10357345e1e returned it.")
        self.assertIn("IDENTIFIER", self.codes(with_agent_id, cr.ERROR))
        with_hash = STORY.replace("It now sends once.", "The approval is bound to commit f8a3c9a.")
        self.assertEqual([], self.codes(with_hash))

    def test_long_prose_is_a_warning(self):
        filler = "This sentence adds ten words that answer no question here. "
        long_report = STORY.replace("It now sends once.", "It now sends once.\n\n" + filler * 30)
        self.assertIn("LENGTH", self.codes(long_report, cr.WARNING))
        self.assertNotIn("LENGTH", self.codes(STORY))

    def test_the_opening_is_the_first_prose_paragraph_past_a_picture(self):
        paragraph = "One. Two. Three."
        fence = "```\na   b\n```"
        cases = {
            "fence, blank, paragraph, heading": (f"{fence}\n\n{paragraph}\n\n## Part\n", 3),
            "table of two rows, paragraph": (f"| a | b |\n| c | d |\n{paragraph}\n", 3),
            "paragraph, fence on the next line": (f"{paragraph}\n{fence}\n", 3),
            "paragraph, blank, fence": (f"{paragraph}\n\n{fence}\n", 3),
            "heading first, then the paragraph": (f"## Part\n\n{paragraph}\n", 0),
            "fence opened and never closed, then text": (f"```\na   b\n\n{paragraph}\n", 0),
            "list item first": (f"- {paragraph}\n", 0),
        }
        for case, (text, count) in cases.items():
            with self.subTest(case=case):
                self.assertEqual(count, cr.opening_sentences(text.splitlines()))

    def test_a_picture_before_the_opening_leaves_it_whole(self):
        overview = "```\nhow it works   done\n```\n\n"
        self.assertNotIn("OPENING-SHORT", self.codes(overview + STORY))

    def test_a_list_item_counts_against_the_sentence_cap(self):
        for marker in ("-", "1."):
            with self.subTest(marker=marker):
                self.assertEqual([(7, SENTENCE_MESSAGE.format(21))], self.found(self.with_block(f"{marker} {words(21)}"), "STORY-SENTENCE"))
                self.assertEqual([], self.found(self.with_block(f"{marker} {words(20)}"), "STORY-SENTENCE"))
        self.assertEqual([], self.found(STORY + f"- {words(30)}\n", "STORY-SENTENCE"))

    def test_a_list_item_continued_on_its_next_lines_counts_whole(self):
        for case, block in {"indented": f"- {words(12, '')}\n  {words(9)}", "lazy": f"- {words(12, '')}\n{words(9)}"}.items():
            with self.subTest(case=case):
                self.assertEqual([(7, SENTENCE_MESSAGE.format(21))], self.found(self.with_block(block), "STORY-SENTENCE"))

    def test_a_sentence_wrapped_across_the_lines_of_a_paragraph_counts_whole_at_its_first_line(self):
        starts_mid_line = self.with_block(f"Short one. {words(10, '')}\n{words(10, '')}\nword end. Next one.")
        self.assertEqual([(7, SENTENCE_MESSAGE.format(22))], self.found(starts_mid_line, "STORY-SENTENCE"))
        starts_on_the_next_line = self.with_block(f"Short one.\n{words(11, '')}\n{words(11)}")
        self.assertEqual([(8, SENTENCE_MESSAGE.format(22))], self.found(starts_on_the_next_line, "STORY-SENTENCE"))
        self.assertEqual([], self.found(self.with_block(f"{words(12, '')}\n\n{words(12)}"), "STORY-SENTENCE"))

    def test_the_lead_in_counts_up_to_its_colon_and_each_item_apart(self):
        wrapped_lead_in = self.with_block(f"{words(12, '')}\n{words(9, ':')}\n- one place\n- another place")
        self.assertEqual([(7, SENTENCE_MESSAGE.format(21))], self.found(wrapped_lead_in, "STORY-SENTENCE"))
        short_parts = self.with_block(f"{words(12, ':')}\n- {words(12)}\n- {words(12)}\n\n{words(12)}")
        self.assertEqual([], self.found(short_parts, "STORY-SENTENCE"))

    def test_a_paragraph_of_more_than_six_sentences_is_a_warning_at_its_first_line(self):
        self.assertEqual([(7, PARAGRAPH_MESSAGE.format(7))], self.found(self.with_block(" ".join([words(3)] * 7)), "PARAGRAPH-LONG"))
        self.assertEqual([(7, PARAGRAPH_MESSAGE.format(7))], self.found(self.with_block("\n".join([words(3)] * 7)), "PARAGRAPH-LONG"))
        self.assertEqual([], self.found(self.with_block(" ".join([words(3)] * 6)), "PARAGRAPH-LONG"))
        self.assertEqual([], self.found(self.with_block("\n".join([words(3)] * 4) + "\n\n" + "\n".join([words(3)] * 3)), "PARAGRAPH-LONG"))
        long_opening = STORY.replace("Nothing is needed from you.", "Nothing is needed from you." + " One more." * 4)
        self.assertEqual([(1, PARAGRAPH_MESSAGE.format(7))], self.found(long_opening, "PARAGRAPH-LONG"))

    def test_a_list_item_is_a_paragraph_and_a_list_is_none(self):
        self.assertEqual([(7, PARAGRAPH_MESSAGE.format(7))], self.found(self.with_block("- " + " ".join([words(3)] * 7)), "PARAGRAPH-LONG"))
        self.assertEqual([], self.found(self.with_block("\n".join(f"- {words(3)}" for _ in range(7))), "PARAGRAPH-LONG"))
        cases = {
            "fence": self.with_block("```\n" + "\n".join([words(3)] * 7) + "\n```"),
            "table": self.with_block("\n".join(f"| {words(3)} |" for _ in range(7))),
            "where to look": STORY + "\n" + " ".join([words(3)] * 7) + "\n",
        }
        for case, text in cases.items():
            with self.subTest(case=case):
                self.assertEqual([], self.found(text, "PARAGRAPH-LONG"))

    def test_a_semicolon_in_the_story_is_a_warning_at_its_line(self):
        self.assertEqual([(5, SEMICOLON_MESSAGE)], self.found(STORY.replace("It now sends once.", "It sends once; the retry is off."), "SEMICOLON"))
        self.assertEqual([(5, SEMICOLON_MESSAGE)], self.found(STORY.replace("It now sends once.", "One; two; three."), "SEMICOLON"))
        self.assertEqual([(7, SEMICOLON_MESSAGE)], self.found(self.with_block("- one order; one reply"), "SEMICOLON"))
        self.assertEqual([(3, SEMICOLON_MESSAGE)], self.found(STORY.replace("## How it works", "## How it works; what it costs"), "SEMICOLON"))
        cases = {
            "code span": STORY.replace("It now sends once.", "It reads `limit = 3;` once."),
            "fence": STORY.replace("attempt 2   no resend", "attempt 2   no resend; done"),
            "table row": self.with_block("| a; b | c |"),
            "character reference": STORY.replace("It now sends once.", "It sends once &amp; stops."),
            "where to look": STORY + "- the switch; the test\n",
            "client profile": GOOD_CLIENT + "3. One; two. Do you need it?\n",
        }
        for case, text in cases.items():
            with self.subTest(case=case):
                profile = "client" if case == "client profile" else "operator"
                self.assertEqual([], [f for f in cr.check(text, profile, self.root) if f.code == "SEMICOLON"])

    def test_an_abbreviation_in_the_story_is_a_warning_naming_it(self):
        for found in ("e.g.", "E.g.", "e. g.", "i.e.", "etc.", "и т. д.", "и т.д.", "т. е.", "т.е.", "т. к.", "т.к."):
            with self.subTest(found=found):
                text = STORY.replace("It now sends once.", f"It now sends one order, {found} the first.")
                self.assertEqual([(5, ABBREVIATION_MESSAGE.format(found))], self.found(text, "LATIN-ABBREV"))
        self.assertEqual([(5, ABBREVIATION_MESSAGE.format("i.e."))], self.found(STORY.replace("It now sends once.", "It sends once, i.e. one order, etc."), "LATIN-ABBREV"))
        self.assertEqual([(7, ABBREVIATION_MESSAGE.format("etc."))], self.found(self.with_block("- orders, replies etc."), "LATIN-ABBREV"))
        cases = {
            "part of a word": STORY.replace("It now sends once.", "It now writes to etcd. The taxi.eu domain stays. Кот. е"),
            "code span": STORY.replace("It now sends once.", "It reads `e.g.` once."),
            "fence": STORY.replace("attempt 2   no resend", "attempt 2   no resend, etc."),
            "table row": self.with_block("| e.g. | i.e. |"),
            "where to look": STORY + "- the switch, e.g. the flag\n",
        }
        for case, text in cases.items():
            with self.subTest(case=case):
                self.assertEqual([], self.found(text, "LATIN-ABBREV"))

    def test_a_lexicon_adds_an_abbreviation(self):
        lexicon = self.root / "lexicon.json"
        lexicon.write_text(json.dumps({"check_report": {"LATIN_ABBREV": [r"z\.\s*B\."]}}), encoding="utf-8")
        text = STORY.replace("It now sends once.", "Es sendet z. B. einmal.")
        self.assertEqual([], self.found(text, "LATIN-ABBREV"))
        cr.apply_lexicon(str(lexicon))
        self.assertEqual([(5, ABBREVIATION_MESSAGE.format("z. B."))], self.found(text, "LATIN-ABBREV"))
        self.assertEqual([(5, ABBREVIATION_MESSAGE.format("e.g."))], self.found(STORY.replace("It now sends once.", "It sends, e.g. once."), "LATIN-ABBREV"))


OVERVIEW_MESSAGE = "2 parts and no overall picture above the first: after the opening paragraph, a table or a fence with one row a part and where it stands (references/explaining.md § The pictures)"
# This STORY has a second part. Its first part heading stands on line 3.
TWO_PARTS = STORY.replace("## Where to look", "## What is left\n\nThe old orders stay as they are.\n\n## Where to look")
OVERVIEW_FENCE = "```\nhow it works   done   an order goes out once\nwhat is left   open   the old orders\n```\n"
OVERVIEW_TABLE = "| part | state |\n|--|--|\n| how it works | done |\n| what is left | open |\n"
OPENING_END = "Nothing is needed from you.\n"
# In this STORY the part shows no picture, as its fence is gone.
NO_FENCE = re.sub(r"```\n.*?```\n\n", "", STORY, flags=re.S)


class Pictures(unittest.TestCase):
    """These tests check OVERVIEW-MISSING and PART-NO-PICTURE: the overall picture of a story of several parts, and a
    picture for a part's numbers."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "src").mkdir()
        (self.root / "src" / "Router.java").write_text(SOURCE, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def findings(self, text, code, profile="operator"):
        return [(f.line, f.level, f.message) for f in cr.check(text, profile, self.root) if f.code == code]

    def test_two_parts_and_no_picture_above_them_is_a_warning_at_the_first_heading(self):
        self.assertEqual([(3, cr.WARNING, OVERVIEW_MESSAGE)], self.findings(TWO_PARTS, "OVERVIEW-MISSING"))

    def test_a_picture_after_or_before_the_opening_clears_it(self):
        cases = {
            "fence after the opening": TWO_PARTS.replace(OPENING_END, OPENING_END + "\n" + OVERVIEW_FENCE),
            "fence before the opening": OVERVIEW_FENCE + "\n" + TWO_PARTS,
            "table after the opening": TWO_PARTS.replace(OPENING_END, OPENING_END + "\n" + OVERVIEW_TABLE),
        }
        for case, text in cases.items():
            with self.subTest(case=case):
                self.assertNotEqual(TWO_PARTS, text)
                self.assertEqual([], self.findings(text, "OVERVIEW-MISSING"))
                self.assertNotIn("OPENING-SHORT", [f.code for f in cr.check(text, "operator", self.root)])

    def test_one_part_takes_no_overall_picture(self):
        self.assertEqual([], self.findings(STORY, "OVERVIEW-MISSING"))

    def test_a_heading_inside_a_fence_is_no_part(self):
        text = STORY.replace("attempt 2   no resend", "## attempt 2   no resend")
        self.assertNotEqual(STORY, text)
        self.assertEqual([], self.findings(text, "OVERVIEW-MISSING"))

    def test_a_heading_under_where_to_look_is_no_part(self):
        self.assertEqual([], self.findings(STORY + "\n## Notes\n\n- a note\n", "OVERVIEW-MISSING"))

    def test_the_client_profile_never_asks_for_it(self):
        self.assertEqual([], self.findings(TWO_PARTS, "OVERVIEW-MISSING", "client"))

    def test_a_part_with_three_numbers_and_no_picture_is_a_warning_at_its_heading(self):
        text = NO_FENCE.replace("It now sends once.", "It waited 200 ms, then 400 ms, then 800 ms.")
        message = 'the part "How it works" gives 3 numbers and no picture: a table or a fenced picture carries the values (references/explaining.md § The pictures)'
        self.assertEqual([(3, cr.WARNING, message)], self.findings(text, "PART-NO-PICTURE"))

    def test_a_fence_or_a_table_in_the_part_clears_it(self):
        sentence = "It waited 200 ms, then 400 ms, then 800 ms."
        table = "\n\n| attempt | wait |\n|--|--|\n| 1 | 200 ms |\n"
        for case, text in {"fence": STORY.replace("It now sends once.", sentence),
                           "table": NO_FENCE.replace("It now sends once.", sentence + table)}.items():
            with self.subTest(case=case):
                self.assertEqual([], self.findings(text, "PART-NO-PICTURE"))

    def test_two_numbers_are_no_warning(self):
        text = NO_FENCE.replace("It now sends once.", "It waited 200 ms, then 400 ms.")
        self.assertEqual([], self.findings(text, "PART-NO-PICTURE"))

    def test_what_is_counted_in_a_part(self):
        cases = {
            "numbers inside its fence": (STORY.replace("attempt 2   no resend", "attempt 2   200 400 800"), 0),
            "the markers of a numbered list": (NO_FENCE.replace("It now sends once.", "\n1. one order\n2. one reply\n3. one log line"), 0),
            "a number in a code span": (NO_FENCE.replace("It now sends once.", "It reads `limit = 3` and `retry = 2` and `wait = 9`."), 0),
            "a number in each of three lines": (NO_FENCE.replace("It now sends once.", "It sent 2.\n\nIt waited 4.\n\nIt stopped at 6."), 3),
        }
        for case, (text, count) in cases.items():
            with self.subTest(case=case):
                self.assertEqual([count], [part.numbers for part in cr.story_layout(text.splitlines()).parts])

    def test_numbers_of_the_opening_are_no_part(self):
        text = NO_FENCE.replace("Nothing is needed from you.", "It sent 200, then 400, then 800 orders.")
        self.assertEqual([], self.findings(text, "PART-NO-PICTURE"))

    def test_the_layout_counts_the_rows_of_the_overall_picture(self):
        cases = {"fence": (OVERVIEW_FENCE, [2]), "table": (OVERVIEW_TABLE, [2]), "none": ("", [])}
        for case, (picture, rows) in cases.items():
            with self.subTest(case=case):
                layout = cr.story_layout(TWO_PARTS.replace(OPENING_END, OPENING_END + "\n" + picture).splitlines())
                self.assertEqual(rows, layout.opening_pictures)
                self.assertEqual(["How it works", "What is left"], [part.title for part in layout.parts])


def fenced(*lines):
    return STORY.replace("## Where to look", "```\n" + "\n".join(lines) + "\n```\n\n## Where to look")


GLYPH_TAIL = " in a picture or a table is drawn two cells wide or as an emoji: no documented terminal default draws it one cell, so the columns after it may shift. Use a word or an ASCII mark"


class Figures(unittest.TestCase):
    """These tests check FIG-WIDE, FIG-GLYPH and RAW-ESCAPE: what a terminal draws of a picture and a table."""

    def messages(self, text, code, profile="operator"):
        return [f.message for f in cr.check(text, profile, ".") if f.code == code]

    def test_a_picture_line_past_100_columns_is_a_warning(self):
        self.assertEqual(["a line of 101 columns in a picture, past 100: it wraps in a narrow pane"], self.messages(fenced("x" * 101), "FIG-WIDE"))
        self.assertEqual([], self.messages(fenced("x" * 100), "FIG-WIDE"))

    def test_a_wide_character_counts_two_columns_and_a_combining_mark_none(self):
        self.assertEqual(["a line of 102 columns in a picture, past 100: it wraps in a narrow pane"], self.messages(fenced("中" * 51), "FIG-WIDE"))
        self.assertEqual([], self.messages(fenced("e\u0301" * 100), "FIG-WIDE"))

    def test_prose_past_100_columns_is_no_picture(self):
        self.assertEqual([], self.messages(STORY.replace("It now sends once.", "It now sends once. " * 6), "FIG-WIDE"))

    def test_an_emoji_in_a_fence_or_a_table_row_is_a_warning_naming_it(self):
        self.assertEqual(['"✅" (U+2705)' + GLYPH_TAIL], self.messages(fenced("tests   ✅ passes"), "FIG-GLYPH"))
        table = STORY.replace("## Where to look", "| check | state |\n|--|--|\n| load | \u26a0\ufe0f not run |\n\n## Where to look")
        self.assertEqual(['"\u26a0\ufe0f" (U+26A0 U+FE0F)' + GLYPH_TAIL], self.messages(table, "FIG-GLYPH"))

    def test_one_finding_a_line(self):
        self.assertEqual(1, len(self.messages(fenced("✅ ✅ 中"), "FIG-GLYPH")))

    def test_box_and_block_glyphs_and_cyrillic_letters_are_one_cell(self):
        for line in ("─ │ ├ ▏ ▉ └──>", "проверка   прошла"):
            with self.subTest(line=line):
                self.assertEqual([], self.messages(fenced(line), "FIG-GLYPH"))

    def test_an_emoji_in_prose_is_no_picture(self):
        self.assertEqual([], self.messages(STORY.replace("It now sends once.", "It now sends once ✅."), "FIG-GLYPH"))

    def test_the_client_profile_checks_no_picture(self):
        text = GOOD_CLIENT + "\n```\n" + "✅" * 60 + "\n```\n"
        self.assertEqual([], self.messages(text, "FIG-GLYPH", "client") + self.messages(text, "FIG-WIDE", "client"))

    def test_a_terminal_escape_is_a_warning_in_both_profiles(self):
        message = "a terminal escape in the report: write the role (a word, a + or - line), not the color"
        escaped = "\x1b[31mfails\x1b[0m"
        self.assertEqual([message], self.messages(fenced(escaped), "RAW-ESCAPE"))
        self.assertEqual([message], self.messages(GOOD_CLIENT + f"3. The check {escaped}. Do you need it?\n", "RAW-ESCAPE", "client"))
        self.assertEqual([], self.messages(fenced("fails"), "RAW-ESCAPE"))


WORKED_REPORT = re.compile(r"^````markdown\n(.*?)^````$", re.M | re.S)


class WorkedReport(unittest.TestCase):
    """The worked report of references/report-template.md passes the check it teaches."""

    def test_the_worked_report_has_no_finding(self):
        template = (SCRIPTS.parent / "references" / "report-template.md").read_text(encoding="utf-8")
        report = WORKED_REPORT.search(template).group(1)
        root = Path(__file__).resolve().parent / "fixtures" / "page" / "repo"
        self.assertEqual([], [(f.line, f.code, f.message) for f in cr.check(report, "operator", root)])
        self.assertEqual(report, (root.parent / "report.md").read_text(encoding="utf-8"))


class Anchors(unittest.TestCase):
    """STORY anchors line 4 of a file of 30 lines. The fragment stands on the lines that a test chooses."""

    FRAGMENT_LINE = "    boolean retryOnTimeout = false;"
    NOT_ON_THAT_LINE = "`src/Router.java:4`: fragment `retryOnTimeout = false` is not on that line. "

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "src").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def fragment_findings(self, *places):
        lines = [self.FRAGMENT_LINE if number in places else f"    int field{number} = {number};" for number in range(1, 31)]
        (self.root / "src" / "Router.java").write_text("\n".join(lines) + "\n", encoding="utf-8")
        return [(f.level, f.message) for f in cr.check(STORY, "operator", self.root) if f.code == "ANCHOR-FRAGMENT"]

    def test_the_error_names_where_the_fragment_stands(self):
        cases = (
            ((17,), "It stands on line 17"),
            ((7,), "It stands on line 7"),  # three lines below the anchor, one past the warning's reach
            ((17, 25), "It stands on lines 17 and 25"),
            ((10, 12, 14, 16, 18), "It stands on lines 10, 12, 14, 16 and 18"),
            ((10, 12, 14, 16, 18, 20), "It stands on lines 10, 12, 14, 16, 18 and 1 more"),
            ((), "It stands nowhere in the file"),
        )
        for places, where in cases:
            with self.subTest(places=places):
                self.assertEqual([(cr.ERROR, self.NOT_ON_THAT_LINE + where)], self.fragment_findings(*places))

    def test_a_fragment_within_two_lines_of_the_anchor_stays_a_warning(self):
        expected = [(cr.WARNING, "`src/Router.java:4`: fragment found within two lines of the anchor, not on it")]
        self.assertEqual(expected, self.fragment_findings(6, 20))


class ClientProfile(unittest.TestCase):
    def codes(self, text, level=None):
        return [f.code for f in cr.check(text, "client") if level is None or f.level == level]

    def test_good_list_has_no_errors(self):
        self.assertEqual(self.codes(GOOD_CLIENT, cr.ERROR), [])

    def test_paths_sections_dates_effort_flagged(self):
        text = GOOD_CLIENT + (
            "3. Details are in section 4.2 of our report and in the file src/feed.py. We deliver by 12.11.2026, which takes 3 days of work, as agreed. Do you agree?\n"
        )
        codes = self.codes(text, cr.ERROR)
        for code in ("PATH", "SECTION-REF", "DATE", "EFFORT", "AS-AGREED"):
            self.assertIn(code, codes)

    def test_item_without_question_and_duplicate(self):
        text = GOOD_CLIENT + (
            "3. We build the second channel on your side when the first one drops.\n"
            "4. The feed now runs over one channel, and a channel drop loses data. Do you need a second channel on your side?\n"
        )
        findings = cr.check(text, "client")
        self.assertIn("QUESTION", [f.code for f in findings if f.level == cr.ERROR])
        self.assertIn("DUPLICATE", [f.code for f in findings if f.level == cr.WARNING])

    def test_numbers_and_identifiers(self):
        text = GOOD_CLIENT + "3. The sample has 12 files, 3 classes and 7 tests, built at f8a3c9a. Is the sample enough?\n"
        self.assertIn("NUMBERS", self.codes(text, cr.WARNING))
        self.assertIn("IDENTIFIER", self.codes(text, cr.ERROR))

    def test_internal_block_is_exempt(self):
        text = GOOD_CLIENT + "\n## Internal\n- Our file src/feed.py and the deadline by Friday.\n"
        self.assertEqual(self.codes(text, cr.ERROR), [])


VAGUE_MESSAGE = '"{}" with no number in its sentence: put the count or the share beside the word, or drop the word'


class VagueOperator(unittest.TestCase):
    """These tests check the VAGUE warning in the story above "Where to look". Each case puts its text in place of one
    sentence of STORY."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "src").mkdir()
        (self.root / "src" / "Router.java").write_text(SOURCE, encoding="utf-8")
        self.addCleanup(cr.build_patterns)

    def tearDown(self):
        self.tmp.cleanup()

    def vague(self, text):
        return [(f.line, f.level, f.message) for f in cr.check(text, "operator", self.root) if f.code == "VAGUE"]

    def story(self, sentence):
        return STORY.replace("It now sends once.", sentence)

    def test_a_vague_word_alone_is_a_warning_naming_it(self):
        self.assertEqual(self.vague(self.story("Most orders now go out once.")), [(5, cr.WARNING, VAGUE_MESSAGE.format("Most"))])

    def test_a_number_in_figures_or_in_words_clears_it(self):
        for sentence in ("Most of the 40 orders now go out once.", "Most of the three gateways now send once.",
                         "Half of the orders, most of them small, now go out once."):
            with self.subTest(sentence=sentence):
                self.assertEqual(self.vague(self.story(sentence)), [])

    def test_the_number_must_stand_in_the_same_sentence(self):
        self.assertEqual(self.vague(self.story("It sent 40 orders. Most went out once.")), [(5, cr.WARNING, VAGUE_MESSAGE.format("Most"))])

    def test_whole_words_only_in_any_case(self):
        self.assertEqual(self.vague(self.story("It almost never sent twice.")), [])
        self.assertEqual(self.vague(self.story("It sent the utmost care.")), [])
        self.assertEqual(self.vague(self.story("It MOSTLY sends once.")), [(5, cr.WARNING, VAGUE_MESSAGE.format("MOSTLY"))])
        self.assertEqual(self.vague(self.story("A lot of orders now go out once.")), [(5, cr.WARNING, VAGUE_MESSAGE.format("A lot of"))])

    def test_one_finding_a_line_naming_its_first_vague_word(self):
        self.assertEqual(self.vague(self.story("Several orders often failed. Many retried.")), [(5, cr.WARNING, VAGUE_MESSAGE.format("Several"))])

    def test_a_list_item_of_the_story_is_checked_and_its_marker_is_no_number(self):
        for item in ("- most orders went out twice", "1. most orders went out twice"):
            with self.subTest(item=item):
                text = STORY.replace("## How it works\n", f"## How it works\n\n{item}\n")
                self.assertEqual([code for _, _, code in self.vague(text)], [VAGUE_MESSAGE.format("most")])

    def test_a_code_span_a_fence_a_table_row_and_a_heading_are_not_checked(self):
        cases = {
            "code span": STORY.replace("It now sends once.", "The `most` flag stays off."),
            "fence": STORY.replace("attempt 2   no resend", "attempt 2   most resends"),
            "table row": STORY.replace("## Where to look", "| case | orders |\n|--|--|\n| most | many |\n\n## Where to look"),
            "heading": STORY.replace("## How it works", "## How most of it works"),
        }
        for case, text in cases.items():
            with self.subTest(case=case):
                self.assertEqual(self.vague(text), [])

    def test_under_where_to_look_no_warning(self):
        text = STORY + "- most places: the router\n"
        self.assertEqual(self.vague(text), [])

    def test_a_lexicon_adds_a_vague_word_and_a_number_word(self):
        lexicon = self.root / "lexicon.json"
        lexicon.write_text(json.dumps({"check_report": {"VAGUE": ["meistens"], "NUMBER_WORDS": ["drei"]}}), encoding="utf-8")
        self.assertEqual(self.vague(self.story("Es sendet meistens einmal.")), [])
        cr.apply_lexicon(str(lexicon))
        self.assertEqual(self.vague(self.story("Es sendet meistens einmal.")), [(5, cr.WARNING, VAGUE_MESSAGE.format("meistens"))])
        self.assertEqual(self.vague(self.story("Es sendet meistens drei Mal.")), [])
        self.assertEqual(self.vague(self.story("Most of drei gateways send once.")), [])


class VagueClient(unittest.TestCase):
    """These tests check the VAGUE warning in every prose sentence of a client list but the internal section."""

    def vague(self, text):
        return [(f.line, f.level, f.message) for f in cr.check(text, "client") if f.code == "VAGUE"]

    def test_a_vague_word_alone_is_a_warning_and_a_number_clears_it(self):
        self.assertEqual(self.vague(GOOD_CLIENT), [])
        item = "3. Several of your clients lose data on a drop. Do you need a second channel?\n"
        self.assertEqual(self.vague(GOOD_CLIENT + item), [(5, cr.WARNING, VAGUE_MESSAGE.format("Several"))])
        self.assertEqual(self.vague(GOOD_CLIENT + item.replace("Several", "Two")), [])
        self.assertEqual(self.vague(GOOD_CLIENT + item.replace("Several of your", "Several of your 12")), [])

    def test_prose_outside_the_list_is_checked(self):
        text = GOOD_CLIENT.replace("# Questions on the arrival feed\n", "# Questions on the arrival feed\n\nMost questions are short.\n")
        self.assertEqual(self.vague(text), [(3, cr.WARNING, VAGUE_MESSAGE.format("Most"))])

    def test_a_code_span_a_fence_a_table_a_heading_and_the_internal_section_are_not_checked(self):
        cases = {
            "code span": "3. The flag `often` is off. Do you need it?\n",
            "fence": "\n```\nmost rows\n```\n",
            "table row": "\n| case | many |\n|--|--|\n",
            "heading": "\n## Most questions\n",
            "internal": "\n## Internal\nMost of this is ours.\n",
        }
        for case, tail in cases.items():
            with self.subTest(case=case):
                self.assertEqual(self.vague(GOOD_CLIENT + tail), [])


class CommandLine(unittest.TestCase):
    def test_vague_is_a_warning_that_fails_only_under_strict(self):
        with tempfile.TemporaryDirectory() as d:
            report = Path(d) / "list.md"
            report.write_text(GOOD_CLIENT + "3. Several of your clients lose data on a drop. Do you need a second channel?\n", encoding="utf-8")
            loose = run_script("--profile", "client", str(report))
            self.assertEqual(loose.returncode, 0, loose.stdout)
            self.assertIn("warning VAGUE", loose.stdout)
            self.assertEqual(run_script("--profile", "client", "--strict", str(report)).returncode, 1)

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "src").mkdir()
            (root / "src" / "Router.java").write_text(SOURCE, encoding="utf-8")
            report = root / "report.md"
            report.write_text(STORY, encoding="utf-8")
            ok = run_script("--root", d, str(report))
            self.assertEqual(ok.returncode, 0, ok.stdout)
            report.write_text(STORY.split("## Where to look")[0], encoding="utf-8")
            bad = run_script("--root", d, "--json", str(report))
            self.assertEqual(bad.returncode, 1)
            self.assertIn('"WHERE-TO-LOOK"', bad.stdout)
            self.assertEqual(run_script("--root", d, str(root / "missing.md")).returncode, 2)

    def test_the_picture_warnings_fail_only_under_strict(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "src").mkdir()
            (Path(d) / "src" / "Router.java").write_text(SOURCE, encoding="utf-8")
            report = Path(d) / "report.md"
            report.write_text(TWO_PARTS.replace("attempt 2   no resend", "attempt 2   ✅ \x1b[32mno resend\x1b[0m" + "x" * 100), encoding="utf-8")
            loose = run_script("--root", d, str(report))
            self.assertEqual(loose.returncode, 0, loose.stdout)
            for code in ("OVERVIEW-MISSING", "FIG-WIDE", "FIG-GLYPH", "RAW-ESCAPE"):
                self.assertIn(f"warning {code}", loose.stdout)
            self.assertEqual(run_script("--root", d, "--strict", str(report)).returncode, 1)

    def test_the_paragraph_and_punctuation_warnings_fail_only_under_strict(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "src").mkdir()
            (Path(d) / "src" / "Router.java").write_text(SOURCE, encoding="utf-8")
            report = Path(d) / "report.md"
            report.write_text(STORY.replace("It now sends once.", "It sends once; the retry is off, i.e. gone." + " It stops." * 5), encoding="utf-8")
            loose = run_script("--root", d, str(report))
            self.assertEqual(loose.returncode, 0, loose.stdout)
            for code in ("PARAGRAPH-LONG", "SEMICOLON", "LATIN-ABBREV"):
                self.assertIn(f"warning {code}", loose.stdout)
            self.assertEqual(run_script("--root", d, "--strict", str(report)).returncode, 1)

    def test_strict_fails_on_a_warning(self):
        with tempfile.TemporaryDirectory() as d:
            report = Path(d) / "report.md"
            report.write_text(STORY.replace(" `retryOnTimeout = false`", "").replace("src/Router.java:4", "Router.java:4"), encoding="utf-8")
            (Path(d) / "Router.java").write_text(SOURCE, encoding="utf-8")
            self.assertEqual(run_script("--root", d, str(report)).returncode, 0)
            self.assertEqual(run_script("--root", d, "--strict", str(report)).returncode, 1)


class Lexicon(unittest.TestCase):
    """A lexicon file adds a language's headings and words to the English ones, and the patterns are rebuilt from it."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "src").mkdir()
        (self.root / "src" / "Router.java").write_text(SOURCE, encoding="utf-8")
        self.report = self.root / "report.md"
        self.report.write_text(STORY.replace("## Where to look", f"## {FOREIGN_HEADING}"), encoding="utf-8")
        self.lexicon = self.root / "lexicon.json"
        self.lexicon.write_text(json.dumps({"check_report": {"WHERE_TO_LOOK": [FOREIGN_HEADING]}}), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_report_on_stdin_is_read_as_utf8_under_another_stream_encoding(self):
        env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "PYTHONIOENCODING": "cp1252", "HANDOVER_FEEDBACK_DIR": os.environ["HANDOVER_FEEDBACK_DIR"], "XDG_CONFIG_HOME": str(self.root / "no-config")}
        done = subprocess.run([sys.executable, str(SCRIPTS / "check_report.py"), "--root", str(self.root), "--lexicon", str(self.lexicon), "-"],
                              input=self.report.read_bytes(), capture_output=True, env=env)
        self.assertEqual(done.returncode, 0, done.stdout.decode("utf-8", "replace") + done.stderr.decode("utf-8", "replace"))
        self.assertIn("0 error(s)", done.stdout.decode("utf-8"))
        cr.build_patterns()

    def test_list_heading_from_the_lexicon_is_accepted(self):
        without = run_script("--root", str(self.root), str(self.report))
        self.assertEqual(without.returncode, 1)
        self.assertIn("WHERE-TO-LOOK", without.stdout)
        with_lexicon = run_script("--root", str(self.root), "--lexicon", str(self.lexicon), str(self.report))
        self.assertEqual(with_lexicon.returncode, 0, with_lexicon.stdout)

    def test_lexicon_rebuilds_the_exported_heading_pattern(self):
        self.assertIsNone(cr.LOOK_HEADING.match(f"## {FOREIGN_HEADING}"))
        cr.apply_lexicon(str(self.lexicon))
        self.assertIsNotNone(cr.LOOK_HEADING.match(f"## {FOREIGN_HEADING}"))
        self.assertIsNotNone(cr.LOOK_HEADING.match("## Where to look"))

    def test_default_file_is_read(self):
        config = self.root / "config"
        (config / "handing-over-to-readers").mkdir(parents=True)
        (config / "handing-over-to-readers" / "lexicon.json").write_text(self.lexicon.read_text(encoding="utf-8"), encoding="utf-8")
        run = run_script("--root", str(self.root), str(self.report), config_home=config)
        self.assertEqual(run.returncode, 0, run.stdout)

    def test_missing_default_file_is_no_lexicon(self):
        run = run_script("--root", str(self.root), str(self.report), config_home=self.root / "no-config")
        self.assertEqual(run.returncode, 1)
        self.assertNotIn("lexicon", run.stderr)

    def test_unknown_key_or_bad_regex_is_unreadable(self):
        self.lexicon.write_text(json.dumps({"check_report": {"DANGER": ["Risk"]}}), encoding="utf-8")
        unknown = run_script("--root", str(self.root), "--lexicon", str(self.lexicon), str(self.report))
        self.assertEqual(unknown.returncode, 2)
        self.assertIn("unknown keys", unknown.stderr)
        self.lexicon.write_text(json.dumps({"check_report": {"WHERE_TO_LOOK": ["Look("]}}), encoding="utf-8")
        bad = run_script("--root", str(self.root), "--lexicon", str(self.lexicon), str(self.report))
        self.assertEqual(bad.returncode, 2)
        self.assertIn("regex", bad.stderr)
        self.lexicon.write_text(json.dumps({"other_script": {}}), encoding="utf-8")
        section = run_script("--root", str(self.root), "--lexicon", str(self.lexicon), str(self.report))
        self.assertEqual(section.returncode, 2)
        self.assertIn("sections", section.stderr)


if __name__ == "__main__":
    unittest.main()
