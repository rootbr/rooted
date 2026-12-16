#!/usr/bin/env python3
"""Unit tests for check-spelling.py: the word list, the prose of each kind of file, the places
where a British form keeps its spelling, --fix, --staged and the command line, each in a
temporary directory.

British forms stand in one-word constants below. The check reads a string without white space as
an identifier, so this file passes its own check.

Run:  python3 -m unittest discover -s tests -p 'test_*.py'   (from the repository root)
"""
import contextlib
import importlib.util
import io
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("check_spelling", ROOT / "check-spelling.py")
csp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(csp)

BEHAVIOUR = "behaviour"
BEHAVIOURAL = "behavioural"
COLOUR = "colour"
LABELLED = "labelled"
ORGANISATIONS = "organisations"
JUDGEMENT = "judgement"
LICENCE = "licence"
NORMALISE = "normalise"
GREY = "grey"
# A git hook exports these. Inherited, they would point the test repositories at the clone running the tests.
HOOK_VARIABLES = ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE", "GIT_OBJECT_DIRECTORY", "GIT_PREFIX")


def reported(path, text):
    """The (British, American) pairs the check reports in text read as the file at path."""
    return [(hit.word, hit.american) for hit in csp.scan(path, text) if hit.kept is None]


def kept(path, text):
    """The (British, reason) pairs the check leaves alone in text read as the file at path."""
    return [(hit.word, hit.kept) for hit in csp.scan(path, text) if hit.kept is not None]


class WordList(unittest.TestCase):
    def test_a_british_form_and_its_inflections_are_reported_with_the_american_form(self):
        text = f"The {BEHAVIOURAL} cases are {LABELLED} by {ORGANISATIONS}.\n"
        self.assertEqual(reported("notes.md", text),
                         [(BEHAVIOURAL, "behavioral"), (LABELLED, "labeled"), (ORGANISATIONS, "organizations")])

    def test_words_that_only_look_british_are_not_reported(self):
        text = "The programmer's analyses of the cancellation, a dialogue and an analogue.\n"
        self.assertEqual(csp.scan("notes.md", text), [])

    def test_the_british_noun_licence_becomes_license(self):
        self.assertEqual(reported("notes.md", f"Read the {LICENCE}.\n"), [(LICENCE, "license")])

    def test_a_capital_first_letter_and_capitals_are_kept_and_a_mixed_case_is_an_identifier(self):
        text = f"{COLOUR.capitalize()} matters. {COLOUR.upper()} too. Call {COLOUR[:3]}{COLOUR[3:].capitalize()}.\n"
        self.assertEqual(reported("notes.md", text), [("Colour", "Color"), ("COLOUR", "COLOR")])

    def test_the_word_list_holds_one_american_form_per_british_form_and_no_american_word(self):
        self.assertFalse(set(csp.WORDS) & set(csp.WORDS.values()))
        self.assertNotIn("analyses", csp.WORDS)
        self.assertEqual(csp.WORDS["analysed"], "analyzed")


class Prose(unittest.TestCase):
    def test_text_inside_quotation_marks_keeps_its_spelling(self):
        text = (f'A source says "{COLOUR} matters", another \u201c{COLOUR}\u201d, a third \u00ab{COLOUR}\u00bb, '
                f"and the title '{COLOUR} and shape' does too, but the {COLOUR} here is ours.\n")
        self.assertEqual(reported("notes.md", text), [(COLOUR, "color")])
        self.assertEqual([reason for _, reason in kept("notes.md", text)], ["quoted"] * 4)

    def test_a_cell_of_a_quote_column_keeps_its_spelling_and_the_other_cells_do_not(self):
        text = (f"| Claim | Source | Quote | Notes |\n|--|--|--|--|\n| our {COLOUR} | a book | its {COLOUR} \\| {GREY} | "
                f"a {LABELLED} note |\n\nThe {COLOUR} after the table.\n")
        self.assertEqual(reported("notes.md", text), [(COLOUR, "color"), (LABELLED, "labeled"), (COLOUR, "color")])
        self.assertEqual(kept("notes.md", text), [(COLOUR, "quoted"), (GREY, "quoted")])

    def test_an_apostrophe_inside_or_after_a_word_opens_no_quotation(self):
        text = f"The users' {COLOUR} and the parser's {BEHAVIOUR} differ from the '{GREY}' label.\n"
        self.assertEqual(reported("notes.md", text), [(COLOUR, "color"), (BEHAVIOUR, "behavior")])
        self.assertEqual(kept("notes.md", text), [(GREY, "quoted")])

    def test_a_quotation_wrapped_onto_the_next_line_keeps_its_spelling_up_to_its_closing_mark(self):
        text = f'The guide says "keep the\n{COLOUR} of a link" and our {COLOUR} follows.\n'
        self.assertEqual(reported("notes.md", text), [(COLOUR, "color")])
        self.assertEqual(csp.scan("notes.md", text)[0].kept, "quoted")

    def test_code_spans_and_fenced_blocks_keep_their_spelling(self):
        text = (f"Run `{NORMALISE}` first.\n\n```python\n{NORMALISE}(x)  # the {COLOUR}\n```\n\n"
                f"~~~\n{COLOUR}\n~~~\n\nThe {COLOUR} is set.\n")
        self.assertEqual(reported("notes.md", text), [(COLOUR, "color")])
        self.assertEqual([reason for _, reason in kept("notes.md", text)], ["code"] * 4)

    def test_urls_links_paths_files_options_calls_and_ids_keep_their_spelling(self):
        text = (f"See https://example.org/{COLOUR}, [the note](notes/{COLOUR}-guide.md#{COLOUR}), "
                f"research/a-{COLOUR}-note.md, {COLOUR}.py, config.{COLOUR}, --{COLOUR}, {NORMALISE}(), "
                f"H-held-{COLOUR}-marking and new-input-has-old-{BEHAVIOUR}-default, then the {COLOUR}.\n")
        self.assertEqual(reported("notes.md", text), [(COLOUR, "color")])
        self.assertEqual({reason for _, reason in kept("notes.md", text)}, {"identifier"})

    def test_a_hyphenated_word_of_prose_is_reported(self):
        self.assertEqual(reported("notes.md", f"A {BEHAVIOUR}-preserving change.\n"), [(BEHAVIOUR, "behavior")])

    def test_a_capitalised_form_inside_a_sentence_is_a_name_and_one_that_opens_a_sentence_is_not(self):
        text = (f"Nature Human {BEHAVIOUR.capitalize()} printed it. {BEHAVIOUR.capitalize()} follows.\n"
                f"- {BEHAVIOUR.capitalize()} in a list item\n| {BEHAVIOUR.capitalize()} | a cell |\n")
        self.assertEqual(reported("notes.md", text), [("Behaviour", "Behavior")] * 3)
        self.assertEqual(kept("notes.md", text), [("Behaviour", "name")])


class SourceFiles(unittest.TestCase):
    def test_python_comments_and_strings_with_white_space_are_prose_and_identifiers_are_code(self):
        text = (f'def {NORMALISE}(text):\n    """Return the text."""\n    # the {COLOUR} of a line\n'
                f'    key = "{LABELLED}"\n    return f"the {GREY} {{text}}"\n')
        self.assertEqual(reported("tool.py", text), [(COLOUR, "color"), (GREY, "gray")])
        self.assertEqual(kept("tool.py", text), [(NORMALISE, "code"), (LABELLED, "code")])

    def test_a_word_of_a_docstring_that_names_a_function_of_its_file_keeps_its_spelling(self):
        text = (f'def {NORMALISE}(text):\n    return text\n\n\ndef table():\n    """The table of {NORMALISE}."""\n'
                f'    return "cannot {NORMALISE} it"\n')
        self.assertEqual(reported("tool.py", text), [(NORMALISE, "normalize")])
        self.assertEqual(kept("tool.py", text), [(NORMALISE, "code"), (NORMALISE, "identifier")])

    def test_json_values_with_white_space_are_prose_and_keys_and_single_words_are_not(self):
        text = f'{{\n  "{COLOUR} name": "{GREY}",\n  "note": "the {COLOUR} of the page"\n}}\n'
        self.assertEqual(reported("data.json", text), [(COLOUR, "color")])
        self.assertEqual(kept("data.json", text), [(COLOUR, "code"), (GREY, "code")])

    def test_c_like_comments_and_strings_are_prose_and_code_is_not(self):
        text = f'// the {COLOUR} of a cell\nconst {JUDGEMENT} = "{GREY} text";\n/* {LABELLED} */\n'
        self.assertEqual(reported("page.js", text), [(COLOUR, "color"), (GREY, "gray"), (LABELLED, "labeled")])
        self.assertEqual(kept("page.js", text), [(JUDGEMENT, "code")])

    def test_html_tags_keep_their_spelling_and_text_does_not(self):
        text = f'<figure aria-{LABELLED}by="h-x">\n<p>The {COLOUR} of the <b>{GREY}</b> bar.</p>\n</figure>\n'
        self.assertEqual(reported("page.html", text), [(COLOUR, "color"), (GREY, "gray")])

    def test_a_citations_file_and_an_evaluation_tree_keep_their_spelling_whole(self):
        text = f"The {COLOUR} here.\n"
        for path in ("skills/s/maintenance/citations.json", "skills/s/evals/cases/one/new.md", "evals/runs/a.json"):
            with self.subTest(path=path):
                self.assertEqual(kept(path, text), [(COLOUR, "source")])

    def test_the_id_of_a_rule_line_of_a_map_keeps_its_spelling_and_the_rest_of_the_line_does_not(self):
        text = f"- **H-{COLOUR}-cue: one {COLOUR} each** \u00b7 a {COLOUR} per role \u00b7 kind: claim\n"
        self.assertEqual(reported("maintenance/rules-provenance.md", text), [(COLOUR, "color")])
        self.assertEqual(reported("maintenance/notes.md", text), [(COLOUR, "color")] * 2)


class Scan(unittest.TestCase):
    """A temporary directory, and git that reads neither the user's nor the system's config."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        empty = self.tmp / "empty-gitconfig"
        empty.write_text("")
        self.env = mock.patch.dict(os.environ, {"GIT_CONFIG_GLOBAL": str(empty), "GIT_CONFIG_NOSYSTEM": "1",
                                                "GIT_CEILING_DIRECTORIES": str(self.tmp.parent)})
        self.env.start()
        for name in HOOK_VARIABLES:
            os.environ.pop(name, None)

    def tearDown(self):
        self.env.stop()
        shutil.rmtree(self.tmp)

    def write(self, path, content):
        full = self.tmp / path
        full.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            full.write_bytes(content)
        else:
            full.write_text(content, encoding="utf-8")
        return full

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = csp.main([str(arg) for arg in argv])
        return code, out.getvalue(), err.getvalue()


class Files(Scan):
    def test_a_finding_prints_its_path_line_column_and_forms_and_exits_1(self):
        notes = self.write("notes.md", f"# Title\n\nThe {COLOUR} is {GREY}.\n")
        self.assertEqual(self.run_main("--root", self.tmp, notes), (
            1,
            f"{notes}:3:5: {COLOUR} -> color\n"
            f"{notes}:3:15: {GREY} -> gray\n"
            "check-spelling: 2 British forms in 1 file\n",
            ""))

    def test_a_clean_file_and_a_binary_file_exit_0(self):
        notes = self.write("notes.md", "The color is gray.\n")
        image = self.write("logo.bin", f"\0{COLOUR}".encode())
        self.assertEqual(self.run_main("--root", self.tmp, notes, image),
                         (0, "check-spelling: 0 British forms in 1 file\n", ""))

    def test_kept_prints_each_form_left_alone_with_its_reason(self):
        notes = self.write("notes.md", f'The "{COLOUR}" and `{GREY}`.\n')
        self.assertEqual(self.run_main("--kept", "--root", self.tmp, notes), (
            0,
            f"{notes}:1:6: {COLOUR} kept: quoted\n"
            f"{notes}:1:19: {GREY} kept: code\n"
            "check-spelling: 0 British forms in 1 file\n",
            ""))

    def test_fix_rewrites_each_reported_form_in_its_case_and_a_second_run_changes_nothing(self):
        source = f'{COLOUR.capitalize()} the "{COLOUR}" and the {COLOUR}; {JUDGEMENT.upper()} as `{GREY}`.\n'
        notes = self.write("notes.md", source)
        code, out, err = self.run_main("--fix", "--root", self.tmp, notes)
        self.assertEqual((code, out.splitlines()[-1], err), (0, "check-spelling: 3 British forms rewritten in 1 file", ""))
        expected = f'Color the "{COLOUR}" and the color; JUDGMENT as `{GREY}`.\n'
        self.assertEqual(notes.read_text(encoding="utf-8"), expected)
        self.assertEqual(self.run_main("--fix", "--root", self.tmp, notes),
                         (0, "check-spelling: 0 British forms rewritten in 0 files\n", ""))
        self.assertEqual(notes.read_text(encoding="utf-8"), expected)

    def test_a_kept_path_is_read_from_the_repository_root(self):
        cited = self.write("skills/s/evals/case.md", f"The {COLOUR}.\n")
        self.assertEqual(self.run_main("--root", self.tmp, cited)[0], 0)
        self.assertEqual(self.run_main("--root", self.tmp / "skills" / "s" / "evals", cited)[0], 1)

    def test_a_file_that_cannot_be_read_exits_2_with_its_path(self):
        absent = self.tmp / "absent.md"
        self.assertEqual(self.run_main(absent),
                         (2, "", f"check-spelling: {absent}: cannot read: No such file or directory\n"))

    def test_no_mode_or_both_modes_is_wrong_usage(self):
        notes = self.write("notes.md", "text\n")
        for argv in ((), ("--staged", notes), ("--fix", "--staged")):
            with self.subTest(argv=argv), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as stop:
                    csp.main([str(arg) for arg in argv])
                self.assertEqual(stop.exception.code, 2)


class Staged(Scan):
    def setUp(self):
        super().setUp()
        self.repo = self.tmp / "repo"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("config", "user.name", "Test Author")
        self.git("config", "user.email", "author@example.org")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.repo), *args], check=True, capture_output=True)

    def stage(self, path, content):
        self.write(Path("repo") / path, content)
        self.git("add", "--", path)

    def commit(self, path, content):
        self.stage(path, content)
        self.git("commit", "-q", "-m", "base")

    def test_only_the_added_lines_are_reported(self):
        self.commit("notes.md", f"one {COLOUR}\ntwo\nthree\n")
        self.stage("notes.md", f"one {COLOUR}\ntwo {GREY}\nthree\nfour {LABELLED}\n")
        self.assertEqual(self.run_main("--staged", "--root", self.repo), (
            1,
            f"notes.md:2:5: {GREY} -> gray\n"
            f"notes.md:4:6: {LABELLED} -> labeled\n"
            "check-spelling: 2 British forms in 2 added lines\n",
            ""))

    def test_a_changed_line_keeps_the_forms_it_had_and_a_new_form_is_reported(self):
        self.commit("notes.md", f"one {COLOUR} here\ntwo\n")
        self.stage("notes.md", f"one {COLOUR} there and {COLOUR} again\ntwo {GREY}\n")
        self.assertEqual(self.run_main("--staged", "--root", self.repo), (
            1,
            f"notes.md:1:22: {COLOUR} -> color\n"
            f"notes.md:2:5: {GREY} -> gray\n"
            "check-spelling: 2 British forms in 2 added lines\n",
            ""))

    def test_a_form_moved_inside_one_hunk_passes_and_a_form_moved_to_another_hunk_is_reported(self):
        self.commit("notes.md", f"a {COLOUR}\nb\nc\nd\ne\n")
        self.stage("notes.md", f"a\nb {COLOUR}\nc\nd\ne\n")
        self.assertEqual(self.run_main("--staged", "--root", self.repo),
                         (0, "check-spelling: 0 British forms in 2 added lines\n", ""))
        self.stage("notes.md", f"a\nb\nc\nd\ne {COLOUR}\n")
        self.assertEqual(self.run_main("--staged", "--root", self.repo), (
            1,
            f"notes.md:5:3: {COLOUR} -> color\n"
            "check-spelling: 1 British form in 2 added lines\n",
            ""))

    def test_a_renamed_file_keeps_the_forms_it_had_under_its_old_path(self):
        body = "".join(f"line {n} of the notes\n" for n in range(20))
        self.commit("old.md", f"the {COLOUR}\n{body}")
        self.git("mv", "old.md", "new.md")
        self.stage("new.md", f"the {COLOUR} still\n{body}")
        self.assertEqual(self.run_main("--staged", "--root", self.repo),
                         (0, "check-spelling: 0 British forms in 1 added line\n", ""))

    def test_an_added_line_inside_a_fence_opened_on_an_unchanged_line_keeps_its_spelling(self):
        self.commit("notes.md", "Intro.\n\n```\nfirst\n```\n")
        self.stage("notes.md", f"Intro.\n\n```\nfirst\n{COLOUR}\n```\n")
        self.assertEqual(self.run_main("--staged", "--root", self.repo),
                         (0, "check-spelling: 0 British forms in 1 added line\n", ""))

    def test_a_rule_line_added_to_a_map_is_checked_and_its_id_is_kept(self):
        self.stage("maintenance/rules-provenance.md", f"- **One {COLOUR} each** \u00b7 a {GREY} rule\n")
        self.assertEqual(self.run_main("--staged", "--root", self.repo), (
            1,
            f"maintenance/rules-provenance.md:1:27: {GREY} -> gray\n"
            "check-spelling: 1 British form in 1 added line\n",
            ""))

    def test_a_path_with_a_space_is_read_from_the_index(self):
        self.stage("docs/my notes.md", f"the {COLOUR}\n")
        self.assertEqual(self.run_main("--staged", "--root", self.repo), (
            1,
            f"docs/my notes.md:1:5: {COLOUR} -> color\n"
            "check-spelling: 1 British form in 1 added line\n",
            ""))

    def test_staged_outside_a_repository_exits_2_with_gits_message(self):
        code, out, err = self.run_main("--staged", "--root", self.tmp)
        self.assertEqual((code, out), (2, ""))
        self.assertRegex(err, r"^check-spelling: git rev-parse --git-dir failed: fatal: not a git repository")


if __name__ == "__main__":
    unittest.main()
