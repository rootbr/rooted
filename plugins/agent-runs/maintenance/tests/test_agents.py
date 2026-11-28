"""The two brief agent definitions: one body, the frontmatter each needs, no agent type from outside."""
import os
import re
import unittest

AGENTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "agents")
PLUGIN = "agent-runs"
EFFORT = {"brief-judge": "xhigh", "brief-worker": "high"}


def parts(name):
    with open(os.path.join(AGENTS, name + ".md"), encoding="utf-8") as f:
        text = f.read()
    match = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not match:
        raise AssertionError(f"{name}.md: no frontmatter block")
    return match.group(1), match.group(2)


def field(frontmatter, key):
    match = re.search(rf"^{key}: *(.+)$", frontmatter, re.M)
    return match.group(1).strip() if match else None


class BriefAgents(unittest.TestCase):
    def test_the_directory_holds_the_two_definitions(self):
        names = sorted(n[:-3] for n in os.listdir(AGENTS) if n.endswith(".md"))
        self.assertEqual(names, sorted(EFFORT))

    def test_the_bodies_are_one_text_below_the_title(self):
        bodies = {}
        for name in EFFORT:
            _, body = parts(name)
            title, _, rest = body.lstrip("\n").partition("\n")
            self.assertTrue(title.startswith("# "), f"{name}: the body opens with its title")
            bodies[name] = rest
        self.assertEqual(bodies["brief-judge"], bodies["brief-worker"])

    def test_the_frontmatter_carries_what_a_brief_agent_needs(self):
        for name, effort in EFFORT.items():
            frontmatter, _ = parts(name)
            self.assertEqual(field(frontmatter, "name"), name)
            self.assertEqual(field(frontmatter, "model"), "opus")
            self.assertEqual(field(frontmatter, "effort"), effort)
            self.assertEqual(field(frontmatter, "omitClaudeMd"), "true")
            self.assertEqual(field(frontmatter, "maxTurns"), "80")

    def test_every_agent_type_a_definition_prints_is_its_own(self):
        for name in EFFORT:
            frontmatter, body = parts(name)
            printed = re.findall(r"agentType: '([^']+)'", frontmatter + body)
            self.assertEqual(printed, [f"{PLUGIN}:{name}"])


if __name__ == "__main__":
    unittest.main()
