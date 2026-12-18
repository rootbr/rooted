#!/usr/bin/env python3
"""Unit tests for check-rule-index.py: each of the five id forms, the cut of a long title, fenced
blocks, range lines, duplicate keys, a stale and a missing index, --write keeping moved, the base
check against a temporary git repository, moved entries, and a root that is no git work tree.

Run:  python3 -m unittest discover -s tests -p 'test_*.py'   (from the repository root)
"""
import contextlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("check_rule_index", os.path.join(ROOT, "check-rule-index.py"))
cri = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cri)

PLUGIN = "plugins/p/"
SKILL = PLUGIN + "skills/s/"
INDEX = PLUGIN + "rule-index.json"
# git in a temporary repository reads no user or system configuration and finds no enclosing repository.
GIT_ENV = {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
           "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"}


class Tree(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        env = dict(GIT_ENV, GIT_CEILING_DIRECTORIES=os.path.dirname(self.tmp))
        patcher = mock.patch.dict(os.environ, env)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.write(SKILL + "SKILL.md", "---\nname: s\n---\n\n# S\n")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, path, text):
        full = os.path.join(self.tmp, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as handle:
            handle.write(text)

    def read_index(self):
        with open(os.path.join(self.tmp, INDEX), encoding="utf-8") as handle:
            return json.load(handle)

    def rules(self):
        rules, problems = cri.generate(self.tmp, "p")
        self.assertEqual(problems, [])
        return rules

    def run_main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cri.main(["--root", self.tmp, *argv])
        return code, out.getvalue().splitlines()

    def git(self, *args):
        subprocess.run(["git", "-C", self.tmp, *args], check=True, capture_output=True)

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "--no-verify", "-q", "-m", "c")


class IdForms(Tree):
    def test_a_bold_id_in_skill_md_and_in_a_reference(self):
        self.write(SKILL + "SKILL.md", "# S\n\n**CA-01 Name the kind of the question.** Each question…\n")
        self.write(SKILL + "references/more.md", "x\n**ABCD-123 Read the source**\n")
        self.assertEqual(self.rules(), {
            "s/CA-01": {"file": "skills/s/SKILL.md", "line": 3, "title": "Name the kind of the question"},
            "s/ABCD-123": {"file": "skills/s/references/more.md", "line": 2, "title": "Read the source"}})

    def test_a_plain_id_in_skill_md_takes_the_first_sentence_cut_at_80(self):
        long = "Word " * 30
        self.write(SKILL + "SKILL.md", f"G-01. AI-generated articles look fine. They lack sources.\n"
                                       f"G-02. Is `a. b` a question? Yes.\nG-03. {long}\n")
        self.assertEqual(self.rules(), {
            "s/G-01": {"file": "skills/s/SKILL.md", "line": 1, "title": "AI-generated articles look fine"},
            "s/G-02": {"file": "skills/s/SKILL.md", "line": 2, "title": "Is `a. b` a question?"},
            "s/G-03": {"file": "skills/s/SKILL.md", "line": 3, "title": " ".join(["Word"] * 16)}})

    def test_a_list_item_id_in_its_three_variants(self):
        self.write(SKILL + "SKILL.md", "- **DI-01 Criteria before the ideas.** Before reading, write them.\n"
                                       "- **GI-11** An example idea narrows the variety. Give none.\n")
        self.write(SKILL + "references/restart.md", "- **R-01.** Have each agent write its result first. Then report.\n"
                                                    "- **R-02 an unclosed bold is no rule\n  - **R-03.** Indented.\n")
        self.assertEqual(self.rules(), {
            "s/DI-01": {"file": "skills/s/SKILL.md", "line": 1, "title": "Criteria before the ideas"},
            "s/GI-11": {"file": "skills/s/SKILL.md", "line": 2, "title": "An example idea narrows the variety"},
            "s/R-01": {"file": "skills/s/references/restart.md", "line": 1, "title": "Have each agent write its result first"}})

    def test_a_long_title_is_cut_at_the_last_space_within_80_characters(self):
        exact = "a" * 75 + " bbbb"
        self.assertEqual(cri.cut(exact + " c"), exact)
        self.assertEqual(cri.cut("a" * 70 + " " + "b" * 20), "a" * 70)
        self.assertEqual(cri.cut("x" * 90), "x" * 80)
        self.assertEqual(cri.cut("short"), "short")
        self.write(SKILL + "SKILL.md", "- **GI-12** " + "word " * 20 + "end.\n")
        self.assertEqual(self.rules()["s/GI-12"]["title"], " ".join(["word"] * 16))

    def test_a_plain_id_in_a_reference_is_no_rule(self):
        self.write(SKILL + "references/more.md", "G-01. Not a rule here.\n")
        self.assertEqual(self.rules(), {})

    def test_a_numbered_file_gives_rule_n_and_one_id_for_each_number_of_a_range(self):
        self.write(SKILL + "references/rules.md", "# R\n\n1. First rule. More.\n3–5. A range rule.\n")
        self.write(SKILL + "references/other.md", "1. Not a rule here.\n")
        with mock.patch.object(cri, "NUMBERED", (("p", "skills/s/references/rules.md"),)):
            rules = self.rules()
        place = {"file": "skills/s/references/rules.md", "line": 4, "title": "A range rule"}
        self.assertEqual(rules, {"s/rule 1": {"file": "skills/s/references/rules.md", "line": 3, "title": "First rule"},
                                 "s/rule 3": place, "s/rule 4": place, "s/rule 5": place})

    def test_a_card_corpus_gives_the_frontmatter_rule_id_on_its_line(self):
        self.write(SKILL + "references/craft-cards-java/j-01--x.md",
                   "---\ntitle: " + "T" * 90 + "\nrule_id: JAVA-01\n---\n\n# T\n")
        self.write(SKILL + "references/notes/n.md", "---\nrule_id: N-01\n---\n")
        self.assertEqual(self.rules(), {"s/JAVA-01": {"file": "skills/s/references/craft-cards-java/j-01--x.md",
                                                      "line": 3, "title": "T" * 80}})

    def test_a_fenced_block_is_skipped(self):
        self.write(SKILL + "SKILL.md", "````md\n**CA-01 Inside.**\n```\nG-01. Still inside.\n````\n**CA-02 Outside.**\n")
        self.assertEqual(list(self.rules()), ["s/CA-02"])

    def test_a_duplicate_key_is_an_error_with_both_places(self):
        self.write(SKILL + "SKILL.md", "**CA-01 One.**\n")
        self.write(SKILL + "references/more.md", "\n**CA-01 Two.**\n")
        _, problems = cri.generate(self.tmp, "p")
        self.assertEqual(problems, [f"{SKILL}references/more.md:2: duplicate key s/CA-01, also at {SKILL}SKILL.md:1"])
        self.assertEqual(self.run_main()[0], 1)


class IndexFile(Tree):
    def test_write_creates_the_index_and_the_check_passes(self):
        self.write(SKILL + "SKILL.md", "**CA-01 One.**\n")
        self.assertEqual(self.run_main("--write"), (0, [f"{INDEX}: written, 1 rule"]))
        self.assertEqual(self.read_index(), {"moved": {}, "rules": {
            "s/CA-01": {"file": "skills/s/SKILL.md", "line": 1, "title": "One"}}})
        with open(os.path.join(self.tmp, INDEX), encoding="utf-8") as handle:
            self.assertTrue(handle.read().endswith("}\n"))
        self.assertEqual(self.run_main(), (0, []))
        self.assertEqual(self.run_main("--write"), (0, []))

    def test_a_missing_index_fails(self):
        code, out = self.run_main()
        self.assertEqual(code, 1)
        self.assertEqual(out[0], f"{INDEX}: missing")
        self.assertIn("--write", out[-1])

    def test_a_stale_index_names_each_key_and_closes_with_write(self):
        self.write(SKILL + "SKILL.md", "**CA-01 One.**\n**CA-02 Two.**\n")
        self.run_main("--write")
        self.write(SKILL + "SKILL.md", "\n**CA-01 One.**\n**CA-03 Three.**\n")
        code, out = self.run_main()
        self.assertEqual(code, 1)
        self.assertEqual([line.split(": ")[1] for line in out[:-1]], ["s/CA-01", "s/CA-02", "s/CA-03"])
        self.assertIn("the index has skills/s/SKILL.md:1", out[0])
        self.assertIn("no rule line carries it", out[1])
        self.assertIn("missing from the index", out[2])
        self.assertIn("--write", out[-1])

    def test_write_keeps_moved(self):
        self.write(SKILL + "SKILL.md", "**CA-02 Two.**\n")
        moved = {"s/CA-01": {"to": ["s/CA-02"], "release": "1.2.0", "note": "Merged into CA-02."}}
        self.write(INDEX, json.dumps({"rules": {}, "moved": moved}))
        self.assertEqual(self.run_main("--write")[0], 0)
        self.assertEqual(self.read_index()["moved"], moved)
        self.assertEqual(self.run_main(), (0, []))

    def test_a_duplicate_key_leaves_the_index_unwritten(self):
        self.write(SKILL + "SKILL.md", "**CA-01 One.**\n**CA-01 Two.**\n")
        code, out = self.run_main("--write")
        self.assertEqual(code, 1)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, INDEX)))
        self.assertIn("not written", out[-1])

    def test_a_key_in_both_rules_and_moved_fails(self):
        self.write(SKILL + "SKILL.md", "**CA-01 One.**\n")
        self.write(INDEX, json.dumps({"rules": {}, "moved": {"s/CA-01": {"to": [], "release": "1", "note": "n"}}}))
        self.run_main("--write")
        self.assertEqual(self.run_main(), (1, [f"{INDEX}: s/CA-01: stands in both rules and moved"]))

    def test_a_to_target_that_does_not_exist_fails(self):
        self.write(SKILL + "SKILL.md", "**CA-02 Two.**\n")
        self.write(INDEX, json.dumps({"rules": {}, "moved": {"s/CA-01": {"to": ["s/CA-09"], "release": "1", "note": "n"}}}))
        self.run_main("--write")
        self.assertEqual(self.run_main(),
                         (1, [f"{INDEX}: moved s/CA-01: the target s/CA-09 is no key of the rules of p"]))

    def test_an_index_that_is_no_json_cannot_be_read(self):
        self.write(INDEX, "{")
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.assertEqual(self.run_main()[0], 2)
        self.assertIn("not JSON", err.getvalue())


class BaseCheck(Tree):
    def setUp(self):
        super().setUp()
        self.git("init", "-q")

    def test_a_rule_that_left_fails_against_the_base_and_passes_once_moved_names_it(self):
        self.write(SKILL + "SKILL.md", "**CA-01 One.**\n**CA-02 Two.**\n")
        self.run_main("--write")
        self.commit()
        self.write(SKILL + "SKILL.md", "**CA-02 Two.**\n")
        self.run_main("--write")
        self.assertEqual(self.run_main(), (1, [f"{INDEX}: s/CA-01: the rule left without a line in moved"]))
        index = self.read_index()
        index["moved"] = {"s/CA-01": {"to": ["s/CA-02"], "release": "1.2.0", "note": "Merged."}}
        self.write(INDEX, json.dumps(index))
        self.assertEqual(self.run_main(), (0, []))

    def test_a_base_without_the_index_or_without_commits_skips_the_check(self):
        self.write(SKILL + "SKILL.md", "**CA-01 One.**\n")
        self.run_main("--write")
        self.assertEqual(self.run_main(), (0, []))
        self.write("README.md", "x\n")
        self.git("add", "README.md")
        self.git("commit", "--no-verify", "-q", "-m", "c")
        self.assertEqual(self.run_main(), (0, []))

    def test_base_names_another_revision_and_an_unknown_one_cannot_be_read(self):
        self.write(SKILL + "SKILL.md", "**CA-01 One.**\n")
        self.run_main("--write")
        self.commit()
        self.write(SKILL + "SKILL.md", "**CA-02 Two.**\n")
        self.run_main("--write")
        self.commit()
        self.assertEqual(self.run_main(), (0, []))
        self.assertEqual(self.run_main("--base", "HEAD~1"),
                         (1, [f"{INDEX}: s/CA-01: the rule left without a line in moved"]))
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(self.run_main("--base", "no-such-revision")[0], 2)


class NoWorkTree(Tree):
    def test_a_root_that_is_no_git_work_tree_skips_the_base_check(self):
        self.write(SKILL + "SKILL.md", "**CA-01 One.**\n")
        self.run_main("--write")
        self.assertEqual(self.run_main(), (0, []))


if __name__ == "__main__":
    unittest.main()
