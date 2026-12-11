#!/usr/bin/env python3
"""Unit tests for select-cards.py: eligibility by step, by applies_to and by the languages the zone
shows; a match by a trigger over a zone or text line, by `signal:added_file` and by
`signal:test_file`, with no other signal measured; the walk of a zone directory past vendored and
unknown-language files; the rank by distinct matched lines, severity and rule_id; the cap per step
and its cut count; --include outside the cap and at its step; a card printed once across steps; the
block and JSON outputs, the exit statuses and the same output for the same inputs, through the
script as a subprocess; and the recall over the seeds of the two review fixtures, printed and held
as a floor.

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
SELECT = os.path.join(SCRIPTS, "select-cards.py")
sys.path.insert(0, SCRIPTS)
spec = importlib.util.spec_from_file_location("select_cards", SELECT)
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)
from cardlib import PREFIX_DOMAIN, body_blocks  # noqa: E402

CORPORA = [os.path.join(SKILL, "references", name) for name in ("craft-cards", "craft-cards-java", "craft-cards-python")]
FIXTURES = [(os.path.join(SKILL, "evals", "expected.json"), os.path.join(SKILL, "evals", "fixture", "head")),
            (os.path.join(SKILL, "evals", "expected-java.json"), os.path.join(SKILL, "evals", "fixture-java", "head"))]
# The seeds whose card the selection reaches over the seed's file at the card's steps, with all three
# corpora and no --applies-to, as the skill runs it; a change that reaches fewer fails here.
RECALL_FLOOR = 58


def read_json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def card(cards_dir, rule_id, triggers, step=("design",), applies_to=("universal",), severity="major"):
    """Write a card that cardlib.read_card accepts; its title, Thesis and Limits name its rule_id."""
    domain = PREFIX_DOMAIN.get(rule_id.split("-")[0], "code")
    quoted = ", ".join("'%s'" % t.replace("'", "''") for t in triggers)
    write(os.path.join(cards_dir, rule_id.lower() + ".md"), (
        "---\ntitle: %s title\nrule_id: %s\ndomain: %s\nstep: [%s]\napplies_to: [%s]\ntriggers: [%s]\n"
        "scope: hunk\ncheck_kind: semantic\nseverity_default: %s\n---\n\n# %s title\n\n"
        "## Thesis\n%s thesis.\n\n## Rationale\nr.\n\n## Example\n```python\nbad: x\ngood: y\n```\n\n"
        "## Limits\n%s limits, first paragraph.\n\nSecond paragraph.\n\n## Validator\nv.\n\n## Finding output\nf.\n")
        % (rule_id, rule_id, domain, ", ".join(step), ", ".join(applies_to), quoted, severity, rule_id, rule_id, rule_id))


class Corpus(unittest.TestCase):
    """A temporary cards directory and a temporary tree for the zone."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = os.path.realpath(self.tmp.name)
        self.cards_dir = os.path.join(self.root, "cards")
        os.makedirs(self.cards_dir)

    def tearDown(self):
        self.tmp.cleanup()

    def file(self, rel, text):
        return write(os.path.join(self.root, "tree", rel), text)

    def select(self, steps=("design",), **kwargs):
        result, unknown = sc.select(sc.load_cards([self.cards_dir]), list(steps), **kwargs)
        self.unknown = unknown
        return result["steps"]

    def ids(self, steps=("design",), **kwargs):
        """{step: [rule_id, ...]} of the selection."""
        return {step: [c["rule_id"] for c in entry["cards"]] for step, entry in self.select(steps, **kwargs).items()}


class Eligibility(Corpus):
    def test_a_trigger_matches_a_zone_line(self):
        card(self.cards_dir, "DSN-1", [r"\bfoo\("])
        card(self.cards_dir, "DSN-2", [r"\bbar\("])
        zone = self.file("src/a.py", "def foo():\n    return 1\n")
        self.assertEqual(self.ids(zone=[zone]), {"design": ["DSN-1"]})

    def test_a_trigger_matches_a_text_line(self):
        card(self.cards_dir, "DSN-1", [r"rate limit"])
        self.assertEqual(self.ids(texts=[("task.md", "Add a rate limit to the API.\n")]), {"design": ["DSN-1"]})

    def test_a_card_of_another_step_is_not_eligible(self):
        card(self.cards_dir, "DSN-1", [r"foo"], step=("implement",))
        zone = self.file("src/a.py", "foo\n")
        self.assertEqual(self.ids(zone=[zone]), {"design": []})

    def test_a_matched_critical_card_is_never_cut_by_the_cap(self):
        card(self.cards_dir, "DSN-1", [r"foo"], severity="suggestion")
        card(self.cards_dir, "DSN-2", [r"foo"], severity="suggestion")
        card(self.cards_dir, "DSN-3", [r"bar"], severity="critical")
        zone = self.file("src/a.py", "foo\nfoo again\nbar\n")
        result, _ = sc.select(sc.load_cards([self.cards_dir]), ["design"], [zone], cap=1)
        self.assertEqual([c["rule_id"] for c in result["steps"]["design"]["cards"]], ["DSN-3"])

    def test_a_facet_other_than_a_language_excludes_no_card(self):
        card(self.cards_dir, "TST-1", [r"assert"], applies_to=("tests",))
        zone = self.file("tests/test_a.py", "assert x\n")
        self.assertEqual(self.ids(zone=[zone]), {"design": ["TST-1"]})

    def test_a_language_card_needs_its_language_shown_by_the_zone_or_named(self):
        card(self.cards_dir, "JAVA-1", [r"synchronized"], applies_to=("java",))
        py = self.file("src/a.py", "synchronized\n")
        java = self.file("src/A.java", "synchronized\n")
        self.assertEqual(self.ids(zone=[py]), {"design": []})
        self.assertEqual(self.ids(zone=[java]), {"design": ["JAVA-1"]})
        self.assertEqual(self.ids(zone=[py], facets=["java"]), {"design": ["JAVA-1"]})

    def test_a_named_facet_does_not_admit_a_language_card_of_another_language(self):
        card(self.cards_dir, "JAVA-1", [r"handler"], applies_to=("java", "service-boundary"))
        py = self.file("src/a.py", "handler\n")
        self.assertEqual(self.ids(zone=[py], facets=["service-boundary"]), {"design": []})

    def test_a_text_file_shows_no_language(self):
        card(self.cards_dir, "JAVA-1", [r"synchronized"], applies_to=("java",))
        self.assertEqual(self.ids(texts=[("Brief.java", "synchronized\n")]), {"design": []})


class Signals(Corpus):
    def test_a_path_that_does_not_exist_matches_added_file_and_shows_its_language(self):
        card(self.cards_dir, "JAVA-1", ["signal:added_file"], applies_to=("java",))
        card(self.cards_dir, "DSN-1", ["signal:added_file"])
        existing = self.file("src/B.java", "class B {}\n")
        new = os.path.join(self.root, "tree", "src", "A.java")
        self.assertEqual(self.ids(zone=[new]), {"design": ["DSN-1", "JAVA-1"]})
        self.assertEqual(self.ids(zone=[existing]), {"design": []})

    def test_a_test_path_matches_test_file(self):
        card(self.cards_dir, "DSN-1", ["signal:test_file"])
        source = self.file("src/a.py", "x = 1\n")
        test = self.file("tests/test_a.py", "x = 1\n")
        self.assertEqual(self.ids(zone=[source]), {"design": []})
        self.assertEqual(self.ids(zone=[test]), {"design": ["DSN-1"]})

    def test_another_signal_is_not_measured(self):
        card(self.cards_dir, "DSN-1", ["signal:long_routine", "signal:magic_number"])
        zone = self.file("src/a.py", "\n".join("x = %d" % n for n in range(100)))
        self.assertEqual(self.ids(zone=[zone]), {"design": []})


class Walk(Corpus):
    def test_a_directory_is_walked_past_vendored_and_unknown_language_files(self):
        card(self.cards_dir, "DSN-1", [r"needle"])
        self.file("node_modules/lib/a.js", "needle\n")
        self.file("assets/blob.bin", "needle\n")
        self.file("src/a.py", "hay\n")
        zone = os.path.join(self.root, "tree")
        self.assertEqual(self.ids(zone=[zone]), {"design": []})
        self.file("src/b.py", "needle\nneedle again\n")
        self.assertEqual(self.select(zone=[zone])["design"]["matched"], 1)

    def test_a_walked_file_shows_its_language(self):
        card(self.cards_dir, "JAVA-1", [r"synchronized"], applies_to=("java",))
        self.file("src/A.java", "synchronized\n")
        self.assertEqual(self.ids(zone=[os.path.join(self.root, "tree")]), {"design": ["JAVA-1"]})


class Rank(Corpus):
    def test_lines_then_severity_then_rule_id_by_number(self):
        card(self.cards_dir, "DSN-10", [r"alpha"])
        card(self.cards_dir, "DSN-9", [r"alpha"])
        card(self.cards_dir, "DSN-3", [r"alpha"], severity="critical")
        card(self.cards_dir, "DSN-4", [r"alpha|beta"], severity="suggestion")
        zone = self.file("src/a.py", "alpha\nbeta\n")
        self.assertEqual(self.ids(zone=[zone]), {"design": ["DSN-4", "DSN-3", "DSN-9", "DSN-10"]})

    def test_a_line_two_triggers_match_counts_once(self):
        card(self.cards_dir, "DSN-1", [r"alpha", r"alp"], severity="suggestion")
        card(self.cards_dir, "DSN-2", [r"alpha"], severity="critical")
        zone = self.file("src/a.py", "alpha\n")
        self.assertEqual(self.ids(zone=[zone]), {"design": ["DSN-2", "DSN-1"]})

    def test_the_cap_holds_per_step_and_counts_the_cut(self):
        for n in range(1, 4):
            card(self.cards_dir, "DSN-%d" % n, [r"alpha"])
        zone = self.file("src/a.py", "alpha\n")
        entry = self.select(zone=[zone], cap=1)["design"]
        self.assertEqual(([c["rule_id"] for c in entry["cards"]], entry["matched"], entry["cut"]), (["DSN-1"], 3, 2))


class Include(Corpus):
    def setUp(self):
        super().setUp()
        for n in range(1, 4):
            card(self.cards_dir, "DSN-%d" % n, [r"alpha"])
        card(self.cards_dir, "TST-1", [r"never"], step=("test",), applies_to=("tests",))
        self.zone = self.file("src/a.py", "alpha\n")

    def test_an_include_is_selected_outside_the_cap_and_counted_as_matched(self):
        entry = self.select(zone=[self.zone], cap=1, include=["DSN-3"])["design"]
        self.assertEqual(([c["rule_id"] for c in entry["cards"]], entry["matched"], entry["cut"]), (["DSN-1", "DSN-3"], 3, 1))

    def test_an_include_sits_at_the_first_given_step_its_list_holds(self):
        self.assertEqual(self.ids(("design", "test"), zone=[self.zone], include=["TST-1"]),
                         {"design": ["DSN-1", "DSN-2", "DSN-3"], "test": ["TST-1"]})

    def test_an_include_whose_steps_are_not_given_sits_at_the_first_step(self):
        self.assertEqual(self.ids(("design", "implement"), zone=[self.zone], include=["TST-1"]),
                         {"design": ["DSN-1", "DSN-2", "DSN-3", "TST-1"], "implement": []})

    def test_an_id_no_card_holds_is_returned(self):
        self.ids(zone=[self.zone], include=["DSN-99", "DSN-1"])
        self.assertEqual(self.unknown, ["DSN-99"])


class Steps(Corpus):
    def test_a_card_selected_at_an_earlier_step_is_printed_and_counted_there_only(self):
        card(self.cards_dir, "DSN-1", [r"alpha"], step=("design", "implement"))
        card(self.cards_dir, "CODE-1", [r"alpha"], step=("implement",))
        zone = self.file("src/a.py", "alpha\n")
        steps = self.select(("design", "implement"), zone=[zone])
        self.assertEqual({s: ([c["rule_id"] for c in e["cards"]], e["matched"]) for s, e in steps.items()},
                         {"design": (["DSN-1"], 1), "implement": (["CODE-1"], 1)})

    def test_a_card_cut_at_an_earlier_step_may_be_selected_at_a_later_one(self):
        card(self.cards_dir, "DSN-1", [r"alpha"], step=("design",))
        card(self.cards_dir, "DSN-2", [r"alpha"], step=("design", "implement"))
        zone = self.file("src/a.py", "alpha\n")
        self.assertEqual(self.ids(("design", "implement"), zone=[zone], cap=1), {"design": ["DSN-1"], "implement": ["DSN-2"]})


class Script(Corpus):
    def run_select(self, *args):
        return subprocess.run([sys.executable, SELECT, "--cards-dir", self.cards_dir, *args], capture_output=True, text=True)

    def setUp(self):
        super().setUp()
        card(self.cards_dir, "DSN-1", [r"alpha"], severity="critical")
        card(self.cards_dir, "DSN-2", [r"alpha"])
        self.zone = self.file("src/a.py", "alpha\n")

    def test_the_block_prints_each_step_its_counts_and_each_card(self):
        result = self.run_select("--step", "design", "--step", "test", "--zone", self.zone, "--cap", "1")
        path = os.path.join(self.cards_dir, "dsn-1.md")
        self.assertEqual((result.returncode, result.stderr), (0, ""))
        self.assertEqual(result.stdout,
                         "## Cards: design — 1 of 2 matched, 1 cut\n"
                         "### DSN-1 · DSN-1 title\n"
                         "path: %s\n"
                         "Thesis: DSN-1 thesis.\n"
                         "Limits: DSN-1 limits, first paragraph.\n\nSecond paragraph.\n"
                         "\n"
                         "## Cards: test — none matched\n" % path)

    def test_json_carries_the_contract_keys(self):
        result = self.run_select("--step", "design", "--step", "test", "--zone", self.zone, "--format", "json")
        record = json.loads(result.stdout)
        self.assertEqual(list(record), ["steps"])
        self.assertEqual(list(record["steps"]), ["design", "test"])
        self.assertEqual(record["steps"]["test"], {"matched": 0, "cut": 0, "cards": []})
        design = record["steps"]["design"]
        self.assertEqual((design["matched"], design["cut"]), (2, 0))
        self.assertEqual(list(design["cards"][0]), ["rule_id", "title", "path", "thesis", "limits"])
        self.assertEqual([c["rule_id"] for c in design["cards"]], ["DSN-1", "DSN-2"])

    def test_the_same_inputs_give_the_same_output(self):
        args = ("--step", "design", "--zone", os.path.join(self.root, "tree"), "--format", "json")
        self.assertEqual(self.run_select(*args).stdout, self.run_select(*args).stdout)

    def test_an_include_no_card_holds_exits_one_and_still_prints(self):
        result = self.run_select("--step", "design", "--zone", self.zone, "--include", "DSN-99")
        self.assertEqual(result.returncode, 1)
        self.assertIn("DSN-99", result.stderr)
        self.assertTrue(result.stdout.startswith("## Cards: design — 2 of 2 matched, 0 cut\n"), result.stdout)

    def test_input_errors_exit_two(self):
        missing = os.path.join(self.root, "absent")
        for args in (("--step", "deploy"), ("--step", "design", "--text", missing), ("--step", "design", "--cap", "-1")):
            with self.subTest(args=args):
                self.assertEqual(self.run_select(*args).returncode, 2)
        result = subprocess.run([sys.executable, SELECT, "--step", "design", "--cards-dir", missing], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)

    def test_without_a_cards_dir_the_universal_corpus_is_read(self):
        result = subprocess.run([sys.executable, SELECT, "--step", "design", "--zone", FIXTURES[0][1], "--format", "json"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        cards = json.loads(result.stdout)["steps"]["design"]["cards"]
        self.assertTrue(cards)
        self.assertEqual({os.path.dirname(c["path"]) for c in cards}, {os.path.realpath(CORPORA[0])})


class Blocks(unittest.TestCase):
    def test_a_fenced_heading_stays_in_its_block_and_a_repeated_heading_keeps_the_first(self):
        text = ("---\nrule_id: X-1\n---\n\n# Title\n\n## Thesis\nOne.\n\n## Example\n```markdown\n## Limits\n```\n\n"
                "## Limits\nTwo.\n\n## Thesis\nLater.\n")
        self.assertEqual(body_blocks(text), {"Thesis": "One.", "Example": "```markdown\n## Limits\n```", "Limits": "Two."})


class Recall(unittest.TestCase):
    def test_the_selection_reaches_the_seeded_cards_of_the_review_fixtures(self):
        cards = sc.load_cards(CORPORA)
        by_id = {c["rule_id"]: c for c in cards}
        reached, missed = 0, []
        seeds = [(seed, head) for expected, head in FIXTURES for seed in read_json(expected)["seeds"]]
        for seed, head in seeds:
            target = by_id[seed["rule_id"]]
            zone = os.path.join(head, seed["file"])
            result, _ = sc.select(cards, target["step"], [zone])
            if any(c["rule_id"] == target["rule_id"] for entry in result["steps"].values() for c in entry["cards"]):
                reached += 1
                continue
            files, languages, signals = sc.read_zone([zone])
            if not any(sc.eligible(target, step, languages, set()) for step in target["step"]):
                cause = "not eligible: applies_to %s" % ",".join(target["applies_to"])
            elif not sc.matched_lines([target], files, signals)[target["rule_id"]]:
                cause = "no trigger matched"
            else:
                cause = "cut by the cap"
            missed.append("  %s %s — %s" % (seed["id"], target["rule_id"], cause))
        sys.stderr.write("\nselect-cards recall on the review fixtures: %d of %d seeds (%.0f%%); missed:\n%s\n"
                         % (reached, len(seeds), 100.0 * reached / len(seeds), "\n".join(missed)))
        self.assertGreaterEqual(reached, RECALL_FLOOR)


if __name__ == "__main__":
    unittest.main()
