"""static-audit.py: the frontmatter scalars it reads, and the platform limits of R-01 and R-02 counted on their values."""
from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("static_audit", SKILL / "scripts" / "static-audit.py")
sa = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sa)


def skill(description_field: str) -> str:
    return f"---\nname: a-skill\n{description_field}\n---\n\n# A skill\n"


def words(length: int, width: int = 90) -> list[str]:
    """Lines of text whose folded value, joined by single spaces, is `length` characters long."""
    text = ("word " * length)[:length - 1] + "x"
    lines = []
    while text:
        cut = text.rfind(" ", 0, width) if len(text) > width else len(text)
        lines.append(text[:cut])
        text = text[cut + 1:]
    return lines


def rules(text: str) -> list[str]:
    return [found["rule_id"] for found in sa.scan_markdown(text, "skill")]


class ScalarValue(unittest.TestCase):
    def test_a_plain_scalar_on_one_line_is_its_text(self):
        self.assertEqual(sa.scalar_value("Shapes a report."), "Shapes a report.")

    def test_a_plain_scalar_over_several_lines_folds_each_break_to_a_space(self):
        self.assertEqual(sa.scalar_value("Shapes a report\n  for its reader.\n  Use when asked."),
                         "Shapes a report for its reader. Use when asked.")

    def test_a_plain_scalar_that_starts_on_the_next_line_has_no_leading_break(self):
        self.assertEqual(sa.scalar_value("\n  Shapes a report\n  for its reader."), "Shapes a report for its reader.")

    def test_a_double_quoted_scalar_loses_its_quotes_and_resolves_its_escapes(self):
        self.assertEqual(sa.scalar_value('"Say \\"go\\" and a tab\\there."'), 'Say "go" and a tab\there.')

    def test_a_single_quoted_scalar_loses_its_quotes_and_reads_a_doubled_quote_as_one(self):
        self.assertEqual(sa.scalar_value("'The reader''s question.'"), "The reader's question.")

    def test_a_folded_block_with_strip_chomping_has_no_header_indent_or_final_break(self):
        self.assertEqual(sa.scalar_value(">-\n  Shapes a report\n  for its reader."), "Shapes a report for its reader.")

    def test_a_folded_block_with_clip_chomping_ends_in_one_line_break(self):
        self.assertEqual(sa.scalar_value(">\n  Shapes a report\n  for its reader.\n\n"), "Shapes a report for its reader.\n")

    def test_a_folded_block_with_keep_chomping_keeps_its_trailing_empty_line(self):
        text = "---\nname: a-skill\ndescription: >+\n  Shapes a report.\n\nlicense: MIT\n---\nBody.\n"
        self.assertEqual(sa.frontmatter(text)["description"], "Shapes a report.\n\n")

    def test_a_folded_block_reads_an_empty_line_as_a_line_break(self):
        self.assertEqual(sa.scalar_value(">-\n  First paragraph\n  goes on.\n\n  Second paragraph."),
                         "First paragraph goes on.\nSecond paragraph.")

    def test_a_folded_block_keeps_the_breaks_around_a_deeper_indented_line(self):
        self.assertEqual(sa.scalar_value(">-\n  Text\n    indented\n  text."), "Text\n  indented\ntext.")

    def test_a_literal_block_keeps_its_line_breaks(self):
        self.assertEqual(sa.scalar_value("|-\n  First line.\n  Second line."), "First line.\nSecond line.")

    def test_an_indentation_indicator_fixes_the_indent_of_a_block(self):
        self.assertEqual(sa.scalar_value("|2-\n    deeper\n  base"), "  deeper\nbase")


class Frontmatter(unittest.TestCase):
    def test_the_fields_are_read_as_values_and_a_later_key_ends_a_block(self):
        text = "---\nname: a-skill\ndescription: >-\n  Shapes a report\n  for its reader.\nlicense: MIT\n---\nBody.\n"
        self.assertEqual(sa.frontmatter(text), {"name": "a-skill", "description": "Shapes a report for its reader."})

    def test_a_file_without_frontmatter_has_no_fields(self):
        self.assertEqual(sa.frontmatter("# A document\n"), {})


class DescriptionLimit(unittest.TestCase):
    def test_a_folded_block_of_1024_characters_is_within_the_limit(self):
        lines = words(1024)
        self.assertEqual(len(" ".join(lines)), 1024)
        self.assertGreater(len(">-\n" + "\n".join("  " + line for line in lines)), 1024)
        self.assertNotIn("R-02", rules(skill("description: >-\n" + "\n".join("  " + line for line in lines))))

    def test_a_folded_block_of_1025_characters_is_over_the_limit_and_counted_as_its_value(self):
        lines = words(1025)
        found = [p for p in sa.scan_markdown(skill("description: >-\n" + "\n".join("  " + line for line in lines)), "skill")
                 if p["rule_id"] == "R-02"]
        self.assertEqual(len(found), 1)
        self.assertIn("1025 chars > 1024", found[0]["justification"])

    def test_a_quoted_description_is_counted_without_its_quotes(self):
        self.assertNotIn("R-02", rules(skill('description: "' + " ".join(words(1024)) + '"')))
        self.assertIn("R-02", rules(skill('description: "' + " ".join(words(1025)) + '"')))

    def test_the_patch_quotes_the_first_line_of_a_block_as_the_file_writes_it(self):
        lines = ["Short first line", *words(1040)]
        text = skill("description: >-\n" + "\n".join("  " + line for line in lines))
        found = [p for p in sa.scan_markdown(text, "skill") if p["rule_id"] == "R-02"]
        self.assertEqual(found[0]["current"], "Short first line")
        self.assertIn(found[0]["current"], text)

    def test_a_description_key_without_a_value_is_empty(self):
        found = [p for p in sa.scan_markdown(skill("description:"), "skill") if p["rule_id"] == "R-02"]
        self.assertIn("empty", found[0]["justification"])

    def test_an_xml_tag_in_a_folded_description_is_found(self):
        found = [p for p in sa.scan_markdown(skill("description: >-\n  Shapes a report\n  with <b>tags</b>."), "skill")
                 if p["rule_id"] == "R-02"]
        self.assertIn("XML tag", found[0]["justification"])


class NameLimit(unittest.TestCase):
    def test_a_quoted_name_is_checked_as_its_value(self):
        self.assertNotIn("R-01", rules("---\nname: 'a-skill'\ndescription: Shapes a report.\n---\nBody.\n"))


if __name__ == "__main__":
    unittest.main()
