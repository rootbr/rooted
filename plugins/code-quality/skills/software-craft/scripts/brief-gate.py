#!/usr/bin/env python3
"""Check the shape of a design brief (craft/design.md) before the operator confirms it.

The brief's contract is SKILL.md §Phase 3: seven `##` sections in a fixed order, every one
present and non-empty (an empty one says "none"); `## Design` anchors at least one module or
type by `path:Symbol` and ends with `### Decisions`, whose numbered items each carry
`chosen:` and `alternative:`; `## Steps` holds numbered steps that each name a step kind
and a file; `## Failure paths` holds one line per path; `## Tests` entries name a test
location and carry `guards:`, `catches:` and `size:`, the size `small` or `larger` followed by
its reason; `## Task` names the write zone as a path; `## Stack` reads its facts from named
files.

Where the solution names three components or more — distinct `path:Symbol` anchors, the
symbol cut at its first `#` or `.` — `## Design` opens with `### Data flow`: a fence of
edges, one per line, `<path:Symbol> --> <path:Symbol> : <what flows>`, then a `Drawn from:`
line and a `Leaves out:` line. The gate parses the edges and reports a line that is not an
edge, each component of the solution that stands in no edge and that `Leaves out:` does not
name, each node the prose of `## Design` does not name, and each cycle no item of
`### Decisions` names by all of its nodes. A `### Data flow` written below the threshold is
checked the same way.

Usage:  python3 brief-gate.py <path to design.md> [--json]
Reads the brief; writes nothing; no network; standard library only.
Exit status 0 when the brief has the shape, 1 with one line per defect, 2 when the file
cannot be read.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import STEPS  # noqa: E402

SECTIONS = ("Task", "Stack", "Design", "Failure paths", "Tests", "Steps", "Out of scope")
STEP_KINDS = ("implement", "handle-errors", "test", "refactor", "document")
assert set(STEP_KINDS) < set(STEPS)
DECISIONS = "Decisions"
EMPTY = "none"

H2 = re.compile(r"^##\s+(.+?)\s*$")
H3 = re.compile(r"^###\s+(.+?)\s*$")
FENCE = re.compile(r"^\s*(?:`{3,}|~{3,})")
ITEM = re.compile(r"^\s*(?:[-*]|\d+[.)])\s+(.*)$")
NUMBERED = re.compile(r"^\s*\d+[.)]\s+")
EXTENSIONS = ("py", "java", "kt", "ts", "tsx", "js", "jsx", "mjs", "go", "rs", "rb", "php", "cs", "c", "h",
              "cpp", "hpp", "swift", "scala", "sql", "sh", "md", "toml", "yaml", "yml", "json", "xml",
              "gradle", "kts", "cfg", "ini", "txt", "lock", "properties", "proto", "html", "css")
PATH = re.compile(r"(?<![\w.])(?:[\w.-]+/)+[\w.-]*|(?<![\w.])[\w-]+\.(?:%s)\b" % "|".join(EXTENSIONS))
ANCHOR = re.compile(r"`(?:[\w.-]+/)*[\w.-]+\.\w+:[A-Za-z_][\w#.$]*`")
NODE = r"(?:[\w.-]+/)*[\w.-]+\.\w+:[A-Za-z_][\w#.$]*"
EDGE = re.compile(r"^\s*(%s)\s*-->\s*(%s)\s*:\s*\S" % (NODE, NODE))
DATA_FLOW = "Data flow"
COMPONENTS_FOR_A_FLOW = 3
DRAWN_FROM = re.compile(r"^\s*(?:[-*]\s+)?Drawn from:", re.I)
LEAVES_OUT = re.compile(r"^\s*(?:[-*]\s+)?Leaves out:\s*(.*)$", re.I)
KIND = re.compile(r"(?<![\w-])(?:%s)(?![\w-])" % "|".join(re.escape(k) for k in STEP_KINDS))
CHOSEN = re.compile(r"\bchosen:", re.I)
ALTERNATIVE = re.compile(r"\balternative:", re.I)
TEST_FIELDS = tuple((name, re.compile(r"\b%s\s*[^\s;]" % name, re.I)) for name in ("guards:", "catches:", "size:"))
SIZE = re.compile(r"\bsize:([^;]*)", re.I)
SMALL = "small"
QUOTED_SIZE = re.compile(r"^`(small|larger)`", re.I)
LARGER_REASON = re.compile(r"larger\b[\s,:—–-]*(.*)$", re.I)


def split_sections(text):
    """The `##` sections in document order: a list of (title, lines), lines outside any fence kept
    as they are and fenced lines kept with the section they sit in."""
    sections = []
    current = None
    fenced = False
    for line in text.splitlines():
        if FENCE.match(line):
            fenced = not fenced
        heading = None if fenced else H2.match(line)
        if heading and not line.startswith("###"):
            current = (heading.group(1), [])
            sections.append(current)
        elif current is not None:
            current[1].append(line)
    return sections


def items_of(lines):
    """List items with their continuation lines: a list of (first line text, continuation count)."""
    items = []
    for line in lines:
        if not line.strip():
            continue
        item = ITEM.match(line)
        if item:
            items.append([item.group(1).strip(), 0])
        elif items:
            items[-1][0] += " " + line.strip()
            items[-1][1] += 1
    return items


def body_text(lines):
    return " ".join(line.strip() for line in lines if line.strip())


def is_empty(lines):
    return body_text(lines).strip().lower() in ("", EMPTY, EMPTY + ".")


def check_order(sections):
    titles = [title for title, _ in sections]
    out = []
    for title in SECTIONS:
        if titles.count(title) == 0:
            out.append(("brief", "section `## %s` is missing" % title))
        elif titles.count(title) > 1:
            out.append(("brief", "section `## %s` appears %d times" % (title, titles.count(title))))
    for title in titles:
        if title not in SECTIONS:
            out.append(("brief", "section `## %s` is not one of the seven" % title))
    present = [title for title in titles if title in SECTIONS]
    expected = [title for title in SECTIONS if title in present]
    if present != expected and not any(message.endswith("times") for _, message in out):
        out.append(("brief", "sections are out of order: %s" % ", ".join(present)))
    return out


def check_task(lines):
    if is_empty(lines):
        return [("Task", "the task paragraph and the write zone are missing")]
    if not PATH.search(body_text(lines)):
        return [("Task", "no write-zone path is named")]
    return []


def check_stack(lines):
    if is_empty(lines):
        return []
    if not PATH.search(body_text(lines)):
        return [("Stack", "no fact is read from a named file")]
    return []


def component(anchor):
    """The component an anchor names: its path and its symbol up to the first `#` or `.`."""
    path, _, symbol = anchor.strip("`").partition(":")
    return "%s:%s" % (path, re.split(r"[#.]", symbol, maxsplit=1)[0])


def split_flow(lines):
    """The lines of `### Data flow` apart from the rest of the solution. The subsection holds its
    fences and its `Drawn from:` and `Leaves out:` lines; it ends at the next `###` heading or at the
    first other line of text after a fence has closed. The flow's lines are None when the subsection
    is absent, and opens says whether it comes before any other text of the solution."""
    flow, rest, inside, fenced, closed, opens = None, [], False, False, False, False
    for line in lines:
        if FENCE.match(line):
            fenced = not fenced
            closed = closed or (inside and not fenced)
        heading = None if fenced else H3.match(line)
        if heading:
            inside = heading.group(1) == DATA_FLOW and flow is None
            if inside:
                flow, opens = [], not body_text(rest)
                continue
        elif inside and closed and not fenced and line.strip() and not FENCE.match(line) \
                and not DRAWN_FROM.match(line) and not LEAVES_OUT.match(line):
            inside = False
        (flow if inside else rest).append(line)
    return flow, rest, opens


def flow_parts(flow):
    """The edges of the flow's fences, the lines in them that are not edges, and the text of the
    `Drawn from:` and `Leaves out:` lines (None where absent)."""
    edges, bad, drawn, leaves, fenced, number = [], [], None, None, False, 0
    for line in flow:
        if FENCE.match(line):
            fenced = not fenced
            continue
        if fenced:
            if line.strip():
                number += 1
                edge = EDGE.match(line)
                if edge:
                    edges.append((edge.group(1), edge.group(2)))
                else:
                    bad.append(number)
            continue
        if DRAWN_FROM.match(line):
            drawn = line
        found = LEAVES_OUT.match(line)
        if found:
            leaves = found.group(1)
    return edges, bad, drawn, leaves


def cycles(edges):
    """The node sets of the strongly connected components that hold a cycle, in first-seen order."""
    graph = {}
    for source, target in edges:
        graph.setdefault(source, []).append(target)
        graph.setdefault(target, [])
    index, low, stack, on_stack, found, counter = {}, {}, [], set(), [], [0]

    def visit(node):
        index[node] = low[node] = counter[0]
        counter[0] += 1
        stack.append(node)
        on_stack.add(node)
        for target in graph[node]:
            if target not in index:
                visit(target)
                low[node] = min(low[node], low[target])
            elif target in on_stack:
                low[node] = min(low[node], index[target])
        if low[node] == index[node]:
            members = []
            while True:
                member = stack.pop()
                on_stack.discard(member)
                members.append(member)
                if member == node:
                    break
            if len(members) > 1 or node in graph[node]:
                found.append(sorted(members))

    for node in graph:
        if node not in index:
            visit(node)
    return found


def check_flow(flow, opens, prose, decision_items, components):
    """The defects of `### Data flow`, or its absence where the solution names enough components."""
    if flow is None:
        if len(components) >= COMPONENTS_FOR_A_FLOW:
            return [("Design", "the solution names %d components and `### %s` is missing" % (len(components), DATA_FLOW))]
        return []
    out = [] if opens else [("Design", "`### %s` does not open the section" % DATA_FLOW)]
    edges, bad, drawn, leaves = flow_parts(flow)
    out += [("Design", "data flow line %d is not `<path:Symbol> --> <path:Symbol> : <what flows>`" % n) for n in bad]
    if not edges and not bad:
        out.append(("Design", "`### %s` holds no fenced edge" % DATA_FLOW))
    if drawn is None:
        out.append(("Design", "the data flow lacks its `Drawn from:` line"))
    if leaves is None:
        out.append(("Design", "the data flow lacks its `Leaves out:` line"))
    nodes = list(dict.fromkeys(node for edge in edges for node in edge))
    in_edges = {component(node) for node in nodes}
    left_out = {component(anchor) for anchor in re.findall(NODE, leaves or "")}
    out += [("Design", "component `%s` stands in no edge and `Leaves out:` does not name it" % c)
            for c in components if c not in in_edges and c not in left_out]
    out += [("Design", "node `%s` is not named in the prose of the section" % node) for node in nodes if node not in prose]
    for members in cycles(edges):
        if not any(all(member in text for member in members) for text in decision_items):
            out.append(("Design", "the data flow has a cycle through %s that no decision names"
                        % ", ".join("`%s`" % m for m in members)))
    return out


def check_design(lines):
    out = []
    before, decisions, seen = [], [], False
    for line in lines:
        heading = H3.match(line)
        if heading and heading.group(1) == DECISIONS and not seen:
            seen = True
            continue
        if heading and seen:
            out.append(("Design", "`### %s` sits after `### %s`" % (heading.group(1), DECISIONS)))
            continue
        (decisions if seen else before).append(line)
    flow, solution, opens = split_flow(before)
    if is_empty(solution):
        out.append(("Design", "the solution is missing"))
    elif not ANCHOR.search(body_text(solution)):
        out.append(("Design", "no module or type is anchored by `path:Symbol`"))
    items = items_of(decisions) if seen and not is_empty(decisions) else []
    components = list(dict.fromkeys(component(anchor) for anchor in ANCHOR.findall(body_text(solution))))
    out += check_flow(flow, opens, body_text(solution), [text for text, _ in items], components)
    if not seen:
        out.append(("Design", "`### %s` is missing" % DECISIONS))
        return out
    if is_empty(decisions):
        return out
    if not items:
        out.append(("Design", "`### %s` holds text that is not a numbered item" % DECISIONS))
    for index, (text, _) in enumerate(items, 1):
        missing = [name for name, pattern in (("chosen:", CHOSEN), ("alternative:", ALTERNATIVE))
                   if not pattern.search(text)]
        if missing:
            out.append(("Design", "decision %d lacks %s" % (index, " and ".join(missing))))
    return out


def check_failure_paths(lines):
    if is_empty(lines):
        return []
    out = []
    items = items_of(lines)
    if not items:
        return [("Failure paths", "the paths are not list items")]
    for index, (_, continuation) in enumerate(items, 1):
        if continuation:
            out.append(("Failure paths", "path %d spans %d lines" % (index, continuation + 1)))
    return out


def size_defect(text):
    """The defect of an entry's `size:` field, or None: the size is `small`, or `larger` followed by its reason."""
    found = SIZE.search(text)
    value = found.group(1).strip().rstrip(".").strip() if found else ""
    value = QUOTED_SIZE.sub(r"\1", value)
    if not value:
        return None
    if value.lower() == SMALL:
        return None
    larger = LARGER_REASON.match(value)
    if larger:
        return None if larger.group(1) else "is `larger` without the reason no small test can observe its fault"
    return "has size `%s`; the size is `small`, or `larger` followed by its reason" % value


def check_tests(lines):
    if is_empty(lines):
        return []
    items = items_of(lines)
    if not items:
        return [("Tests", "the tests are not list items")]
    out = []
    for index, (text, _) in enumerate(items, 1):
        if not PATH.search(text):
            out.append(("Tests", "entry %d names no test location" % index))
        missing = [name for name, pattern in TEST_FIELDS if not pattern.search(text)]
        if missing:
            out.append(("Tests", "entry %d lacks %s" % (index, " and ".join(missing))))
        defect = size_defect(text)
        if defect:
            out.append(("Tests", "entry %d %s" % (index, defect)))
    return out


def check_steps(lines):
    if is_empty(lines):
        return [("Steps", "no step is listed")]
    out = []
    non_blank = [line for line in lines if line.strip()]
    items = items_of(lines)
    if not items or not any(NUMBERED.match(line) for line in non_blank):
        return [("Steps", "the steps are not numbered items")]
    for index, (text, _) in enumerate(items, 1):
        if not KIND.search(text):
            out.append(("Steps", "step %d names no kind (%s)" % (index, ", ".join(STEP_KINDS))))
        if not PATH.search(text):
            out.append(("Steps", "step %d names no file" % index))
    return out


def check_out_of_scope(lines):
    if not body_text(lines):
        return [("Out of scope", "the section is empty; an empty one says none")]
    return []


CHECKS = {"Task": check_task, "Stack": check_stack, "Design": check_design,
          "Failure paths": check_failure_paths, "Tests": check_tests, "Steps": check_steps,
          "Out of scope": check_out_of_scope}


def defects(text):
    sections = split_sections(text)
    out = check_order(sections)
    seen = set()
    for title, lines in sections:
        if title in CHECKS and title not in seen:
            seen.add(title)
            if not body_text(lines) and title != "Out of scope":
                out.append((title, "the section is empty; an empty one says none"))
            else:
                out.extend(CHECKS[title](lines))
    return out


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    as_json = "--json" in argv
    if len(args) != 1:
        sys.stderr.write(__doc__)
        return 2
    path = args[0]
    try:
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
    except OSError as error:
        sys.stderr.write("brief-gate: cannot read %s: %s\n" % (path, error))
        return 2
    found = defects(text)
    if as_json:
        print(json.dumps({"path": path, "defects": [{"section": s, "message": m} for s, m in found]}, indent=1))
    else:
        for section, message in found:
            print("%s: %s: %s" % (path, section, message))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
