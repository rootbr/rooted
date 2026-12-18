#!/usr/bin/env python3
"""Check that each plugin's rule index lists every citable rule id, and that no id leaves silently.

Other plugins and their agents cite a rule of this repository by its id. The index
plugins/<plugin>/rule-index.json gives each id its file, line and title, so a dependent finds the
rule, and the check refuses a change that drops an id without a line in `moved` that says where
it went. A skill is a directory plugins/<plugin>/skills/<skill>/ that holds a SKILL.md; the key
of a rule is <skill>/<ID>. A rule id is:
  1  in SKILL.md and in each references/*.md, a line that starts with **<ID> , <ID> matching
     [A-Z]{1,4}-\\d{2,3}; the title is the bold text after the id, without a closing period
  2  in SKILL.md, a line that starts with <ID>. , <ID> matching [A-Z]{1,3}-\\d{2}; the title is
     the first sentence
  3  in each file of NUMBERED, a line that starts with <n>.  or <n>–<m>.  (an en dash); the ids
     are "rule <n>", one for each number of a range, all on that line; the title is the first
     sentence
  4  in each card of a corpus references/<corpus>/*.md, <corpus> matching *-cards*, the
     frontmatter value of rule_id on its line; the title is the frontmatter title
  5  in SKILL.md and in each references/*.md, a list item that starts with - **<ID>, <ID>
     matching [A-Z]{1,4}-\\d{2,3}, followed by .**, by ** or by a space and a title that the bold
     text closes; the title is the bold text after the id, without a closing period, and the
     first sentence of the text after the bold when the bold text holds the id alone
A line inside a fenced code block is no rule line. A first sentence ends at the first period,
question mark or exclamation mark outside a code span that a space or the line end follows; a
closing period is dropped. A first sentence and a card title are cut at the last space within
TITLE_LENGTH characters, so no word is cut in the middle.

The index file holds "rules", which the script generates, and "moved", which is kept by hand: a
key that left the rules, with "to" (the keys that carry it now, empty for a removed rule),
"release" and "note". The script never changes "moved" and writes {} when it creates the file.

Usage:  python3 check-rule-index.py [--root <repository>] [--base <revision>] [--write]

Without --write the script prints one line per problem:
  - a key of the generated rules that is missing from the index, extra in it, or has another
    file, line or title there, and one closing line that says to run with --write;
  - a missing index file;
  - two rules of one skill with the same key, with both places;
  - a key in the rules of the base revision's index (git show <base>:plugins/<plugin>/rule-index.json,
    base HEAD by default) that stands neither in the generated rules nor in moved;
  - a key in both the generated rules and moved;
  - a "to" target that is no key of the generated rules of its plugin.
A base revision without the index file, a root that is no git work tree, or a default HEAD in a
repository without commits skips the base check. With --write the script writes every index
file whose plugin has no duplicate key, keeps each "moved", and prints one line per file it
changed; a duplicate key is printed and leaves its plugin's file as it is.

Reads the plugins under --root (default: the directory of this script) and, for the base check,
runs read-only git commands there; writes only the index files, and only under --write; no
network; standard library only.
Exit status 0 when there is no problem, 1 with one line per problem, 2 when the script cannot
read its input: an unreadable plugin file or index file, an index of another shape, a base
revision that does not resolve, or a git failure.
"""
import argparse
import fnmatch
import json
import os
import re
import subprocess
import sys

PROG = "check-rule-index"
INDEX = "rule-index.json"
CORPUS = "*-cards*"
TITLE_LENGTH = 80

# (plugin, file relative to the plugin directory): the files whose numbered lines are rules.
NUMBERED = (
    ("evidence-based-authoring", "skills/handing-over-to-readers/references/rules.md"),
)

BOLD_ID = re.compile(r"\*\*([A-Z]{1,4}-\d{2,3}) (.*)")
LIST_ID = re.compile(r"- \*\*([A-Z]{1,4}-\d{2,3})(?:\.?\*\*(.*)| (.*?\*\*.*))")
PLAIN_ID = re.compile(r"([A-Z]{1,3}-\d{2})\. (.*)")
NUMBER = re.compile(r"(\d+)(?:–(\d+))?\. (.*)")
FENCE = re.compile(r"\s*(`{3,}|~{3,})")
FRONTMATTER_KEY = re.compile(r"([A-Za-z_][\w-]*):\s*(.*)")


class InputError(Exception):
    """The check cannot run on its input. The message names that input and goes to stderr."""


def visible(name):
    return not name.startswith(".") and name != "__pycache__"


def rel(root, path):
    return os.path.relpath(path, root).replace(os.sep, "/")


def read_text(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read()
    except (OSError, UnicodeDecodeError) as err:
        raise InputError(f"{path}: cannot read: {err}") from err


def plugins(root):
    base = os.path.join(root, "plugins")
    if not os.path.isdir(base):
        raise InputError(f"{base}: no plugins directory")
    return [name for name in sorted(os.listdir(base)) if visible(name) and os.path.isdir(os.path.join(base, name))]


def skills(plugin_dir):
    skills_dir = os.path.join(plugin_dir, "skills")
    names = sorted(os.listdir(skills_dir)) if os.path.isdir(skills_dir) else []
    return [name for name in names if visible(name) and os.path.isfile(os.path.join(skills_dir, name, "SKILL.md"))]


def unfenced(text):
    """(line number, line) for each line outside a fenced code block. A fence closes on a line
    that opens with the same character, at least as many times, and nothing after it."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.match(line)
        if fence is None:
            if match:
                fence = match.group(1)
                continue
            yield number, line
        elif match and match.group(1)[0] == fence[0] and len(match.group(1)) >= len(fence) \
                and not line[match.end():].strip():
            fence = None


def first_sentence(text):
    """The text up to its first sentence end outside a code span, without a closing period."""
    in_code = False
    for i, char in enumerate(text):
        if char == "`":
            in_code = not in_code
        elif not in_code and char in ".!?" and (i + 1 == len(text) or text[i + 1].isspace()):
            return text[:i + (char != ".")].strip()
    return text.strip()


def cut(title):
    """The title cut at the last space within TITLE_LENGTH characters; a title without such a
    space is cut at TITLE_LENGTH."""
    if len(title) <= TITLE_LENGTH:
        return title
    space = title.rfind(" ", 0, TITLE_LENGTH + 1)
    return title[:space].rstrip() if space > 0 else title[:TITLE_LENGTH]


def bold_title(text):
    end = text.find("**")
    title = (text if end < 0 else text[:end]).strip()
    return title[:-1] if title.endswith(".") else title


def line_rules(text, forms):
    """(id, line, title) for each rule line of a Markdown file; forms names the id forms read."""
    found = []
    for number, line in unfenced(text):
        match = BOLD_ID.match(line) if "bold" in forms else None
        if match:
            found.append((match.group(1), number, bold_title(match.group(2))))
            continue
        match = LIST_ID.match(line) if "list" in forms else None
        if match:
            if match.group(3) is not None:
                title = bold_title(match.group(3))
            else:
                title = cut(first_sentence(match.group(2)))
            found.append((match.group(1), number, title))
            continue
        match = PLAIN_ID.match(line) if "plain" in forms else None
        if match:
            found.append((match.group(1), number, cut(first_sentence(match.group(2)))))
            continue
        match = NUMBER.match(line) if "numbered" in forms else None
        if match:
            first = int(match.group(1))
            last = int(match.group(2) or first)
            title = cut(first_sentence(match.group(3)))
            if last < first:
                raise InputError(f"line {number}: the range {first}–{last} runs backward")
            found += [(f"rule {n}", number, title) for n in range(first, last + 1)]
    return found


def frontmatter(text):
    """{key: (value, line)} of the YAML frontmatter, one-line scalars only; {} without one."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    found = {}
    for number, line in enumerate(lines[1:], 2):
        if line.strip() == "---":
            return found
        match = FRONTMATTER_KEY.match(line)
        if match:
            value = match.group(2).strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            found[match.group(1)] = (value, number)
    return {}


def generate(root, plugin):
    """(rules, problems): the generated rules of one plugin and its duplicate keys."""
    plugin_dir = os.path.join(root, "plugins", plugin)
    numbered = {path for owner, path in NUMBERED if owner == plugin}
    places = {}
    order = []

    def add(skill, rule_id, path, line, title):
        key = f"{skill}/{rule_id}"
        places.setdefault(key, []).append({"file": rel(plugin_dir, path), "line": line, "title": title})
        if len(places[key]) == 1:
            order.append(key)

    for skill in skills(plugin_dir):
        skill_dir = os.path.join(plugin_dir, "skills", skill)
        files = [(os.path.join(skill_dir, "SKILL.md"), {"bold", "list", "plain"})]
        references = os.path.join(skill_dir, "references")
        entries = sorted(os.listdir(references)) if os.path.isdir(references) else []
        for name in entries:
            path = os.path.join(references, name)
            if visible(name) and name.endswith(".md") and os.path.isfile(path):
                files.append((path, {"bold", "list"}))
        for path, forms in files:
            if rel(plugin_dir, path) in numbered:
                forms = forms | {"numbered"}
            try:
                found = line_rules(read_text(path), forms)
            except InputError as err:
                raise InputError(f"{path}: {err}") from err
            for rule_id, line, title in found:
                add(skill, rule_id, path, line, title)
        for corpus in entries:
            corpus_dir = os.path.join(references, corpus)
            if not (visible(corpus) and os.path.isdir(corpus_dir) and fnmatch.fnmatch(corpus, CORPUS)):
                continue
            for name in sorted(os.listdir(corpus_dir)):
                path = os.path.join(corpus_dir, name)
                if visible(name) and name.endswith(".md") and os.path.isfile(path):
                    meta = frontmatter(read_text(path))
                    if "rule_id" in meta and meta["rule_id"][0]:
                        title = cut(meta.get("title", ("", 0))[0])
                        add(skill, meta["rule_id"][0], path, meta["rule_id"][1], title)
    rules, problems = {}, []
    for key in order:
        first, *others = places[key]
        rules[key] = first
        for other in others:
            problems.append(f"plugins/{plugin}/{other['file']}:{other['line']}: duplicate key {key}, "
                            f"also at plugins/{plugin}/{first['file']}:{first['line']}")
    return rules, problems


def parse_index(text, label):
    try:
        index = json.loads(text)
    except json.JSONDecodeError as err:
        raise InputError(f"{label}: not JSON: {err}") from err
    if not (isinstance(index, dict) and isinstance(index.get("rules", {}), dict)
            and isinstance(index.get("moved", {}), dict)):
        raise InputError(f"{label}: not an object with the objects \"rules\" and \"moved\"")
    for key, entry in index.get("moved", {}).items():
        if not (isinstance(entry, dict) and isinstance(entry.get("to"), list)
                and all(isinstance(target, str) for target in entry["to"])):
            raise InputError(f"{label}: moved {key}: not an object with a list of keys \"to\"")
    return {"rules": index.get("rules", {}), "moved": index.get("moved", {})}


def render(rules, moved):
    return json.dumps({"rules": rules, "moved": moved}, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def git(root, *args):
    try:
        return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, check=False)
    except OSError as err:
        raise InputError(f"git: cannot run: {err}") from err


def base_revision(root, base):
    """The commit of base, or None when the base check is skipped."""
    inside = git(root, "rev-parse", "--is-inside-work-tree")
    if inside.returncode != 0 or inside.stdout.strip() != "true":
        return None
    resolved = git(root, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}")
    if resolved.returncode == 0:
        return resolved.stdout.strip()
    if base == "HEAD" and git(root, "rev-parse", "--verify", "--quiet", "HEAD").returncode != 0:
        return None
    raise InputError(f"--base {base}: no such revision")


def base_rules(root, commit, plugin):
    """The rules of the plugin's index at the commit, or None when the commit has no index file."""
    spec = f"{commit}:./plugins/{plugin}/{INDEX}"
    if git(root, "cat-file", "-e", spec).returncode != 0:
        return None
    shown = git(root, "show", spec)
    if shown.returncode != 0:
        raise InputError(f"git show {spec}: {shown.stderr.strip()}")
    return parse_index(shown.stdout, f"{spec}")["rules"]


def describe(entry):
    return f"{entry['file']}:{entry['line']} \"{entry['title']}\""


def check_plugin(root, plugin, commit):
    """(problems, stale): the problem lines of one plugin and whether its rules need --write."""
    label = f"plugins/{plugin}/{INDEX}"
    path = os.path.join(root, "plugins", plugin, INDEX)
    rules, problems = generate(root, plugin)
    stale = False
    if os.path.isfile(path):
        index = parse_index(read_text(path), label)
    else:
        problems.append(f"{label}: missing")
        index, stale = {"rules": {}, "moved": {}}, True
    stored, moved = index["rules"], index["moved"]
    if os.path.isfile(path):
        for key in sorted(set(rules) | set(stored)):
            if key not in stored:
                problems.append(f"{label}: {key}: missing from the index, stands at {describe(rules[key])}")
            elif key not in rules:
                problems.append(f"{label}: {key}: in the index, but no rule line carries it")
            elif stored[key] != rules[key]:
                problems.append(f"{label}: {key}: the index has {describe(stored[key])}, "
                                f"the rule stands at {describe(rules[key])}")
            else:
                continue
            stale = True
    for key in sorted(moved):
        if key in rules:
            problems.append(f"{label}: {key}: stands in both rules and moved")
        for target in moved[key]["to"]:
            if target not in rules:
                problems.append(f"{label}: moved {key}: the target {target} is no key of the rules of {plugin}")
    if commit is not None:
        before = base_rules(root, commit, plugin)
        for key in sorted(before or {}):
            if key not in rules and key not in moved:
                problems.append(f"{label}: {key}: the rule left without a line in moved")
    return problems, stale


def write_plugin(root, plugin):
    """(changed, problems): writes the plugin's index unless it has a duplicate key."""
    label = f"plugins/{plugin}/{INDEX}"
    path = os.path.join(root, "plugins", plugin, INDEX)
    rules, problems = generate(root, plugin)
    old = read_text(path) if os.path.isfile(path) else None
    moved = {} if old is None else parse_index(old, label)["moved"]
    if problems:
        return [], problems + [f"{label}: not written while its plugin has a duplicate key"]
    text = render(rules, moved)
    if text == old:
        return [], []
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError as err:
        raise InputError(f"{path}: cannot write: {err}") from err
    return [f"{label}: written, {len(rules)} rule{'' if len(rules) == 1 else 's'}"], []


def run(root, base, write):
    lines, problems, stale = [], [], False
    commit = None if write else base_revision(root, base)
    for plugin in plugins(root):
        if write:
            changed, found = write_plugin(root, plugin)
            lines += changed
        else:
            found, plugin_stale = check_plugin(root, plugin, commit)
            stale = stale or plugin_stale
        problems += found
    if stale:
        problems.append(f"{PROG}: the index files above are out of date; run python3 {PROG}.py --write")
    return lines, problems


def main(argv):
    parser = argparse.ArgumentParser(prog=f"{PROG}.py", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=os.path.dirname(os.path.abspath(__file__)),
                        help="the repository, by default the directory of this script")
    parser.add_argument("--base", default="HEAD", help="the revision whose index the rules are checked against")
    parser.add_argument("--write", action="store_true", help="write every index file, keeping its moved")
    args = parser.parse_args(argv)
    try:
        lines, problems = run(os.path.abspath(args.root), args.base, args.write)
    except InputError as err:
        print(f"{PROG}: {err}", file=sys.stderr)
        return 2
    for line in lines + problems:
        print(line)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
