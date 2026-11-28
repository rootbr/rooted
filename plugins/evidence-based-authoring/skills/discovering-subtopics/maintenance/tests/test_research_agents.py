"""The two research-stage agent definitions: one body, the frontmatter each needs, the stages each runs."""
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
AGENTS = os.path.join(PLUGIN_DIR, "agents")
SKILLS = os.path.join(PLUGIN_DIR, "skills")
PLUGIN = "evidence-based-authoring"

FILE_TOOLS = "Read, Grep, Glob, Write"
DEFINITIONS = {
    "research-stage": {"tools": FILE_TOOLS, "maxTurns": "80"},
    "research-stage-web": {"tools": FILE_TOOLS + ", WebSearch, WebFetch", "maxTurns": "150"},
}
PRINTING_FILES = (
    "discovering-subtopics/SKILL.md",
    "discovering-subtopics/references/checkpointing-protocol.md",
    "appraising-research/SKILL.md",
    "appraising-research/references/checkpointing-protocol.md",
)
QUALIFIED = re.compile(rf"{PLUGIN}:research-stage[\w-]*")

WEB, FILES = "research-stage-web", "research-stage"
# The first cell of each row of the methods table and the type that stage runs on.
DISCOVERING_TABLE = {**{str(n): WEB for n in range(1, 10)}, "10": FILES, "—": FILES}
APPRAISING_TABLE = {"c01": FILES, "c02": WEB, "c03": FILES, "c04": WEB, "c05": WEB, "c06": WEB, "c07": FILES}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def parts(name):
    text = read(os.path.join(AGENTS, name + ".md"))
    match = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not match:
        raise AssertionError(f"{name}.md: no frontmatter block")
    return match.group(1), match.group(2)


def field(frontmatter, key):
    match = re.search(rf"^{key}: *(.+)$", frontmatter, re.M)
    return match.group(1).strip() if match else None


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def agent_type_column(skill):
    """{first cell of a row: type name} of the table whose header has an `Agent type` column."""
    found = {}
    column = None
    for line in read(os.path.join(SKILLS, skill, "SKILL.md")).splitlines():
        if not line.startswith("|"):
            column = None
            continue
        row = cells(line)
        if column is None:
            if "Agent type" in row:
                column = row.index("Agent type")
            continue
        if set(line) <= set("|-: "):
            continue
        typed = re.fullmatch(rf"`{PLUGIN}:(research-stage[\w-]*)`", row[column])
        found[row[0].split()[0]] = typed.group(1) if typed else row[column]
    return found


class ResearchAgents(unittest.TestCase):
    def test_the_bodies_are_one_text_below_the_title(self):
        bodies = {}
        for name in DEFINITIONS:
            _, body = parts(name)
            title, _, rest = body.lstrip("\n").partition("\n")
            self.assertTrue(title.startswith("# "), f"{name}: the body opens with its title")
            bodies[name] = rest
        self.assertEqual(bodies["research-stage"], bodies["research-stage-web"])

    def test_the_frontmatter_carries_what_a_research_stage_needs(self):
        for name, expected in DEFINITIONS.items():
            frontmatter, _ = parts(name)
            self.assertEqual(field(frontmatter, "name"), name)
            self.assertEqual(field(frontmatter, "model"), "opus")
            self.assertEqual(field(frontmatter, "effort"), "xhigh")
            self.assertEqual(field(frontmatter, "omitClaudeMd"), "true")
            self.assertEqual(field(frontmatter, "maxTurns"), expected["maxTurns"])
            self.assertEqual(field(frontmatter, "tools"), expected["tools"])

    def test_every_printed_type_is_one_of_the_two(self):
        allowed = {f"{PLUGIN}:{name}" for name in DEFINITIONS}
        for relative in PRINTING_FILES:
            printed = set(QUALIFIED.findall(read(os.path.join(SKILLS, relative))))
            self.assertTrue(printed, f"{relative}: names no research-stage type")
            self.assertLessEqual(printed, allowed, relative)

    def test_discovering_subtopics_assigns_each_stage_its_type(self):
        self.assertEqual(agent_type_column("discovering-subtopics"), DISCOVERING_TABLE)

    def test_appraising_research_assigns_each_method_its_type(self):
        self.assertEqual(agent_type_column("appraising-research"), APPRAISING_TABLE)


if __name__ == "__main__":
    unittest.main()
