#!/usr/bin/env python3
"""Report the sentences of a skill's run-set files that no line of the skill's maps quotes.

    check_coverage.py [--root DIR] (--staged | --changed | FILE ... | --all [FILE ...])

A sentence of a file that a skill's run loads rests on a line of the skill's provenance maps or
lists of hypotheses. The sentence is covered when some line of those maps contains five
consecutive words of it, both normalised; every checked sentence that is not covered is reported.

Input. --root DIR is the repository root, the current directory by default; every printed path is
relative to it, and a FILE is relative to the current directory. The checked sentences are:
  --staged   the sentences the index adds against HEAD
  --changed  the sentences the working tree adds against HEAD, untracked files included
  FILE ...   every sentence of the named files
  --all      every sentence of the named files, or of every run-set file under the root when no
             FILE is named; every uncovered sentence is listed, a count per skill follows, and the
             exit status is 0, for a baseline
A comparing mode compares a file's current text with its text at HEAD, under its earlier name when
git reports the file as renamed, and empty when HEAD lacks the file. An added sentence touches a
changed line, one that a line diff of the two texts marks as inserted or replaced, and HEAD's text
holds no sentence of the same normalised words anywhere in the file; a sentence HEAD holds passes
even when its line changed for a neighbouring sentence or its paragraph was wrapped anew. FILE
beside --staged or --changed, and no mode and no FILE, are wrong usage.

Run set. A run-set file is one of
  plugins/<plugin>/skills/<skill>/SKILL.md
  plugins/<plugin>/skills/<skill>/references/**/*.md
  plugins/<plugin>/skills/<skill>/agents/**/*.md
  plugins/<plugin>/agents/*.md
The comparing modes pass over every other changed file; a FILE outside the run set is wrong usage.

Maps. The maps of a skill's file are the files directly in the skill's directory `maintenance`
whose names match `*provenance*.md` or `pending-evidence*.md`; the maps of a plugin-level agent
file are those of every skill of its plugin. A file that the repository's check-skill-layout.py
lists as the second file of a SYNC_PAIRS entry is a byte-identical copy of the first, and the maps
of the first file's skill cover it as well as its own. The script reads SYNC_PAIRS from that file
as a literal, by parsing it, and never runs it; a missing file, a file that does not parse, or a
SYNC_PAIRS that is absent or not a literal sequence of path pairs gives no copies. Under --staged
the maps and check-skill-layout.py are read from the index, otherwise from the working tree.

Sentences. In the whole file the script passes over a fenced block with its fence lines, a
heading, a thematic break and an HTML comment, and reads a table row cell by cell. It joins the
lines of a paragraph, of a list item with its continuation lines and of a field of the front
matter that a `---` on the first line opens, each line's list or quote marker dropped, so a
sentence wrapped across lines is read whole; a blank line, a table row, a line that opens a list
item and an unindented line of the front matter end the paragraph before them. Of that text it
reduces a Markdown link to its text, strips emphasis markers and the backticks of code spans, and
splits it into sentences after a period, question mark or exclamation mark followed by white space
and no lowercase letter. A sentence is reported at the line it starts on. Words are
compared normalised: lower case, every character other than a letter, digit, underscore, hyphen
or apostrophe deleted, a hyphen or apostrophe at either end of a word deleted, white space
collapsed. A sentence of fewer than five words is passed over.

Output on stdout: one line per uncovered sentence, `<path>:<line>: UNCOVERED "<sentence>"`, the
sentence cut after 25 words with `...`, ordered by path and line; under --all then one line per
skill or plugin agent directory, `<directory>: <u> of <n> sentences uncovered`; and the last line
`<u> of <n> sentences uncovered`.

Exit: 0 no uncovered sentence, or --all; 1 an uncovered sentence; 2 wrong usage, a root that is
not a directory, an unreadable or non-UTF-8 file, or a failed git command (outside a repository,
no HEAD), with the message on stderr.

Privileges: reads the checked files, the maps and check-skill-layout.py and, in the comparing
modes only, runs `git diff`, `git ls-files` and `git show` in the root; writes nothing, opens no
network connection, uses the standard library alone.
"""
from __future__ import annotations

import argparse
import ast
import difflib
import os
import re
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass
from fnmatch import fnmatchcase
from pathlib import Path

WINDOW = 5
SHOWN_WORDS = 25
MAINTENANCE = "maintenance"
MAP_PATTERNS = ("*provenance*.md", "pending-evidence*.md")
SKILL_RUN_DIRS = ("references", "agents")
CHANGED_STATUSES = "ACMR"
LAYOUT_SCRIPT = "check-skill-layout.py"
SYNC_PAIRS = "SYNC_PAIRS"

FENCE = re.compile(r"^\s*(?P<fence>`{3,}|~{3,})")
HEADING = re.compile(r"^\s{0,3}#{1,6}(?:\s|$)")
THEMATIC_BREAK = re.compile(r"^\s{0,3}(?:(?:-[ \t]*){3,}|(?:\*[ \t]*){3,}|(?:_[ \t]*){3,})$")
LIST_ITEM = re.compile(r"^\s*(?:>\s*)*(?:[-*+]|\d+[.)])\s+")
MARKER = re.compile(r"^\s*(?:>\s*)*(?:(?:[-*+]|\d+[.)])\s+)?")
# The text of a link may span the lines of a unit; its target stays on one line, so a reduction deletes no newline.
LINK = re.compile(r"!?\[([^\]]*)\]\([^)\n]*\)")
EMPHASIS = re.compile(r"\*+|__+|`+")
SENTENCE_BREAK = re.compile(r"(?<=[.!?])\s+(?![a-z])")
COMMENT_OPEN, COMMENT_CLOSE = "<!--", "-->"


class InputError(Exception):
    """The input cannot be checked: an unreadable file or a failed git command."""


@dataclass(frozen=True)
class Sentence:
    """A sentence of five words or more; line is the line it starts on, last the line it ends on."""
    line: int
    last: int
    text: str
    words: tuple[str, ...]


@dataclass(frozen=True)
class Uncovered:
    path: str
    line: int
    text: str

    def __str__(self) -> str:
        words = self.text.split()
        shown = " ".join(words[:SHOWN_WORDS]) + ("..." if len(words) > SHOWN_WORDS else "")
        return f'{self.path}:{self.line}: UNCOVERED "{shown}"'


def words(text: str) -> tuple[str, ...]:
    """The normalised words of a text."""
    found = []
    for token in text.casefold().replace("’", "'").split():
        token = "".join(c for c in token if c.isalnum() or c in "_-'").strip("-'")
        if token:
            found.append(token)
    return tuple(found)


def windows(sequence: tuple[str, ...]) -> set[tuple[str, ...]]:
    return {sequence[i:i + WINDOW] for i in range(len(sequence) - WINDOW + 1)}


def without_comments(raw: str, inside: bool) -> tuple[str, bool]:
    """The line with its HTML comments removed, and whether a comment is still open at its end."""
    kept = []
    position = 0
    while True:
        if inside:
            end = raw.find(COMMENT_CLOSE, position)
            if end < 0:
                return "".join(kept), True
            position, inside = end + len(COMMENT_CLOSE), False
        else:
            start = raw.find(COMMENT_OPEN, position)
            if start < 0:
                kept.append(raw[position:])
                return "".join(kept), False
            kept.append(raw[position:start])
            position, inside = start + len(COMMENT_OPEN), True


def prose_units(text: str) -> list[tuple[int, list[str]]]:
    """The file's prose as units of (first line number, parts), fenced blocks, headings and HTML comments removed.

    A paragraph, a list item or a front-matter field is one unit of one part: its lines' prose, each line's
    list or quote marker stripped, joined by newlines, so the newlines before a character give its line.
    A table row is a unit on its own line whose parts are its cells.
    """
    units: list[tuple[int, list[str]]] = []
    paragraph: list[str] = []
    first = 0

    def close() -> None:
        if paragraph:
            units.append((first, ["\n".join(paragraph)]))
            paragraph.clear()

    lines = text.splitlines()
    front_matter = bool(lines) and lines[0].strip() == "---"
    fence = None
    in_comment = False
    for number, raw in enumerate(lines, 1):
        if fence:
            closing = FENCE.match(raw)
            if closing and closing["fence"][0] == fence[0] and len(closing["fence"]) >= len(fence):
                fence = None
            continue
        if front_matter and number > 1 and raw.strip() == "---":
            front_matter = False
            close()
            continue
        prose, in_comment = without_comments(raw, in_comment)
        opening = FENCE.match(prose)
        if opening:
            fence = opening["fence"]
            close()
            continue
        if HEADING.match(prose) or THEMATIC_BREAK.match(prose) or not MARKER.sub("", prose, count=1).strip():
            close()
            continue
        if prose.strip().startswith("|"):
            close()
            units.append((number, [MARKER.sub("", cell, count=1) for cell in prose.strip().strip("|").split("|")]))
            continue
        if LIST_ITEM.match(prose) or (front_matter and not prose[:1].isspace()):
            close()
        if not paragraph:
            first = number
        paragraph.append(MARKER.sub("", prose, count=1).strip())
    close()
    return units


def sentences_of(first: int, parts: list[str]) -> list[Sentence]:
    """The sentences of five words or more of one unit whose first line is first."""
    found = []
    for part in parts:
        clean = EMPHASIS.sub("", LINK.sub(r"\1", part))
        breaks = [(match.start(), match.end()) for match in SENTENCE_BREAK.finditer(clean)]
        start = 0
        for end, following in breaks + [(len(clean), len(clean))]:
            piece = clean[start:end]
            normal = words(piece)
            if len(normal) >= WINDOW:
                lead = start + len(piece) - len(piece.lstrip())
                found.append(Sentence(first + clean.count("\n", 0, lead), first + clean.count("\n", 0, end),
                                      " ".join(piece.split()), normal))
            start = following
    return found


def sentences(text: str) -> list[Sentence]:
    """Every sentence of five words or more of a file's text."""
    return [sentence for first, parts in prose_units(text) for sentence in sentences_of(first, parts)]


def added_sentences(base: str, current: str) -> list[Sentence]:
    """The sentences of the current text that touch a line changed against the base and that the base does not hold.

    The base holds a sentence when one of its own sentences has the same normalised words, anywhere in the text.
    """
    changed = changed_lines(base, current)
    held = {sentence.words for sentence in sentences(base)}
    return [sentence for sentence in sentences(current)
            if sentence.words not in held and any(n in changed for n in range(sentence.line, sentence.last + 1))]


def changed_lines(base: str, current: str) -> set[int]:
    """The numbers of the current text's lines that a line diff against the base inserts or replaces."""
    matcher = difflib.SequenceMatcher(None, base.splitlines(), current.splitlines(), autojunk=False)
    return {j + 1 for tag, _, _, j1, j2 in matcher.get_opcodes() if tag in ("insert", "replace") for j in range(j1, j2)}


def run_set_group(rel: str) -> str | None:
    """The directory whose maps a run-set file rests on, the skill or the plugin's agents; None outside the run set."""
    parts = rel.split("/")
    if len(parts) < 4 or parts[0] != "plugins" or not parts[-1].endswith(".md"):
        return None
    if parts[2] == "agents" and len(parts) == 4:
        return "/".join(parts[:3])
    if parts[2] != "skills" or len(parts) < 5:
        return None
    inside = parts[4:]
    if inside == ["SKILL.md"] or (inside[0] in SKILL_RUN_DIRS and len(inside) >= 2):
        return "/".join(parts[:4])
    return None


def is_map(name: str) -> bool:
    return any(fnmatchcase(name, pattern) for pattern in MAP_PATTERNS)


def git(root: Path, *args: str) -> bytes:
    try:
        run = subprocess.run(["git", "--no-pager", "-C", str(root), *args], capture_output=True)
    except OSError as e:
        raise InputError(f"cannot run git: {e}") from e
    if run.returncode != 0:
        detail = run.stderr.decode("utf-8", "replace").strip()
        raise InputError(f"git {' '.join(args)} failed" + (f": {detail}" if detail else ""))
    return run.stdout


def git_paths(root: Path, *args: str) -> list[str]:
    return [p for p in git(root, *args).decode("utf-8", "surrogateescape").split("\0") if p]


def git_text(root: Path, spec: str) -> str:
    try:
        return git(root, "show", spec).decode("utf-8")
    except UnicodeDecodeError as e:
        raise InputError(f"{spec} is not UTF-8: {e}") from e


class WorkTree:
    """The files of the working tree under the root."""

    def __init__(self, root: Path):
        self.root = root

    def read(self, rel: str) -> str:
        try:
            return (self.root / rel).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            raise InputError(f"cannot read {rel}: {e}") from e

    def children(self, directory: str) -> list[str]:
        path = self.root / directory
        return sorted(os.listdir(path)) if path.is_dir() else []

    def is_file(self, rel: str) -> bool:
        return (self.root / rel).is_file()


class Index:
    """The files of the index, the content of the next commit."""

    def __init__(self, root: Path):
        self.root = root
        self.paths = set(git_paths(root, "ls-files", "-z", "--cached"))

    def read(self, rel: str) -> str:
        return git_text(self.root, f":./{rel}")

    def children(self, directory: str) -> list[str]:
        prefix = directory + "/"
        return sorted({p[len(prefix):].split("/")[0] for p in self.paths if p.startswith(prefix)})

    def is_file(self, rel: str) -> bool:
        return rel in self.paths


def sync_pairs_literal(source: str) -> object:
    """The literal value of the module-level SYNC_PAIRS assignment in a script's source, None when there is none."""
    for node in ast.parse(source).body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == SYNC_PAIRS for t in node.targets):
            return ast.literal_eval(node.value)
    return None


def sync_copies(state: WorkTree | Index) -> dict[str, str]:
    """Each copy that SYNC_PAIRS lists, mapped to its canonical file; empty when the list is missing or unparsable."""
    if not state.is_file(LAYOUT_SCRIPT):
        return {}
    try:
        value = sync_pairs_literal(state.read(LAYOUT_SCRIPT))
    except (InputError, SyntaxError, ValueError, TypeError, RecursionError):
        # The copy rule only widens coverage, so a list the script cannot read leaves the check as it was.
        return {}
    if not isinstance(value, (tuple, list)) or not all(
            isinstance(pair, (tuple, list)) and len(pair) == 2 and all(isinstance(path, str) for path in pair) for pair in value):
        return {}
    return {copy: canonical for canonical, copy in value}


class Maps:
    """The five-word windows of the maps each group of run-set files rests on, read once per group."""

    def __init__(self, state: WorkTree | Index):
        self.state = state
        self.cache: dict[str, set[tuple[str, ...]]] = {}
        self.canonical = sync_copies(state)

    def skills(self, group: str) -> list[str]:
        if group.endswith("/agents"):
            skills_dir = group[:-len("agents")] + "skills"
            return [f"{skills_dir}/{name}" for name in self.state.children(skills_dir)]
        return [group]

    def paths(self, group: str) -> list[str]:
        directories = [f"{skill}/{MAINTENANCE}" for skill in self.skills(group)]
        return [rel for directory in directories for name in self.state.children(directory)
                if is_map(name) and self.state.is_file(rel := f"{directory}/{name}")]

    def windows(self, group: str) -> set[tuple[str, ...]]:
        if group not in self.cache:
            lines = (line for rel in self.paths(group) for line in self.state.read(rel).splitlines())
            self.cache[group] = set().union(*(windows(words(line)) for line in lines))
        return self.cache[group]

    def quoted(self, rel: str) -> set[tuple[str, ...]]:
        """The windows that cover a run-set file: its group's, and its canonical file's group's when it is a copy."""
        quoted = self.windows(run_set_group(rel))
        canonical_group = run_set_group(self.canonical.get(rel, ""))
        return quoted | self.windows(canonical_group) if canonical_group else quoted


def compared_files(root: Path, staged: bool) -> list[tuple[str, str | None]]:
    """Each changed run-set file of the current state with its path at HEAD, None for a file HEAD lacks."""
    status = git_paths(root, "diff", "--relative", "--name-status", "-z", "-M", f"--diff-filter={CHANGED_STATUSES}",
                       *(("--cached",) if staged else ()), "HEAD")
    pairs: list[tuple[str, str | None]] = []
    position = 0
    while position < len(status):
        code = status[position]
        # -z gives a rename or copy as three fields (status, earlier path, current path), any other change as two.
        if code[0] in "RC":
            pairs.append((status[position + 2], status[position + 1]))
            position += 3
        else:
            pairs.append((status[position + 1], None if code[0] == "A" else status[position + 1]))
            position += 2
    if not staged:
        pairs += [(rel, None) for rel in git_paths(root, "ls-files", "-z", "--others", "--exclude-standard")]
    return sorted(pair for pair in pairs if run_set_group(pair[0]))


def discover(root: Path) -> list[str]:
    """Every run-set file under the root's plugins directory, hidden entries and __pycache__ passed over."""
    found = []
    for dirpath, dirnames, filenames in os.walk(root / "plugins"):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith(".") and d != "__pycache__")
        paths = (relative(root, Path(dirpath) / name) for name in filenames)
        found += [rel for rel in paths if run_set_group(rel)]
    return sorted(found)


def relative(root: Path, path: Path) -> str:
    return Path(os.path.relpath(path, root)).as_posix()


def uncovered(rel: str, checked: list[Sentence], maps: Maps) -> list[Uncovered]:
    quoted = maps.quoted(rel)
    return [Uncovered(rel, s.line, s.text) for s in checked if not windows(s.words) & quoted]


def collect(root: Path, args: argparse.Namespace, named: list[str]) -> tuple[list[Uncovered], Counter]:
    """The uncovered sentences of the checked files, and the count of checked sentences per group."""
    state = Index(root) if args.staged else WorkTree(root)
    maps = Maps(state)
    if args.staged or args.changed:
        checked = []
        for rel, earlier in compared_files(root, args.staged):
            base = git_text(root, f"HEAD:./{earlier}") if earlier else ""
            checked.append((rel, added_sentences(base, state.read(rel))))
    else:
        checked = [(rel, sentences(state.read(rel))) for rel in sorted(set(named) or discover(root))]
    totals: Counter = Counter()
    for rel, of_file in checked:
        totals[run_set_group(rel)] += len(of_file)
    return [finding for rel, of_file in checked for finding in uncovered(rel, of_file, maps)], totals


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", default=".", help="the repository root (default: the current directory)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--staged", action="store_true", help="check the lines the index adds or changes against HEAD")
    mode.add_argument("--changed", action="store_true", help="check the lines the working tree adds or changes against HEAD")
    mode.add_argument("--all", action="store_true", help="list every uncovered sentence and exit 0, for a baseline")
    parser.add_argument("files", nargs="*", metavar="FILE", help="run-set files whose every line is checked")
    args = parser.parse_args(argv)
    comparing = args.staged or args.changed
    if comparing and args.files:
        parser.error("FILE takes no --staged or --changed")
    if not (comparing or args.all or args.files):
        parser.error("name --staged, --changed, --all or a FILE")

    root = Path(args.root).absolute()
    if not root.is_dir():
        print(f"root {args.root} is not a directory", file=sys.stderr)
        return 2
    named = [relative(root, Path(f).absolute()) for f in args.files]
    outside = [rel for rel in named if not run_set_group(rel)]
    if outside:
        parser.error(f"not a run-set file of a skill: {', '.join(outside)}")

    try:
        found, totals = collect(root, args, named)
    except InputError as e:
        print(e, file=sys.stderr)
        return 2

    for finding in found:
        print(finding)
    if args.all:
        missed = Counter(run_set_group(finding.path) for finding in found)
        for group in sorted(totals):
            print(f"{group}: {missed[group]} of {totals[group]} sentences uncovered")
    print(f"{len(found)} of {totals.total()} sentences uncovered")
    return 0 if args.all or not found else 1


def utf8_streams() -> None:
    """The standard streams carry UTF-8 on every platform; Python gives a pipe the system code page on Windows."""
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8")


if __name__ == "__main__":
    utf8_streams()
    sys.exit(main())
