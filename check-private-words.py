#!/usr/bin/env python3
r"""Refuse a commit whose added lines or whose message carry an entry of a private word list.

The list lives outside the repository. `git config rooted.privateWords <path>` names it in a clone,
a relative path taken from the repository root and a leading ~ expanded; --words names it for one
run. A run without a list prints a notice to stderr and passes, so a clone without a list commits
as before; a list path that names no file stops the check, so a mistyped path cannot switch it off.

Usage:
  python3 check-private-words.py --staged [--words <list>] [--root <repository>]
  python3 check-private-words.py --message <file> [--words <list>] [--root <repository>]
  python3 check-private-words.py [--words <list>] [--root <repository>] <file>...

--staged scans the lines the staged diff adds; a file git reports as binary adds none.
--message scans a commit message file above the scissors line of `git commit --verbose`, a line
that starts with # left out. File arguments scan every line of each file. --root names the
repository whose git config and index are read; it defaults to the directory of this script.

The word list is UTF-8 text, one entry a line, surrounding whitespace ignored:
  # employers        a line that starts with # is a comment, and a blank line is skipped
  !Jane Roe          a line that starts with ! is an allowed phrase, removed from a scanned line
                     before its words are matched
  Roe                any other line is a word
Each entry is a Python regular expression, matched anywhere in a line without regard to case:
\bRoe\b matches Roe as a word alone, and \# or \! begins an entry with # or !.

Prints one line per finding to stdout, `<path>:<line>: <matched text> (word list line <n>)`, then
a count line. Notices and errors go to stderr; an error names a list line by its number alone.
Reads the list, the named files, git config and the staged diff; writes nothing; no network;
standard library only.
Exit status 0 when no word matches or no list is configured, 1 with one line per finding, 2 when
the check cannot run: the named list does not exist or cannot be read, a list line is no regular
expression, git fails, a file cannot be read, or the arguments name no mode or more than one.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable, Iterator, NamedTuple

PROG = "check-private-words"
CONFIG_KEY = "rooted.privateWords"
NO_LIST = f"{PROG}: no word list configured (git config {CONFIG_KEY} <path>)"
# git writes this line above the diff that `git commit --verbose` shows, and cuts the message there.
SCISSORS = "# ------------------------ >8 ------------------------"
# The explicit prefixes override diff.noprefix and diff.mnemonicPrefix of a user's config; the staged
# diff is read as git stores it, without an external diff or a text conversion.
STAGED_DIFF = ("-c", "core.quotePath=false", "diff", "--cached", "-U0", "--no-color", "--no-ext-diff",
               "--no-textconv", "--src-prefix=a/", "--dst-prefix=b/", "--diff-filter=ACMR")
HUNK = re.compile(rb"^@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
# Stands where an allowed phrase was removed: no source line holds it, so no word matches across it.
REMOVED = "\0"


class InputError(Exception):
    """The check cannot run on its input; the message names that input and goes to stderr."""


class Entry(NamedTuple):
    line: int
    pattern: re.Pattern


class WordList(NamedTuple):
    words: list[Entry]
    allowed: list[Entry]


class Line(NamedTuple):
    label: str
    number: int
    text: str


class Finding(NamedTuple):
    label: str
    number: int
    matched: str
    word_line: int


def load_words(path: Path) -> WordList:
    """The words and allowed phrases of the list at path, each with its line in the list.

    Raises InputError when the list cannot be read, is not UTF-8, or holds a line that is no
    regular expression; the message names the list line by its number and never quotes the entry.
    """
    try:
        text = path.read_bytes().decode("utf-8-sig")
    except OSError as err:
        raise InputError(f"{path}: cannot read the word list: {err.strerror or err}") from err
    except UnicodeDecodeError as err:
        raise InputError(f"{path}: the word list is not UTF-8 (byte {err.start})") from None
    words, allowed = [], []
    for number, raw in enumerate(text.split("\n"), 1):
        entry = raw.strip()
        if not entry or entry.startswith("#"):
            continue
        if entry.startswith("!"):
            target, source = allowed, entry.removeprefix("!").strip()
        else:
            target, source = words, entry
        try:
            pattern = re.compile(source, re.IGNORECASE)
        except re.error:
            # from None: the message of re.error quotes parts of the entry, which stays off every output.
            raise InputError(f"{path}:{number}: not a regular expression") from None
        target.append(Entry(number, pattern))
    return WordList(words, allowed)


def blank_out(match: re.Match) -> str:
    """A removed allowed phrase leaves REMOVED behind; a match of no characters leaves the line as it is."""
    return REMOVED if match.group() else ""


def scan_lines(lines: Iterable[Line], words: list[Entry], allowed: list[Entry]) -> list[Finding]:
    """Every match of a word in the lines, after every allowed phrase is removed from its line.

    A match of no characters is no finding. Findings come in line order, and within a line in the
    order of the words in the list.
    """
    findings = []
    for label, number, text in lines:
        for phrase in allowed:
            text = phrase.pattern.sub(blank_out, text)
        for word in words:
            findings += [Finding(label, number, match.group(), word.line)
                         for match in word.pattern.finditer(text) if match.group()]
    return findings


def split_lines(data: bytes) -> list[str]:
    """The lines of data split at each newline, as git counts them; bytes that are not UTF-8 replaced."""
    lines = data.decode("utf-8", errors="replace").split("\n")
    if lines[-1] == "":
        lines.pop()
    return lines


def read_lines(path: str) -> list[str]:
    try:
        data = Path(path).read_bytes()
    except OSError as err:
        raise InputError(f"{path}: cannot read: {err.strerror or err}") from err
    return split_lines(data)


def file_lines(path: str) -> Iterator[Line]:
    """Every line of the file at path. Raises InputError when the file cannot be read."""
    for number, text in enumerate(read_lines(path), 1):
        yield Line(path, number, text)


def message_lines(path: str) -> Iterator[Line]:
    """The lines of a commit message file above the scissors line, a line that starts with # left out.

    Each line keeps its number in the file. Raises InputError when the file cannot be read.
    """
    for line in file_lines(path):
        if line.text == SCISSORS:
            return
        if not line.text.startswith("#"):
            yield line


def git(root: Path, *args: str) -> subprocess.CompletedProcess:
    """git run in root with its output captured. Raises InputError when git cannot be started."""
    try:
        return subprocess.run(["git", "--no-pager", "-C", str(root), *args], capture_output=True)
    except OSError as err:
        raise InputError(f"cannot run git: {err.strerror or err}") from err


def git_failure(args: tuple[str, ...], run: subprocess.CompletedProcess) -> InputError:
    detail = run.stderr.decode("utf-8", errors="replace").strip()
    return InputError(f"git {' '.join(args)} failed: {detail}" if detail else f"git {' '.join(args)} failed")


def staged_path(name: bytes) -> str:
    """The path a +++ header names, as git prints it: b/ and the tab git appends to a path with a
    space removed; a path git quotes keeps its quotes."""
    name = name.removesuffix(b"\t")
    name = b'"' + name.removeprefix(b'"b/') if name.startswith(b'"b/') else name.removeprefix(b"b/")
    return name.decode("utf-8", errors="replace")


def staged_added_lines(root: Path) -> Iterator[Line]:
    """Every line the staged diff in root adds, labelled with its root-relative path and numbered as
    in the staged file. Raises InputError when git fails.

    A hunk is read by the line counts of its header, so an added line whose text starts with "++ "
    is not taken for a file header; a binary file has no hunk.
    """
    # Outside a repository git diff falls back to comparing two paths and answers --cached with its
    # usage; rev-parse answers with git's own message.
    probe = ("rev-parse", "--git-dir")
    run = git(root, *probe)
    if run.returncode != 0:
        raise git_failure(probe, run)
    run = git(root, *STAGED_DIFF)
    if run.returncode != 0:
        raise git_failure(STAGED_DIFF, run)
    path, number, unread = "", 0, 0
    for raw in run.stdout.split(b"\n"):
        if unread:
            if raw.startswith(b"+"):
                yield Line(path, number, raw.removeprefix(b"+").decode("utf-8", errors="replace"))
                number += 1
                unread -= 1
            elif raw.startswith(b"-"):
                unread -= 1
            elif raw.startswith(b" "):
                # A context line, which diff.interHunkContext puts between merged hunks, counts on both sides.
                number += 1
                unread -= 2
            continue
        hunk = HUNK.match(raw)
        if hunk:
            removed, start, added = hunk.groups()
            number = int(start)
            unread = int(removed or 1) + int(added or 1)
        elif raw.startswith(b"diff --git "):
            path = ""
        elif raw.startswith(b"+++ "):
            path = staged_path(raw[4:])


def words_path(root: Path, override: str | None) -> Path | None:
    """The path of the word list: override when given, else the value of git config rooted.privateWords
    in root, a relative value taken from root; None when the key is unset or empty.

    Raises InputError when git config fails for a reason other than an unset key.
    """
    if override is not None:
        return Path(override)
    args = ("config", "--get", "--type=path", CONFIG_KEY)
    run = git(root, *args)
    if run.returncode == 1:  # git config --get exits 1 when the key is unset
        return None
    if run.returncode != 0:
        raise git_failure(args, run)
    value = os.fsdecode(run.stdout.rstrip(b"\n"))
    return root / value if value else None


def plural(count: int, noun: str) -> str:
    return f"{count} {noun}{'' if count == 1 else 's'}"


def check(args: argparse.Namespace) -> int:
    """The exit status of one run, its findings and its notice printed. Raises InputError before any
    finding is printed when the list, git or a file fails, since every line is read before the scan."""
    path = words_path(args.root, args.words)
    if path is None:
        print(NO_LIST, file=sys.stderr)
        return 0
    if not path.exists():
        named_by = "--words" if args.words is not None else f"git config {CONFIG_KEY}"
        raise InputError(f"{path}: the word list that {named_by} names does not exist")
    words, allowed = load_words(path)
    if args.staged:
        lines = list(staged_added_lines(args.root))
    elif args.message is not None:
        lines = list(message_lines(args.message))
    else:
        lines = [line for name in args.files for line in file_lines(name)]
    findings = scan_lines(lines, words, allowed)
    for finding in findings:
        print(f"{finding.label}:{finding.number}: {finding.matched} (word list line {finding.word_line})")
    print(f"{PROG}: {plural(len(findings), 'finding')} in {plural(len(lines), 'scanned line')}")
    return 1 if findings else 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog=f"{PROG}.py", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--staged", action="store_true", help="scan the lines the staged diff adds")
    parser.add_argument("--message", metavar="FILE", help="scan a commit message file")
    parser.add_argument("--words", metavar="LIST", help=f"the word list; overrides git config {CONFIG_KEY}")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent,
                        help="the repository; defaults to the directory of this script")
    parser.add_argument("files", nargs="*", help="files to scan whole")
    args = parser.parse_args(argv)
    if [args.staged, args.message is not None, bool(args.files)].count(True) != 1:
        parser.error("give one of --staged, --message FILE or file arguments")
    try:
        return check(args)
    except InputError as err:
        print(f"{PROG}: {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
