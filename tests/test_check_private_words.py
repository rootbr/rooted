#!/usr/bin/env python3
"""Unit tests for check-private-words.py: the word list syntax, the staged diff, a commit message,
file arguments and the git config key, each in a temporary directory with invented words.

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
spec = importlib.util.spec_from_file_location("check_private_words", ROOT / "check-private-words.py")
cpw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cpw)

NO_LIST = "check-private-words: no word list configured (git config rooted.privateWords <path>)\n"
# A git hook exports these; inherited, they would point the test repositories at the clone running the tests.
HOOK_VARIABLES = ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE", "GIT_OBJECT_DIRECTORY", "GIT_PREFIX")


class Scan(unittest.TestCase):
    """A temporary directory holding the word list, and git that reads neither the user's nor the system's config."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.list = self.tmp / "private-words"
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

    def words(self, text):
        self.list.write_text(text, encoding="utf-8")

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cpw.main([str(arg) for arg in argv])
        return code, out.getvalue(), err.getvalue()


class Repo(Scan):
    """A git repository in the temporary directory, apart from the word list."""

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


class StagedDiff(Repo):
    def test_a_listed_word_in_an_added_line_fails_with_its_path_and_line(self):
        self.words("Acme Widgets\n")
        self.commit("docs/notes.md", "one\ntwo\nthree\nfour\nfive\n")
        self.stage("docs/notes.md", "one\nBuilt for Acme Widgets.\nthree\nfour\nfive\n++ b/other.md, by Acme Widgets\n")
        self.assertEqual(self.run_main("--staged", "--words", self.list, "--root", self.repo), (
            1,
            "docs/notes.md:2: Acme Widgets (word list line 1)\n"
            "docs/notes.md:6: Acme Widgets (word list line 1)\n"
            "check-private-words: 2 findings in 2 scanned lines\n",
            ""))

    def test_a_word_in_a_removed_line_or_an_untouched_line_passes(self):
        self.words("Acme Widgets\n")
        self.commit("notes.md", "Acme Widgets\nkeep\nAcme Widgets again\n")
        self.stage("notes.md", "keep\nAcme Widgets again\nnew line\n")
        self.assertEqual(self.run_main("--staged", "--words", self.list, "--root", self.repo),
                         (0, "check-private-words: 0 findings in 1 scanned line\n", ""))

    def test_a_binary_file_is_skipped(self):
        self.words("Acme Widgets\n")
        self.stage("a-logo.bin", b"Acme Widgets\0\x01\x02\n")
        self.stage("b-notes.md", "for Acme Widgets\n")
        self.assertEqual(self.run_main("--staged", "--words", self.list, "--root", self.repo), (
            1,
            "b-notes.md:1: Acme Widgets (word list line 1)\n"
            "check-private-words: 1 finding in 1 scanned line\n",
            ""))

    def test_a_path_with_a_space_or_a_letter_outside_ascii_is_printed_as_staged(self):
        self.words("Acme Widgets\n")
        self.stage("docs/café notes.md", "für Acme Widgets\n")
        self.assertEqual(self.run_main("--staged", "--words", self.list, "--root", self.repo), (
            1,
            "docs/café notes.md:1: Acme Widgets (word list line 1)\n"
            "check-private-words: 1 finding in 1 scanned line\n",
            ""))

    def test_staged_outside_a_repository_exits_2_with_gits_message(self):
        self.words("Acme Widgets\n")
        code, out, err = self.run_main("--staged", "--words", self.list, "--root", self.tmp)
        self.assertEqual((code, out), (2, ""))
        self.assertRegex(err, r"^check-private-words: git rev-parse --git-dir failed: fatal: not a git repository")


class WordList(Scan):
    def test_an_allowed_phrase_passes_and_the_bare_word_fails(self):
        self.words("Roe\n!Jane Roe\n")
        notes = self.write("credits.md", "Written by Jane Roe.\nAsk Roe first.\n")
        self.assertEqual(self.run_main("--words", self.list, notes), (
            1,
            f"{notes}:2: Roe (word list line 1)\n"
            "check-private-words: 1 finding in 2 scanned lines\n",
            ""))

    def test_comment_and_blank_lines_of_the_list_are_skipped(self):
        self.words("# Jane Roe\n\n   \nAcme\n")
        notes = self.write("notes.md", "# Jane Roe reviewed this\nAcme ships it\n")
        self.assertEqual(self.run_main("--words", self.list, notes), (
            1,
            f"{notes}:2: Acme (word list line 4)\n"
            "check-private-words: 1 finding in 2 scanned lines\n",
            ""))

    def test_a_line_that_is_no_expression_exits_2_and_names_the_list_line_without_its_text(self):
        self.words("Acme\n(Jane Roe\n")
        notes = self.write("notes.md", "Jane Roe\n")
        self.assertEqual(self.run_main("--words", self.list, notes),
                         (2, "", f"check-private-words: {self.list}:2: not a regular expression\n"))

    def test_matching_ignores_case(self):
        self.words("acme widgets\n!JANE ROE\nroe\n")
        notes = self.write("notes.md", "ACME Widgets and jane roe\n")
        self.assertEqual(self.run_main("--words", self.list, notes), (
            1,
            f"{notes}:1: ACME Widgets (word list line 1)\n"
            "check-private-words: 1 finding in 1 scanned line\n",
            ""))

    def test_bytes_that_are_not_utf8_are_replaced_and_the_line_is_scanned(self):
        self.words("Acme Widgets\n")
        notes = self.write("notes.md", b"\xff\xfe Acme Widgets\n")
        self.assertEqual(self.run_main("--words", self.list, notes), (
            1,
            f"{notes}:1: Acme Widgets (word list line 1)\n"
            "check-private-words: 1 finding in 1 scanned line\n",
            ""))

    def test_a_file_that_cannot_be_read_exits_2_with_its_path(self):
        self.words("Acme\n")
        absent = self.tmp / "absent.md"
        self.assertEqual(self.run_main("--words", self.list, absent),
                         (2, "", f"check-private-words: {absent}: cannot read: No such file or directory\n"))


class CommitMessage(Scan):
    def test_a_commit_message_is_checked_without_its_comment_lines(self):
        self.words("Acme Widgets\nJane Roe\n")
        message = self.write("COMMIT_EDITMSG", "Add the importer\n\nWritten for Acme Widgets.\n# Jane Roe reviews it\n")
        self.assertEqual(self.run_main("--message", message, "--words", self.list), (
            1,
            f"{message}:3: Acme Widgets (word list line 1)\n"
            "check-private-words: 1 finding in 3 scanned lines\n",
            ""))

    def test_the_diff_below_the_scissors_line_is_not_checked(self):
        self.words("Jane Roe\n")
        message = self.write("COMMIT_EDITMSG",
                             "Add the importer\n"
                             "# ------------------------ >8 ------------------------\n"
                             "diff --git a/notes.md b/notes.md\n"
                             "-Jane Roe left\n")
        self.assertEqual(self.run_main("--message", message, "--words", self.list),
                         (0, "check-private-words: 0 findings in 1 scanned line\n", ""))


class Config(Repo):
    def test_no_list_configured_passes_with_a_notice(self):
        self.assertEqual(self.run_main("--staged", "--root", self.repo), (0, "", NO_LIST))

    def test_a_named_list_that_does_not_exist_exits_2_with_its_path(self):
        absent = self.tmp / "absent-words"
        self.assertEqual(self.run_main("--staged", "--root", self.repo, "--words", absent), (
            2, "", f"check-private-words: {absent}: the word list that --words names does not exist\n"))
        self.git("config", "rooted.privateWords", str(absent))
        self.assertEqual(self.run_main("--staged", "--root", self.repo), (
            2, "", f"check-private-words: {absent}: the word list that git config rooted.privateWords names does not exist\n"))

    def test_the_config_key_names_the_list_and_words_overrides_it(self):
        self.words("Acme Widgets\n")
        other = self.write("other-words", "Jane Roe\n")
        self.git("config", "rooted.privateWords", str(self.list))
        self.stage("notes.md", "Acme Widgets and Jane Roe\n")
        self.assertEqual(self.run_main("--staged", "--root", self.repo), (
            1,
            "notes.md:1: Acme Widgets (word list line 1)\n"
            "check-private-words: 1 finding in 1 scanned line\n",
            ""))
        self.assertEqual(self.run_main("--staged", "--root", self.repo, "--words", other), (
            1,
            "notes.md:1: Jane Roe (word list line 1)\n"
            "check-private-words: 1 finding in 1 scanned line\n",
            ""))

    def test_a_relative_config_path_is_taken_from_the_repository_root(self):
        self.words("Acme Widgets\n")
        self.git("config", "rooted.privateWords", "../private-words")
        self.stage("notes.md", "Acme Widgets\n")
        self.assertEqual(self.run_main("--staged", "--root", self.repo), (
            1,
            "notes.md:1: Acme Widgets (word list line 1)\n"
            "check-private-words: 1 finding in 1 scanned line\n",
            ""))


if __name__ == "__main__":
    unittest.main()
