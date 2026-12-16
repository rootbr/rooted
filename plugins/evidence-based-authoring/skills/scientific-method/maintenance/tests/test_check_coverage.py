"""check_coverage.py: the sentences of a skill's run-set files that no line of the skill's maps quotes."""
from __future__ import annotations

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SKILL = Path(__file__).resolve().parents[2]
SCRIPT = SKILL / "scripts" / "check_coverage.py"
sys.path.insert(0, str(SCRIPT.parent))
import check_coverage as cc  # noqa: E402

SKILL_DIR = "plugins/demo/skills/alpha"
SKILL_MD = f"{SKILL_DIR}/SKILL.md"
MAP = f"{SKILL_DIR}/maintenance/rules-provenance.md"
HYPOTHESES = f"{SKILL_DIR}/maintenance/pending-evidence.md"
QUOTED = "A report opens with its answer and the reason behind it."
UNQUOTED = "Every chart carries a caption that names its one finding."
MAP_LINE = "- **R-1** · a report opens with its answer, from the owner's word · kind: decision"


def setUpModule():
    """Git in this module reads no configuration of the user or the system, and HOME is a temporary directory."""
    home = tempfile.TemporaryDirectory(prefix="check-coverage-home-")
    unittest.addModuleCleanup(home.cleanup)
    environment = mock.patch.dict(os.environ, {
        "HOME": home.name, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_TERMINAL_PROMPT": "0",
    })
    environment.start()
    unittest.addModuleCleanup(environment.stop)


class Root(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "repo"
        self.root.mkdir()
        self.write(MAP, "# Map\n", MAP_LINE)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel: str, *lines: str) -> str:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(line + "\n" for line in lines), encoding="utf-8")
        return rel

    def run_main(self, *args: str) -> tuple[int, list[str], str]:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = cc.main(["--root", str(self.root), *args])
            except SystemExit as usage:
                code = usage.code
        return code, out.getvalue().splitlines(), err.getvalue()

    def uncovered(self, *args: str) -> list[str]:
        """The UNCOVERED lines of one run, held to the count line and the exit status."""
        code, lines, err = self.run_main(*args)
        self.assertNotEqual(code, 2, err)
        found = [line for line in lines if ": UNCOVERED " in line]
        self.assertRegex(lines[-1], rf"^{len(found)} of \d+ sentences uncovered$")
        self.assertEqual(code, 1 if found and "--all" not in args else 0)
        return found

    def check_file(self, *lines: str) -> list[str]:
        """The UNCOVERED lines of SKILL.md holding the lines, every line checked."""
        self.write(SKILL_MD, *lines)
        return self.uncovered(str(self.root / SKILL_MD))


class Sentences(Root):
    def test_a_covered_sentence_passes(self):
        self.assertEqual(self.check_file(QUOTED), [])

    def test_an_uncovered_sentence_fails_with_its_line(self):
        self.assertEqual(self.check_file("# Alpha", "", QUOTED, UNQUOTED),
                         [f'{SKILL_MD}:4: UNCOVERED "{UNQUOTED}"'])

    def test_each_sentence_of_a_line_is_checked_on_its_own(self):
        self.assertEqual(self.check_file(f"{QUOTED} {UNQUOTED}"), [f'{SKILL_MD}:1: UNCOVERED "{UNQUOTED}"'])

    def test_a_sentence_of_four_words_is_skipped(self):
        self.assertEqual(self.check_file("Charts carry one finding.", "- `Charts` carry **one** finding."), [])

    def test_a_fenced_line_a_heading_and_a_comment_are_skipped(self):
        self.assertEqual(self.check_file("## Every chart carries a caption that names its finding", "```text", UNQUOTED,
                                         "```", "~~~", "```", UNQUOTED, "~~~", "<!--", UNQUOTED, "-->",
                                         f"<!-- {UNQUOTED} --> {QUOTED}"), [])

    def test_a_table_row_is_checked_cell_by_cell(self):
        found = self.check_file("| Rule | Basis |", "|--|--|", f"| {UNQUOTED} | {QUOTED} |")
        self.assertEqual(found, [f'{SKILL_MD}:3: UNCOVERED "{UNQUOTED}"'])

    def test_markers_emphasis_code_spans_and_links_are_stripped(self):
        self.assertEqual(self.check_file("1. A **report** opens with `its answer` and [the reason](x.md) behind it."), [])

    def test_words_are_compared_normalised(self):
        self.write(MAP, "- **R-1** · *the* owner’s check RUNS (before) each-commit.")
        self.assertEqual(self.check_file("The Owner's `check`  runs before -each-commit, always."), [])

    def test_a_wrapped_sentence_is_read_whole(self):
        head, tail = "A report opens with", "its answer and the reason behind it."
        self.assertEqual(self.check_file(head, tail), [])
        self.assertEqual(self.check_file(head, "", tail), [f'{SKILL_MD}:3: UNCOVERED "{tail}"'])

    def test_a_wrapped_sentence_is_reported_at_its_first_line(self):
        self.assertEqual(self.check_file(QUOTED, "Every chart carries a caption", "> that names its one finding."),
                         [f'{SKILL_MD}:2: UNCOVERED "{UNQUOTED}"'])

    def test_list_items_and_front_matter_fields_are_not_joined(self):
        self.write(MAP, "- **R-1** · names alpha description a report opens")
        self.assertEqual(len(self.check_file("---", "name: alpha", "description: A report opens with its answer.", "---")), 1)
        self.assertEqual(len(self.check_file("- one two three names alpha", "- description a report opens here")), 2)
        self.assertEqual(self.check_file("- one two three names alpha", "  description a report opens here"), [])

    def test_a_thematic_break_ends_a_paragraph(self):
        self.assertEqual(self.check_file("A report opens with", "***", "its answer and the reason behind it."),
                         [f'{SKILL_MD}:3: UNCOVERED "its answer and the reason behind it."'])

    def test_a_link_wrapped_across_lines_is_reduced_to_its_text(self):
        self.write(MAP, "- **R-1** · that names its one finding")
        self.assertEqual(self.check_file("Every chart carries [a caption", "that names](notes/x.md) its one finding."), [])

    def test_a_long_sentence_is_shown_up_to_25_words(self):
        long = " ".join(f"word{i}" for i in range(30)) + "."
        self.assertEqual(self.check_file(long),
                         [f'{SKILL_MD}:1: UNCOVERED "{" ".join(f"word{i}" for i in range(25))}..."'])


class Maps(Root):
    def test_a_list_of_hypotheses_covers_its_skill(self):
        self.write(HYPOTHESES, f"- **H-1** · {UNQUOTED}")
        self.assertEqual(self.check_file(UNQUOTED), [])

    def test_a_map_of_another_skill_covers_nothing(self):
        self.write("plugins/demo/skills/beta/maintenance/rules-provenance.md", f"- **B-1** · {UNQUOTED}")
        self.assertEqual(len(self.check_file(UNQUOTED)), 1)

    def test_five_words_split_across_two_map_lines_cover_nothing(self):
        self.write(MAP, "- **R-1** · every chart carries", "a caption that names")
        self.assertEqual(len(self.check_file(UNQUOTED)), 1)

    def test_a_plugin_level_agent_file_finds_its_plugin_maps(self):
        agent = self.write("plugins/demo/agents/reader.md", "---", "name: reader", "---", QUOTED, UNQUOTED)
        self.write("plugins/demo/skills/beta/maintenance/pending-evidence.md", "- **H-1** · " + UNQUOTED)
        self.write("plugins/other/skills/gamma/maintenance/rules-provenance.md", "- **G-1** · " + QUOTED)
        self.assertEqual(self.uncovered(str(self.root / agent)), [])
        self.write("plugins/other/agents/reader.md", QUOTED, UNQUOTED)
        self.assertEqual(self.uncovered(str(self.root / "plugins/other/agents/reader.md")),
                         [f'plugins/other/agents/reader.md:2: UNCOVERED "{UNQUOTED}"'])


class SyncPairs(Root):
    """A copy that check-skill-layout.py lists second in a SYNC_PAIRS entry is covered by its canonical skill's maps."""

    CANONICAL = f"{SKILL_DIR}/references/spec.md"
    COPY = "plugins/demo/skills/beta/references/spec.md"

    def setUp(self):
        super().setUp()
        self.write("plugins/demo/skills/beta/maintenance/rules-provenance.md", "# Map")
        self.write(self.CANONICAL, QUOTED)
        self.write(self.COPY, QUOTED)

    def layout(self, *lines: str) -> None:
        self.write(cc.LAYOUT_SCRIPT, *lines)

    def pairs(self) -> None:
        self.layout('"""The layout check."""', "import os", "", "SYNC_PAIRS = (",
                    f'    ("{self.CANONICAL}",', f'     "{self.COPY}"),', ")")

    def test_a_copy_is_covered_by_the_canonical_skills_map(self):
        self.pairs()
        self.assertEqual(self.uncovered(str(self.root / self.COPY)), [])

    def test_the_same_sentence_in_a_file_that_is_no_copy_fails(self):
        self.pairs()
        other = self.write("plugins/demo/skills/beta/references/other.md", QUOTED)
        self.assertEqual(self.uncovered(str(self.root / other)), [f'{other}:1: UNCOVERED "{QUOTED}"'])

    def test_the_canonical_skill_is_not_covered_by_the_copys_map(self):
        self.pairs()
        self.write(self.CANONICAL, UNQUOTED)
        self.write("plugins/demo/skills/beta/maintenance/rules-provenance.md", f"- **B-1** · {UNQUOTED}")
        self.assertEqual(len(self.uncovered(str(self.root / self.CANONICAL))), 1)

    def test_an_unparsable_or_missing_list_leaves_the_check_as_it_is(self):
        expected = [f'{self.COPY}:1: UNCOVERED "{QUOTED}"']
        self.assertEqual(self.uncovered(str(self.root / self.COPY)), expected)
        for source in (("SYNC_PAIRS = (",), ("OTHER = ()",), ("SYNC_PAIRS = tuple(os.environ)",),
                       (f'SYNC_PAIRS = (("{self.CANONICAL}",),)',), (f'SYNC_PAIRS = "{self.COPY}"',)):
            with self.subTest(source):
                self.layout(*source)
                self.assertEqual(self.uncovered(str(self.root / self.COPY)), expected)
        (self.root / cc.LAYOUT_SCRIPT).write_bytes(b"\xff SYNC_PAIRS = ()\n")
        self.assertEqual(self.uncovered(str(self.root / self.COPY)), expected)


class Modes(Root):
    def test_all_lists_and_counts_every_run_set_file_and_exits_0(self):
        self.write(SKILL_MD, QUOTED, UNQUOTED)
        self.write(f"{SKILL_DIR}/references/deep/part.md", UNQUOTED)
        self.write(f"{SKILL_DIR}/agents/helper.md", QUOTED)
        self.write("plugins/demo/agents/reader.md", UNQUOTED)
        for passed_over in (f"{SKILL_DIR}/README.md", f"{SKILL_DIR}/evals/case.md", f"{SKILL_DIR}/assets/a.md",
                            f"{SKILL_DIR}/scripts/notes.md", f"{SKILL_DIR}/references/table.txt", "README.md"):
            self.write(passed_over, UNQUOTED)
        code, lines, err = self.run_main("--all")
        self.assertEqual(code, 0, err)
        self.assertEqual(lines, [
            f'plugins/demo/agents/reader.md:1: UNCOVERED "{UNQUOTED}"',
            f'{SKILL_MD}:2: UNCOVERED "{UNQUOTED}"',
            f'{SKILL_DIR}/references/deep/part.md:1: UNCOVERED "{UNQUOTED}"',
            "plugins/demo/agents: 1 of 1 sentences uncovered",
            f"{SKILL_DIR}: 2 of 4 sentences uncovered",
            "3 of 5 sentences uncovered",
        ])

    def test_all_takes_named_files(self):
        self.write(SKILL_MD, UNQUOTED)
        self.write("plugins/demo/agents/reader.md", UNQUOTED)
        code, lines, _ = self.run_main("--all", str(self.root / SKILL_MD))
        self.assertEqual((code, lines[-2:]), (0, [f"{SKILL_DIR}: 1 of 1 sentences uncovered", "1 of 1 sentences uncovered"]))

    def test_usage_errors_exit_2(self):
        self.write(SKILL_MD, QUOTED)
        self.write(f"{SKILL_DIR}/maintenance/notes.md", QUOTED)
        for args in ((), ("--staged", str(self.root / SKILL_MD)), ("--staged", "--changed"),
                     (str(self.root / f"{SKILL_DIR}/maintenance/notes.md"),)):
            with self.subTest(args):
                self.assertEqual(self.run_main(*args)[0], 2)

    def test_a_missing_file_and_a_non_utf8_file_exit_2(self):
        self.assertEqual(self.run_main(str(self.root / SKILL_MD))[0], 2)
        (self.root / SKILL_MD).write_bytes(b"\xff the rule\n")
        self.assertEqual(self.run_main(str(self.root / SKILL_MD))[0], 2)

    def test_output_and_exit_under_python_isolated(self):
        self.write(SKILL_MD, UNQUOTED)
        run = subprocess.run([sys.executable, "-I", str(SCRIPT), "--root", str(self.root), str(self.root / SKILL_MD)],
                             capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(run.returncode, 1, run.stderr)
        self.assertEqual(run.stdout.splitlines(), [f'{SKILL_MD}:1: UNCOVERED "{UNQUOTED}"', "1 of 1 sentences uncovered"])


class GitModes(Root):
    def setUp(self):
        super().setUp()
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.write(SKILL_MD, "# Alpha", "", "An old sentence that no line of the map quotes.")
        self.commit("base")

    def git(self, *args: str) -> str:
        run = subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        return run.stdout

    def commit(self, message: str) -> None:
        self.git("add", "-A")
        self.git("-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty", "-m", message)

    def test_a_planted_unquoted_sentence_in_a_staged_change_fails(self):
        self.write(SKILL_MD, "# Alpha", "", "An old sentence that no line of the map quotes.", UNQUOTED)
        self.git("add", "-A")
        self.assertEqual(self.uncovered("--staged"), [f'{SKILL_MD}:4: UNCOVERED "{UNQUOTED}"'])

    def test_unchanged_lines_pass_and_a_quoted_addition_passes(self):
        self.write(SKILL_MD, "# Alpha", "", "An old sentence that no line of the map quotes.", QUOTED)
        self.git("add", "-A")
        self.assertEqual(self.uncovered("--staged"), [])

    def test_staged_reads_the_index_and_its_maps(self):
        self.write(SKILL_MD, "# Alpha", "", "An old sentence that no line of the map quotes.", UNQUOTED)
        self.git("add", "-A")
        self.write(MAP, MAP_LINE, f"- **R-2** · {UNQUOTED}")
        self.assertEqual(len(self.uncovered("--staged")), 1)
        self.assertEqual(self.uncovered("--changed"), [])
        self.git("add", "-A")
        self.assertEqual(self.uncovered("--staged"), [])

    def test_changed_reads_the_working_tree_and_untracked_files(self):
        self.write(f"{SKILL_DIR}/references/new.md", UNQUOTED)
        self.write(f"{SKILL_DIR}/maintenance/notes.md", UNQUOTED)
        self.assertEqual(self.uncovered("--staged"), [])
        self.assertEqual(self.uncovered("--changed"), [f'{SKILL_DIR}/references/new.md:1: UNCOVERED "{UNQUOTED}"'])

    def test_an_edited_line_is_checked_whole(self):
        self.write(SKILL_MD, "# Alpha", "", "An old sentence that no line of the map quotes, edited.")
        self.git("add", "-A")
        self.assertEqual(len(self.uncovered("--staged")), 1)

    def test_a_changed_line_of_a_wrapped_sentence_checks_the_sentence_whole(self):
        self.write(SKILL_MD, "# Alpha", "", "An old sentence that no line", "of the map quotes, edited.")
        self.git("add", "-A")
        self.assertEqual(self.uncovered("--staged"),
                         [f'{SKILL_MD}:3: UNCOVERED "An old sentence that no line of the map quotes, edited."'])

    def test_an_unchanged_sentence_on_a_changed_line_is_skipped(self):
        self.write(SKILL_MD, "# Alpha", "", f"An old sentence that no line of the map quotes. {QUOTED}")
        self.assertEqual(self.uncovered("--changed"), [])

    def test_a_changed_sentence_on_the_same_line_still_fails(self):
        self.write(SKILL_MD, "# Alpha", "", f"An old sentence that no line of the map quotes. {UNQUOTED}")
        self.assertEqual(self.uncovered("--changed"), [f'{SKILL_MD}:3: UNCOVERED "{UNQUOTED}"'])

    def test_all_lists_the_unchanged_sentence(self):
        self.write(SKILL_MD, "# Alpha", "", f"An old sentence that no line of the map quotes. {UNQUOTED}")
        self.assertEqual(self.uncovered("--all"), [
            f'{SKILL_MD}:3: UNCOVERED "An old sentence that no line of the map quotes."',
            f'{SKILL_MD}:3: UNCOVERED "{UNQUOTED}"',
        ])

    def test_a_rewrapped_sentence_passes(self):
        self.write(SKILL_MD, "# Alpha", "", "An old sentence that no line", "of the map quotes.")
        self.assertEqual(self.uncovered("--changed"), [])

    def test_a_renamed_file_is_compared_with_its_text_under_the_earlier_name(self):
        (self.root / SKILL_DIR / "references").mkdir()
        self.git("mv", SKILL_MD, f"{SKILL_DIR}/references/moved.md")
        self.assertEqual(self.uncovered("--staged"), [])

    def test_a_deleted_file_passes(self):
        self.git("rm", "-q", SKILL_MD)
        self.assertEqual(self.uncovered("--staged"), [])

    def test_a_repository_without_head_exits_2(self):
        self.git("update-ref", "-d", "HEAD")
        code, lines, err = self.run_main("--staged")
        self.assertEqual((code, lines), (2, []))
        self.assertIn("failed", err)


SPELLING = ('"""The spelling check."""', "",
            "WORD_FAMILIES = (",
            '    ("behaviour", "behavior", "- s al"),',
            '    ("judgement", "judgment", "- s"),',
            ")")
# A British form stands in a literal of its own: a string without white space is an identifier to the
# repository's spelling check, which would otherwise respell these cases.
BEHAVIOUR, JUDGEMENT = "behaviour", "judgement"
OLD_BRITISH = f"The cache keeps the {BEHAVIOUR} of every {JUDGEMENT} it made."


class Respelling(Root):
    """A sentence that differs from one HEAD holds only by British forms in their American form is no added sentence."""

    git = GitModes.git
    commit = GitModes.commit

    def setUp(self):
        super().setUp()
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.spelling(*SPELLING)
        self.write(SKILL_MD, "# Alpha", "", OLD_BRITISH)
        self.commit("an old sentence with British forms")

    def spelling(self, *lines: str) -> None:
        self.write("check-spelling.py", *lines)

    def staged(self, *lines: str) -> list[str]:
        self.write(SKILL_MD, "# Alpha", "", *lines)
        self.git("add", "-A")
        return self.uncovered("--staged")

    def test_a_respelled_sentence_passes(self):
        self.assertEqual(self.staged(OLD_BRITISH.replace("behaviour", "behavior").replace("judgement", "judgment")), [])

    def test_a_form_respells_in_any_case_and_inside_a_hyphenated_word(self):
        self.write(SKILL_MD, "# Alpha", "", f"{BEHAVIOUR.capitalize()}-driven tests keep the {BEHAVIOUR.upper()} of every {JUDGEMENT}.")
        self.commit("cases")
        self.assertEqual(self.staged("Behavior-driven tests keep the BEHAVIOR of every judgment."), [])

    def test_a_respelling_beside_another_edit_fails(self):
        edited = OLD_BRITISH.replace("behaviour", "behavior").replace("made", "makes")
        self.assertEqual(self.staged(edited), [f'{SKILL_MD}:3: UNCOVERED "{edited}"'])

    def test_a_map_line_that_quotes_the_british_form_covers_the_american_one(self):
        self.write(MAP, MAP_LINE, '- **R-2** · "the behaviour of every judgement" · kind: decision')
        self.commit("a map quoting the British form")
        added = "A new rule keeps the behavior of every judgment apart."
        self.assertEqual(self.staged(OLD_BRITISH, added), [])
        self.assertEqual(self.uncovered(str(self.root / SKILL_MD)), [])

    def test_a_pair_the_commit_adds_is_not_used(self):
        self.spelling(*SPELLING[:-1], '    ("cache", "store", "-"),', ")")
        respelled = OLD_BRITISH.replace("cache", "store")
        self.assertEqual(self.staged(respelled), [f'{SKILL_MD}:3: UNCOVERED "{respelled}"'])

    def test_without_a_readable_list_at_head_a_respelling_is_an_added_sentence(self):
        american = OLD_BRITISH.replace("behaviour", "behavior")
        for name, source in (("no script", None), ("no list", ("OTHER = ()",)), ("not a literal", ("WORD_FAMILIES = tuple()",)),
                             ("not three strings", ('WORD_FAMILIES = (("behaviour", "behavior"),)',)),
                             ("no Python", ("WORD_FAMILIES = (",))):
            with self.subTest(name):
                if source is None:
                    (self.root / "check-spelling.py").unlink(missing_ok=True)
                else:
                    self.spelling(*source)
                self.write(SKILL_MD, "# Alpha", "", OLD_BRITISH)
                self.commit(name)
                self.assertEqual(self.staged(american), [f'{SKILL_MD}:3: UNCOVERED "{american}"'])


if __name__ == "__main__":
    unittest.main()
