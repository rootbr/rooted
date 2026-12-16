#!/usr/bin/env python3
"""Check the records that close the rule lines of provenance maps and lists of hypotheses.

    check_record.py [--root DIR] [--require] [--stats] [--changed [--base REV] | --staged]
                    [--today YYYY-MM-DD] [--versions LIST] [FILE ...]

A record is the tail of a rule line from its field `kind` on. references/record-format.md states
the fields, the rules and what each finding code rejects; this docstring states how the script
reads the files and applies the codes.

Input. FILE is a Markdown file, relative to the current directory. With no FILE the script checks
every file under the root whose name matches `*provenance*.md` or `pending-evidence*.md`, passing
over directories named .git, tmp, trash, node_modules, worktrees and __pycache__ and those whose
name ends with -workspace. --root DIR is the repository root, the current directory by default:
the path of an `own` test resolves against it and must stay inside it, and every printed path is
relative to it.

A rule line matches `^- \\*\\*<id>\\*\\*`. The line is split on ` · ` (space, middle dot, space);
the record is the first segment that starts with `kind:` and every segment after it, and the
segments before it are free text the script does not read. A line without such a segment carries
no record.

An id is unique per directory: the checked files that lie in one directory form one group, and
every comparison of ids below stays inside a group.

The list of model versions is references/model-versions.md of this skill, or the file --versions
names. A line `- **<name>**` is a version; the segments after it, split on ` · `, are `id: <id>`,
`retired: <YYYY-MM-DD>` and `source: <page>`, each at most once, and `retired` takes `source`.
Every other line is free text. A malformed version line, a name or id given twice, or a list
that cannot be read stops the script with exit 2. A version stands in a text when its name or id
does, in any case, with no letter, digit, hyphen or period glued to either end, so `Claude Opus 5`
stands in no text that says `Claude Opus 5.5`.

Plain mode applies KIND, FIELD, STANDING, TEST, SUPPORT, VALIDITY, OWN, FIT, REVIEW, BESIDE and
DUP to every rule line that carries a record. A claim takes every field of the claim row and of the standing table,
whatever its standing, and exactly one of `scope` and `event`; a hypothesis, a supported claim and
a law whose `test` holds an `own` test also require `threshold` and `runs`, except beside `event`.
A claim that carries `event` is a claim about one event: its `against` is never `none` (FIELD)
and its standing is hypothesis, leading, contested or refuted (STANDING). SUPPORT accepts an
`own`, `first-hand` or `abstract` test under supported and law, and an `own` or `first-hand` test
under leading. VALIDITY reports a `validity` outside its four forms, and a supported claim or a
law whose `test` holds an `own` test with a `validity` absent or `unchecked`. REVIEW reports a
claim's `review` that is none of `retirement of <version>`, a date `YYYY-MM-DD` and `none`, a date that
is no calendar date and a version absent from the list; a supported claim or a law without
`review` whose `scope` names a version of the list is REVIEW where a line without a record is
NORECORD: under --require, and on an added or changed line in the comparing modes. BESIDE reports,
on a claim, a `beside` entry in none of the three forms `external <locator> first-hand|abstract|
relay`, an `own` entry among them, and `beside-result` or `beside-bounds` without `beside`; a
hypothesis whose `test` holds an `external` entry, and a claim at another standing whose `test`
holds a `relay` entry, is BESIDE where a line without a record is NORECORD. `beside` is read by BESIDE alone: TEST, SUPPORT, VALIDITY and FIT read `test`. A decision takes
`reason`, which FIELD does not require of it: REASON below holds an added or changed decision to
it. DUP reports
a recorded line whose id stands on another rule line of the same directory. The words `proved` and
`proven` count in `standing` and `result` as whole words, in any case. A rule line without a
record is counted; under --require it is NORECORD.

The comparing modes set a current state against a base state:
  --changed [--base REV]  the working tree against the same paths at REV, HEAD by default
  --staged                the index (`git show :<path>`) against HEAD
--base without --changed, or with --staged, is wrong usage. With no FILE the checked set is the
union of the matching files of the working tree and of the base listing (`git ls-tree`, the same
directories passed over), so a deleted map is still checked. A path absent from the current
state (the working tree under --changed, the index under --staged) or from the base counts as
empty there; a FILE named on the command line must exist in the working tree. A rule line is
changed when its id stands on no rule line of its directory's base state or its text differs
from every base line of that id there, once both texts are respelled (below). A changed line without a record is NORECORD, a changed
line that lacks the `review` its scope calls for is REVIEW, a changed hypothesis whose `test`
holds an `external` entry and a changed claim at another standing whose `test` holds a `relay`
entry are BESIDE, a changed decision whose `reason` is absent or holds no calendar date YYYY-MM-DD
is REASON, and every recorded line still passes the plain-mode codes. REASON reads changed lines
alone, so --require on a whole file reports none, and a decision whose `reason` is absent and whose
line names the session's design as its basis gets a message of its own.
A map that git reports as renamed since the base (`git diff -M`: the earlier name is gone and the
text is alike by half or more) has, as its base state, its text under the earlier name, so a
directory that moves keeps the history of its records; the earlier name is not checked as a deleted map. A map git no longer pairs, its text
having changed by more than half, is paired through its directory: when the files beside it
were renamed from one earlier directory, its base is the map of the same name there, gone from
the current state. The base state of PREDICTION and
ERASED is the union of the records of the checked files of one directory at the base, so an id
may move from that directory's list of hypotheses to its provenance map:
  PREDICTION  compares measure, against, scope, event, refuter and threshold after collapsing
              runs of white space and respelling; a field absent on both sides is equal; one equal base record
              of the id in the same directory suffices
  ERASED      a base record with the standing refuted or contested, or with a `result` whatever
              its standing, whose id stands on no rule line of its directory's current state;
              reported at the base path and base line, and for a renamed map at its current path
              and base line

Respelling. The repository's check-spelling.py names in WORD_FAMILIES each British spelling the
repository replaces with its American form: a British stem, its American stem and the suffixes
that make whole words of both, `-` standing for the stem alone. In a comparing mode the script
reads that literal from the base revision by parsing the file, and never runs it, so a commit
cannot add a pair and use it in the same commit. Before a current text is compared with a base
text, every whole word of three letters or more that is a British form takes its American form in
the same case, on both sides; a word in a mix of cases stays as it is. A line that differs from a
base line only by such forms is therefore no changed line, and a prediction that differs only so
is equal. A missing file, or a WORD_FAMILIES that is absent or not a literal sequence of three
strings each, gives no respelling, and the comparison stays as it was.

A claim's term has come when its `review` date is --today or earlier (the local date by default),
or when the list gives its version a `retired` date that is. Every mode reports such a record of
the current state as DUE, which is no finding.

Output on stdout: one line per finding, `<path>:<line>: <CODE>: <message>`, ordered by path and
line; then one line per record whose term has come, `<path>:<line>: DUE: <message>`, in the same
order; with --stats then three lines
    records by kind: claim <n>, decision <n>, definition <n>, norm <n>
    claims by standing: contested <n>, hypothesis <n>, law <n>, leading <n>, refuted <n>, supported <n>
    rule lines without a record: <n>
(a value outside the vocabulary is counted after these); and the last line `<n> error(s)`.
Every finding is an error; a DUE line is not.

Exit: 0 no error; 1 an error; 2 an unreadable or non-UTF-8 file, a malformed list of model
versions, wrong usage, a root that is not a directory, or a failed git command (outside a
repository, an unknown REV), with the message on stderr. --stats and DUE change no exit status.

Privileges: reads the checked files and the list of model versions and, in the comparing modes
only, check-spelling.py at the base and runs `git show`,
`git ls-tree`, `git diff` and `git rev-parse` in the root; writes nothing, opens no network
connection, uses the standard library alone.
"""
from __future__ import annotations

import argparse
import ast
import os
import posixpath
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date
from fnmatch import fnmatchcase
from pathlib import Path

RULE_LINE = re.compile(r"^- \*\*(?P<id>[^*]+)\*\*")
SPELLING_SCRIPT = "check-spelling.py"
WORD_FAMILIES = "WORD_FAMILIES"
# A whole word as check-spelling.py finds a British form: letters alone, three or more.
LETTER_WORD = re.compile(r"\b[A-Za-z]{3,}\b")
SEPARATOR = " · "
KEY = re.compile(r"[a-z-]+")
MAP_PATTERNS = ("*provenance*.md", "pending-evidence*.md")
SKIPPED_DIRS = frozenset({".git", "tmp", "trash", "node_modules", "worktrees", "__pycache__"})
SKIPPED_DIR_SUFFIX = "-workspace"

OWN = "own"
FIRST_HAND = "first-hand"
ABSTRACT = "abstract"
RELAY = "relay"
OWN_TEST = re.compile(r"own (?P<path>\S(?:.*\S)?)")
EXTERNAL_TEST = re.compile(r"external (?P<locator>\S(?:.*\S)?) (?P<reading>first-hand|abstract|relay)")

KINDS = ("claim", "decision", "definition", "norm")
STANDINGS = ("contested", "hypothesis", "law", "leading", "refuted", "supported")
REQUIRED = {
    "decision": ("owner", "goal"),
    "definition": ("term",),
    "norm": ("issuer", "version", "locator"),
    "claim": ("standing", "measure", "against", "refuter"),
}
OPTIONAL = {
    "decision": ("hypothesis", "reason"),
    "definition": (),
    "norm": (),
    "claim": ("scope", "event", "threshold", "runs", "test", "transfer", "validity", "review",
              "beside", "beside-result", "beside-bounds"),
}
ADDED_BY_STANDING = {
    "hypothesis": (),
    "supported": ("test", "result", "bounds", "fit"),
    "law": ("test", "result", "bounds", "fit"),
    "leading": ("event", "test", "result", "bounds"),
    "contested": ("test", "result"),
    "refuted": ("test", "result", "bounds"),
}
SCOPE, EVENT = "scope", "event"
EVENT_STANDINGS = ("hypothesis", "leading", "contested", "refuted")
ADDED_BY_OWN_TEST = ("threshold", "runs")
OWN_TEST_ADDS_TO = ("hypothesis", "supported", "law")
TWO_TESTS = ("law", "contested")
SUPPORTING_READINGS = {
    "supported": (OWN, FIRST_HAND, ABSTRACT),
    "law": (OWN, FIRST_HAND, ABSTRACT),
    "leading": (OWN, FIRST_HAND),
}
VALIDATED = ("supported", "law")
VALIDITY_FORM = re.compile(r"(?:direct|probe|labels): \S.*|unchecked")
UNCHECKED = "unchecked"
TAKEN = {
    kind: frozenset({"kind", *REQUIRED[kind], *OPTIONAL[kind]}
                    | ({f for added in ADDED_BY_STANDING.values() for f in added} if kind == "claim" else set()))
    for kind in KINDS
}
KNOWN_KEYS = frozenset().union(*TAKEN.values())
FITS = ("direct", "transfer")
PROVED = re.compile(r"\b(?:proved|proven)\b", re.IGNORECASE)
PREDICTION_FIELDS = ("measure", "against", "scope", "event", "refuter", "threshold")
ERASABLE = ("refuted", "contested")
REVIEW = "review"
REVIEW_NONE = "none"
REVIEW_VERSION = re.compile(r"retirement of\s+(?P<version>\S(?:.*\S)?)")
ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
REVIEWED = ("supported", "law")
BESIDE = "beside"
BESIDE_DETAILS = ("beside-result", "beside-bounds")
EXTERNAL_READINGS = (FIRST_HAND, ABSTRACT, RELAY)
REASON = "reason"
REASON_DATE = re.compile(r"(?<!\d)\d{4}-\d{2}-\d{2}(?!\d)")
SESSION_DESIGN = re.compile(r"\bthe session['’]s design\b", re.IGNORECASE)
VERSIONS = Path(__file__).resolve().parents[1] / "references" / "model-versions.md"
VERSION_LINE = re.compile(r"^- \*\*(?P<name>[^*]+)\*\*(?P<rest>.*)$")
VERSION_KEYS = ("id", "retired", "source")


class InputError(Exception):
    """The input cannot be checked: an unreadable file or a failed git command."""


@dataclass
class Record:
    fields: dict[str, str]
    defects: list[str]


@dataclass
class RuleLine:
    path: str
    line: int
    id: str
    text: str
    record: Record | None

    @property
    def key(self) -> tuple[str, str]:
        """The id within its directory: ids are unique per directory."""
        return posixpath.dirname(self.path), self.id


@dataclass(frozen=True, order=True)
class Finding:
    path: str
    line: int
    code: str
    message: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.code}: {self.message}"


def normalized(text: str) -> str:
    return " ".join(text.split()).casefold()


def standing_in(token: str) -> re.Pattern:
    """The token as a whole word in a text: no letter, digit, hyphen or period glued to it, any case."""
    body = r"\s+".join(re.escape(word) for word in token.split())
    return re.compile(rf"(?<![\w.-]){body}(?![\w-]|\.\w)", re.IGNORECASE)


@dataclass(frozen=True)
class Version:
    name: str
    id: str | None
    retired: date | None

    def names(self) -> tuple[str, ...]:
        return (self.name, self.id) if self.id else (self.name,)


@dataclass
class Versions:
    """The list of model versions; shown is its path as the messages print it."""
    shown: str
    entries: list[Version]

    def find(self, name: str) -> Version | None:
        """The version whose name or id is the given one, white space collapsed, in any case."""
        wanted = normalized(name)
        return next((v for v in self.entries if wanted in {normalized(n) for n in v.names()}), None)

    def named_in(self, text: str) -> Version | None:
        """The first version whose name or id stands in the text."""
        return next((v for v in self.entries if any(standing_in(n).search(text) for n in v.names())), None)


def parse_versions(shown: str, text: str) -> Versions:
    """The versions of a list's text; InputError at its first malformed line."""
    entries: list[Version] = []
    seen: dict[str, int] = {}
    for number, raw in enumerate(text.splitlines(), 1):
        match = VERSION_LINE.match(raw.rstrip())
        if not match:
            continue
        where = f"{shown}:{number}"
        fields: dict[str, str] = {}
        rest = match["rest"]
        if rest and not rest.startswith(SEPARATOR):
            raise InputError(f"{where}: the name is followed by {rest!r}, not by ` · ` and a field")
        for segment in rest.split(SEPARATOR)[1:]:
            key, colon, value = segment.partition(":")
            value = value.strip()
            if not colon or key not in VERSION_KEYS or not value:
                raise InputError(f"{where}: segment {segment!r} is not `key: value` with a key of {', '.join(VERSION_KEYS)}")
            if key in fields:
                raise InputError(f"{where}: key {key} is written twice")
            fields[key] = value
        retired = calendar_date(fields["retired"]) if "retired" in fields else None
        if "retired" in fields and retired is None:
            raise InputError(f"{where}: retired {fields['retired']!r} is not a date YYYY-MM-DD")
        if "retired" in fields and "source" not in fields:
            raise InputError(f"{where}: retired without source")
        version = Version(match["name"].strip(), fields.get("id"), retired)
        for name in version.names():
            if normalized(name) in seen:
                raise InputError(f"{where}: {name} is named on line {seen[normalized(name)]} as well")
            seen[normalized(name)] = number
        entries.append(version)
    return Versions(shown, entries)


def calendar_date(value: str) -> date | None:
    """The date a YYYY-MM-DD value names; None for any other value or a day the calendar lacks."""
    if not ISO_DATE.fullmatch(value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def parse_record(segments: list[str]) -> Record:
    """The fields of a record's segments, first value of each key; the FIELD defects of their form."""
    fields: dict[str, str] = {}
    defects: list[str] = []
    for segment in segments:
        key, colon, value = segment.partition(":")
        if not colon or not KEY.fullmatch(key):
            defects.append(f"segment {segment!r} is not `key: value` with a key of lowercase letters and hyphens")
            continue
        value = value.strip()
        if key in fields:
            defects.append(f"key {key} is written twice")
            continue
        fields[key] = value
        if key not in KNOWN_KEYS:
            defects.append(f"key {key} is outside the record format")
        elif not value and key != "kind":
            defects.append(f"{key} has an empty value")
    return Record(fields, defects)


def parse_rule_lines(path: str, text: str) -> list[RuleLine]:
    rules = []
    for number, raw in enumerate(text.splitlines(), 1):
        match = RULE_LINE.match(raw)
        if not match:
            continue
        line = raw.rstrip()
        segments = line.split(SEPARATOR)
        start = next((i for i, s in enumerate(segments) if s.startswith("kind:")), None)
        record = parse_record(segments[start:]) if start is not None else None
        rules.append(RuleLine(path, number, match["id"], line, record))
    return rules


def parse_tests(value: str) -> list[tuple[str | None, str]]:
    """Each test of a `test` value as (form, argument); the form is None for a test outside the four forms."""
    if not value:
        return []
    tests = []
    for item in value.split("; "):
        item = item.strip()
        own = OWN_TEST.fullmatch(item)
        external = EXTERNAL_TEST.fullmatch(item)
        if own:
            tests.append((OWN, own["path"]))
        elif external:
            tests.append((external["reading"], external["locator"]))
        else:
            tests.append((None, item))
    return tests


def alternatives(items: tuple[str, ...]) -> str:
    return items[0] if len(items) == 1 else f"{', '.join(items[:-1])} or {items[-1]}"


def own_path_exists(root: Path, path: str) -> bool:
    """True when the path names an existing file or directory inside the root."""
    base = root.resolve()
    target = (base / path).resolve()
    return (target == base or base in target.parents) and target.exists()


def check_record(rule: RuleLine, root: Path, versions: Versions) -> list[Finding]:
    """The plain-mode findings of one recorded rule line, DUP aside."""
    found: list[Finding] = []

    def add(code: str, message: str) -> None:
        found.append(Finding(rule.path, rule.line, code, message))

    fields = rule.record.fields
    for defect in rule.record.defects:
        add("FIELD", defect)
    kind = fields.get("kind", "")
    standing = fields.get("standing", "")
    tests = parse_tests(fields.get("test", ""))
    is_claim = kind == "claim"
    about_event = is_claim and EVENT in fields
    has_own_test = any(form == OWN for form, _ in tests)

    if not kind:
        add("KIND", "kind has no value")
    elif kind not in KINDS:
        add("KIND", f"kind {kind!r} is outside {', '.join(KINDS)}")
    else:
        for key in fields:
            if key in KNOWN_KEYS and key not in TAKEN[kind]:
                add("FIELD", f"kind {kind} does not take {key}")
        required = {key: f"kind {kind}" for key in REQUIRED[kind]}
        if is_claim:
            required |= {key: f"standing {standing}" for key in ADDED_BY_STANDING.get(standing, ())}
            if standing in OWN_TEST_ADDS_TO and has_own_test and not about_event:
                required |= {key: f"standing {standing} with an own test" for key in ADDED_BY_OWN_TEST}
        for key, reason in required.items():
            if key not in fields:
                add("FIELD", f"{key} is required for {reason}")
        if is_claim and SCOPE not in fields and EVENT not in fields:
            add("FIELD", "scope is required for kind claim, or event for a claim about one event")
        if is_claim and SCOPE in fields and EVENT in fields:
            add("FIELD", "scope and event exclude each other; a claim about one event takes event in place of scope")
        if about_event and fields.get("against", "").lower() == "none":
            add("FIELD", "against: none beside event; a claim about one event names its rivals in against")

    if standing and standing not in STANDINGS:
        add("STANDING", f"standing {standing!r} is outside {', '.join(STANDINGS)}")
    elif about_event and standing and standing not in EVENT_STANDINGS:
        add("STANDING", f"standing {standing} beside event; a claim about one event stands at {alternatives(EVENT_STANDINGS)}")
    if PROVED.search(fields.get("result", "")):
        add("STANDING", "result says proved or proven; a test supports a claim and never proves it")

    for form, argument in tests:
        if form is None:
            add("TEST", f"test {argument!r} is not `own <path>` or `external <locator> <reading>` with the reading first-hand, abstract or relay")
    if is_claim and standing in TWO_TESTS and tests and len(tests) < 2:
        add("TEST", f"standing {standing} takes two tests or more; the record names {len(tests)}")
    readings = tuple(sorted({form for form, _ in tests if form is not None}))
    accepted = SUPPORTING_READINGS.get(standing, ()) if is_claim else ()
    if accepted and readings and not set(readings) & set(accepted):
        add("SUPPORT", f"standing {standing} rests on {alternatives(readings)} tests alone; it needs a test that is {alternatives(accepted)}")

    validity = fields.get("validity")
    if is_claim and validity and not VALIDITY_FORM.fullmatch(validity):
        add("VALIDITY", f"validity {validity!r} is not `direct: <why>`, `probe: <what moved>`, `labels: <who, how many, agreement>` or `unchecked`")
    if is_claim and standing in VALIDATED and has_own_test and validity in (None, UNCHECKED):
        add("VALIDITY", f"standing {standing} on an own test needs a validity that says what checked the measure")
    for form, argument in tests:
        if form == OWN and not own_path_exists(root, argument):
            add("OWN", f"own test {argument} does not exist under the root")

    if is_claim:
        for form, argument in parse_tests(fields.get(BESIDE, "")):
            if form == OWN:
                add("BESIDE", f"beside entry 'own {argument}' is a test of our own; it stands in test")
            elif form is None:
                add("BESIDE", f"beside entry {argument!r} is not `external <locator> <reading>` with the reading first-hand, abstract or relay")
        for key in BESIDE_DETAILS:
            if key in fields and BESIDE not in fields:
                add("BESIDE", f"{key} without beside")

    fit = fields.get("fit", "")
    if fit and fit not in FITS:
        add("FIT", f"fit {fit!r} is outside {', '.join(FITS)}")
    if fit == "transfer" and not fields.get("transfer"):
        add("FIT", "fit: transfer without transfer")

    review = fields.get(REVIEW)
    if is_claim and review:
        retirement = REVIEW_VERSION.fullmatch(review)
        if retirement:
            if versions.find(retirement["version"]) is None:
                add("REVIEW", f"review names {retirement['version']!r}, which no line of {versions.shown} names")
        elif ISO_DATE.fullmatch(review):
            if calendar_date(review) is None:
                add("REVIEW", f"review {review} is no calendar date")
        elif review != REVIEW_NONE:
            add("REVIEW", f"review {review!r} is not `retirement of <version>`, a date YYYY-MM-DD or `none`")
    return found


def missing_review(rule: RuleLine, versions: Versions) -> Finding | None:
    """REVIEW at a supported claim or a law without review whose scope names a version of the list."""
    fields = rule.record.fields if rule.record else {}
    standing = fields.get("standing")
    if fields.get("kind") != "claim" or standing not in REVIEWED or REVIEW in fields or SCOPE not in fields:
        return None
    named = versions.named_in(fields[SCOPE])
    if not named:
        return None
    return Finding(rule.path, rule.line, "REVIEW", f"standing {standing} on a claim whose scope names {named.name} "
                                                   "needs review, the retirement of a model version or a date")


def misplaced_in_test(rule: RuleLine) -> Finding | None:
    """BESIDE at a claim whose test holds an entry that stands in beside: at a hypothesis every external entry, since
    its test holds only a planned test of our own; at any other standing a relay, a source not yet opened."""
    fields = rule.record.fields if rule.record else {}
    if fields.get("kind") != "claim":
        return None
    forms = [form for form, _ in parse_tests(fields.get("test", ""))]
    if fields.get("standing") == "hypothesis":
        published = sum(1 for form in forms if form in EXTERNAL_READINGS)
        if not published:
            return None
        return Finding(rule.path, rule.line, "BESIDE", f"a hypothesis names {published} published source(s) in test; "
                                                       "its test holds only a planned test of our own, and a source found so far stands in beside")
    relayed = forms.count(RELAY)
    if not relayed:
        return None
    return Finding(rule.path, rule.line, "BESIDE", f"a claim names {relayed} relayed source(s) in test; "
                                                   "a source read about and not yet opened is a lead, and it stands in beside")


def unreasoned(rule: RuleLine) -> Finding | None:
    """REASON at a decision whose reason is absent or holds no calendar date."""
    fields = rule.record.fields if rule.record else {}
    if fields.get("kind") != "decision":
        return None
    reason = fields.get(REASON)
    if reason is None and SESSION_DESIGN.search(rule.text):
        message = ("the record calls its basis the session's design and gives no reason of the owner; "
                   "a decision states his motivation in reason with the date he gave it, or its rule waits for a document or a test")
    elif reason is None:
        message = "a decision without reason; it states the owner's motivation in the writer's own words with the date he gave it"
    elif not any(calendar_date(day) for day in REASON_DATE.findall(reason)):
        message = "reason holds no date YYYY-MM-DD; it states the owner's motivation with the date he gave it"
    else:
        return None
    return Finding(rule.path, rule.line, "REASON", message)


def due(rules: list[RuleLine], versions: Versions, today: date) -> list[Finding]:
    """DUE at each claim whose review date, or the retirement of whose review version, is today or earlier."""
    found = []
    for rule in rules:
        if not rule.record or rule.record.fields.get("kind") != "claim":
            continue
        review = rule.record.fields.get(REVIEW, "")
        retirement = REVIEW_VERSION.fullmatch(review)
        version = versions.find(retirement["version"]) if retirement else None
        if version and version.retired and version.retired <= today:
            message = f"{rule.id} is due to be read again: {version.name} is retired on {version.retired.isoformat()}"
        elif (term := calendar_date(review)) and term <= today:
            message = f"{rule.id} is due to be read again: its review date {term.isoformat()} has come"
        else:
            continue
        found.append(Finding(rule.path, rule.line, "DUE", message))
    return sorted(found)


def duplicates(rules: list[RuleLine]) -> list[Finding]:
    """DUP at each recorded line whose id stands on another rule line of the same directory."""
    by_key: dict[tuple[str, str], list[RuleLine]] = defaultdict(list)
    for rule in rules:
        by_key[rule.key].append(rule)
    found = []
    for rule in rules:
        others = [f"{o.path}:{o.line}" for o in by_key[rule.key] if o is not rule]
        if rule.record and others:
            found.append(Finding(rule.path, rule.line, "DUP", f"id {rule.id} also stands on {', '.join(others)}"))
    return found


def respelling_of(source: str | None) -> dict[str, str]:
    """Each British form in lower case with its American form, expanded from WORD_FAMILIES; empty when unreadable."""
    if source is None:
        return {}
    try:
        value = None
        for node in ast.parse(source).body:
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == WORD_FAMILIES for t in node.targets):
                value = ast.literal_eval(node.value)
    except (SyntaxError, ValueError, TypeError, RecursionError):
        # Respelling only narrows what counts as changed, so a list the script cannot read leaves the check as it was.
        return {}
    if not isinstance(value, (tuple, list)) or not all(
            isinstance(family, (tuple, list)) and len(family) == 3 and all(isinstance(part, str) for part in family)
            for family in value):
        return {}
    forms = {}
    for british, american, suffixes in value:
        for suffix in suffixes.split():
            suffix = "" if suffix == "-" else suffix
            forms[(british + suffix).lower()] = (american + suffix).lower()
    return forms


def respelled(text: str, respelling: dict[str, str]) -> str:
    """The text with every British form in its American form, in the case of the British form."""
    def american(match: re.Match) -> str:
        word = match.group()
        form = respelling.get(word.lower())
        if form is None:
            return word
        if word.islower():
            return form
        if word.isupper():
            return form.upper()
        if word[0].isupper() and word[1:].islower():
            return form[0].upper() + form[1:]
        return word
    return LETTER_WORD.sub(american, text) if respelling else text


def prediction(fields: dict[str, str], respelling: dict[str, str] | None = None) -> tuple[str | None, ...]:
    return tuple(" ".join(respelled(fields[key], respelling or {}).split()) if key in fields else None
                 for key in PREDICTION_FIELDS)


def predictions(current: list[RuleLine], base: list[RuleLine], base_name: str,
                respelling: dict[str, str] | None = None) -> list[Finding]:
    """PREDICTION for each claim with an own test and a standing past hypothesis whose prediction the base lacks."""
    base_records: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for rule in base:
        if rule.record:
            base_records[rule.key].append(rule.record.fields)
    found = []
    for rule in current:
        if not rule.record:
            continue
        fields = rule.record.fields
        standing = fields.get("standing", "")
        if fields.get("kind") != "claim" or not standing or standing == "hypothesis":
            continue
        if not any(form == OWN for form, _ in parse_tests(fields.get("test", ""))):
            continue
        earlier = base_records.get(rule.key, [])
        if any(prediction(b, respelling) == prediction(fields, respelling) for b in earlier):
            continue
        if not earlier:
            message = (f"{rule.id} has no record in {posixpath.dirname(rule.path) or '.'} at {base_name}; "
                       "the hypothesis with its prediction is committed first")
        else:
            now, then = prediction(fields, respelling), prediction(earlier[0], respelling)
            changed = [key for key, a, b in zip(PREDICTION_FIELDS, now, then) if a != b]
            message = f"{rule.id} differs from its record at {base_name} in {', '.join(changed)}"
        found.append(Finding(rule.path, rule.line, "PREDICTION", message))
    return found


def erasures(current: list[RuleLine], base: list[RuleLine], base_name: str) -> list[Finding]:
    """ERASED at the base position of each record that reports a test, refuted, contested or with a result, whose id is gone from its directory."""
    present = {rule.key for rule in current}
    found = []
    for rule in base:
        if not rule.record or rule.key in present:
            continue
        standing = rule.record.fields.get("standing")
        if standing in ERASABLE:
            message = f"{rule.id}, {standing} at {base_name}, has no rule line; the record of a test that went against stays"
        elif "result" in rule.record.fields:
            message = f"{rule.id}, which carries a result at {base_name}, has no rule line; the record of a run stays"
        else:
            continue
        found.append(Finding(rule.path, rule.line, "ERASED", message))
    return found


def changed_lines(current: list[RuleLine], base: list[RuleLine],
                  respelling: dict[str, str] | None = None) -> list[RuleLine]:
    respelling = respelling or {}
    base_texts: dict[tuple[str, str], set[str]] = defaultdict(set)
    for rule in base:
        base_texts[rule.key].add(respelled(rule.text, respelling))
    return [rule for rule in current if respelled(rule.text, respelling) not in base_texts.get(rule.key, ())]


def check(current: list[RuleLine], root: Path, versions: Versions, require: bool = False,
          base: list[RuleLine] | None = None, base_name: str = "HEAD",
          respelling: dict[str, str] | None = None) -> list[Finding]:
    """Every finding over the rule lines of the checked files; base is None in plain mode."""
    found: list[Finding] = []
    for rule in current:
        if rule.record:
            found += check_record(rule, root, versions)
    found += duplicates(current)
    changed_rules = changed_lines(current, base, respelling) if base is not None else []
    changed = {(rule.path, rule.line) for rule in changed_rules}
    held = [rule for rule in current if require or (rule.path, rule.line) in changed]
    found += [Finding(r.path, r.line, "NORECORD",
                      "a changed rule line without a record" if base is not None and not require else "a rule line without a record")
              for r in held if not r.record]
    found += [finding for rule in held if (finding := missing_review(rule, versions))]
    found += [finding for rule in held if (finding := misplaced_in_test(rule))]
    if base is not None:
        found += [finding for rule in changed_rules if (finding := unreasoned(rule))]
        found += predictions(current, base, base_name, respelling)
        found += erasures(current, base, base_name)
    return sorted(found)


def skipped_dir(name: str) -> bool:
    return name in SKIPPED_DIRS or name.endswith(SKIPPED_DIR_SUFFIX)


def is_map(name: str) -> bool:
    return any(fnmatchcase(name, pattern) for pattern in MAP_PATTERNS)


def discover(root: Path) -> list[Path]:
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if not skipped_dir(d))
        found += [Path(dirpath) / name for name in sorted(filenames) if is_map(name)]
    return found


def base_maps(root: Path, base_name: str) -> list[str]:
    """The root-relative paths of the maps at the base revision, the skipped directories passed over."""
    args = ("ls-tree", "-r", "-z", "--name-only", base_name)
    run = git(root, *args)
    if run.returncode != 0:
        raise git_failure(args, run)
    found = []
    for rel in run.stdout.decode("utf-8", "surrogateescape").split("\0"):
        parts = rel.split("/")
        if rel and is_map(parts[-1]) and not any(skipped_dir(d) for d in parts[:-1]):
            found.append(rel)
    return found


def renamed_files(root: Path, mode: str, base_name: str) -> list[tuple[str, str]]:
    """Every file git reports as renamed since the base: (path at the base, current path), root-relative."""
    args = ("diff", "--relative", "--name-status", "-z", "-M", "--diff-filter=R",
            *(("--cached",) if mode == "staged" else ()), base_name)
    run = git(root, *args)
    if run.returncode != 0:
        raise git_failure(args, run)
    # -z gives one rename as three fields: the status with its similarity score, the earlier path, the current path.
    fields = run.stdout.decode("utf-8", "surrogateescape").split("\0")
    return list(zip(fields[1::3], fields[2::3]))


def moved_directories(renames: list[tuple[str, str]]) -> set[tuple[str, str]]:
    """The directories that moved, read off the renamed files: (directory at the base, current directory).

    The two paths of a rename share their last components; what stands before that tail on each
    side is a directory that moved. A file whose own name changed, or one that left or entered the
    root, names no moved directory.
    """
    found = set()
    for earlier, now in renames:
        a, b = earlier.split("/"), now.split("/")
        tail = 0
        while tail < min(len(a), len(b)) and a[-1 - tail] == b[-1 - tail]:
            tail += 1
        if 0 < tail < min(len(a), len(b)):
            found.add(("/".join(a[:-tail]), "/".join(b[:-tail])))
    return found


def moved_maps(root: Path, mode: str, base_name: str, current: set[str], at_base: set[str]) -> dict[str, str]:
    """Each moved map's root-relative current path to its path at the base.

    current: the maps of the current state; at_base: the maps of the base revision. A map git
    reports as renamed is paired by git. A map git no longer pairs, its text having changed by
    more than half, is paired through its directory: when the files beside it were renamed from
    one earlier directory, its base is the map of the same name there, gone from the current state.
    """
    renames = renamed_files(root, mode, base_name)
    moved = {now: earlier for earlier, now in renames if is_map(posixpath.basename(now))}
    directories = moved_directories(renames)
    taken = set(moved.values())
    for now in sorted(current - set(moved) - at_base):
        earlier = {old + now[len(new):] for old, new in directories if now.startswith(new + "/")}
        earlier = {path for path in earlier if path in at_base and path not in current and path not in taken}
        if len(earlier) == 1:
            moved[now] = earlier.pop()
            taken.add(moved[now])
    return moved


def relative(root: Path, path: Path) -> str:
    return Path(os.path.relpath(path, root)).as_posix()


def read_file(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        raise InputError(f"cannot read {path}: {e}") from e


def git(root: Path, *args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(["git", "--no-pager", "-C", str(root), *args], capture_output=True)
    except OSError as e:
        raise InputError(f"cannot run git: {e}") from e


def git_failure(args: tuple[str, ...], run: subprocess.CompletedProcess) -> InputError:
    detail = run.stderr.decode("utf-8", "replace").strip()
    return InputError(f"git {' '.join(args)} failed: {detail}" if detail else f"git {' '.join(args)} failed")


def git_has(root: Path, spec: str) -> bool:
    """True when git resolves the spec; False when it names nothing."""
    args = ("rev-parse", "--verify", "--quiet", spec)
    run = git(root, *args)
    if run.returncode not in (0, 1):
        raise git_failure(args, run)
    return run.returncode == 0


def git_text(root: Path, spec: str) -> str:
    args = ("show", spec)
    run = git(root, *args)
    if run.returncode != 0:
        raise git_failure(args, run)
    try:
        return run.stdout.decode("utf-8")
    except UnicodeDecodeError as e:
        raise InputError(f"{spec} is not UTF-8: {e}") from e


def respelling_at(root: Path, base_name: str) -> dict[str, str]:
    """The respelling of check-spelling.py at the base revision, empty where the file is absent there."""
    spec = f"{base_name}:./{SPELLING_SCRIPT}"
    return respelling_of(git_text(root, spec) if git_has(root, spec) else None)


def load(root: Path, paths: list[Path], mode: str, base_name: str,
         discovered: bool = False) -> tuple[list[RuleLine], list[RuleLine] | None]:
    """The rule lines of the current state and, in a comparing mode, of the base state.

    discovered: the paths come from discovery, so the base listing joins them and a path the
    working tree lacks counts as empty.
    """
    if mode == "plain":
        return [rule for path in paths for rule in parse_rule_lines(relative(root, path), read_file(path))], None
    args = ("rev-parse", "--show-toplevel")
    run = git(root, *args)
    if run.returncode != 0:
        raise git_failure(args, run)
    if not git_has(root, f"{base_name}^{{commit}}"):
        raise InputError(f"{base_name} is not a revision of the repository at {root}")
    known = {relative(root, path) for path in paths}
    at_base = base_maps(root, base_name)
    moved = moved_maps(root, mode, base_name, known, set(at_base))
    if discovered:
        # The earlier name of a renamed map answers through its current name, not as a deleted map.
        answered = known | {earlier for now, earlier in moved.items() if now in known}
        paths = paths + [root / rel for rel in at_base if rel not in answered]
        paths.sort(key=lambda path: relative(root, path))
    current: list[RuleLine] = []
    base: list[RuleLine] = []
    for path in paths:
        rel = relative(root, path)
        if mode == "staged":
            text = git_text(root, f":./{rel}") if git_has(root, f":./{rel}") else ""
        elif discovered and not path.exists():
            text = ""
        else:
            text = read_file(path)
        current += parse_rule_lines(rel, text)
        spec = f"{base_name}:./{moved.get(rel, rel)}"
        # Base lines take the current path, so a record keeps its key when its directory moves.
        base += parse_rule_lines(rel, git_text(root, spec) if git_has(root, spec) else "")
    return current, base


def counts(counter: Counter, names: tuple[str, ...]) -> str:
    items = [(name, counter.get(name, 0)) for name in names]
    items += sorted((name or "(empty)", n) for name, n in counter.items() if name not in names)
    return ", ".join(f"{name} {n}" for name, n in items)


def stats(rules: list[RuleLine]) -> list[str]:
    records = [rule.record.fields for rule in rules if rule.record]
    kinds = Counter(fields.get("kind", "") for fields in records)
    standings = Counter(fields.get("standing", "") for fields in records if fields.get("kind") == "claim")
    return [
        f"records by kind: {counts(kinds, KINDS)}",
        f"claims by standing: {counts(standings, STANDINGS)}",
        f"rule lines without a record: {sum(1 for rule in rules if not rule.record)}",
    ]


def iso_day(value: str) -> date:
    day = calendar_date(value)
    if day is None:
        raise argparse.ArgumentTypeError(f"{value!r} is not a date YYYY-MM-DD")
    return day


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", default=".", help="the repository root (default: the current directory)")
    parser.add_argument("--require", action="store_true", help="every rule line must carry a record")
    parser.add_argument("--stats", action="store_true", help="print counts of records by kind and standing")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--changed", action="store_true", help="compare the working tree with --base")
    mode.add_argument("--staged", action="store_true", help="compare the index with HEAD")
    parser.add_argument("--base", metavar="REV", help="the base revision of --changed (default HEAD)")
    parser.add_argument("--today", metavar="YYYY-MM-DD", type=iso_day,
                        help="the day a term is compared with (default: the local date)")
    parser.add_argument("--versions", metavar="LIST",
                        help="the list of model versions (default: references/model-versions.md of this skill)")
    parser.add_argument("files", nargs="*", metavar="FILE", help="Markdown files to check (default: every map under the root)")
    args = parser.parse_args(argv)
    if args.base is not None and not args.changed:
        parser.error("--base takes --changed" + (", not --staged" if args.staged else ""))

    root = Path(args.root).absolute()
    if not root.is_dir():
        print(f"root {args.root} is not a directory", file=sys.stderr)
        return 2
    paths = [Path(f).absolute() for f in args.files] or discover(root)
    mode_name = "changed" if args.changed else "staged" if args.staged else "plain"
    base_name = args.base or "HEAD"
    versions_path = Path(args.versions).absolute() if args.versions else VERSIONS
    try:
        versions = parse_versions(relative(root, versions_path), read_file(versions_path))
        current, base = load(root, paths, mode_name, base_name, discovered=not args.files)
        respelling = respelling_at(root, base_name) if base is not None else {}
    except InputError as e:
        print(e, file=sys.stderr)
        return 2
    findings = check(current, root, versions, require=args.require, base=base, base_name=base_name,
                     respelling=respelling)
    for finding in findings:
        print(finding)
    for notice in due(current, versions, args.today or date.today()):
        print(notice)
    if args.stats:
        for line in stats(current):
            print(line)
    print(f"{len(findings)} error(s)")
    return 1 if findings else 0


def utf8_streams() -> None:
    """The standard streams carry UTF-8 on every platform; Python gives a pipe the system code page on Windows."""
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8")


if __name__ == "__main__":
    utf8_streams()
    sys.exit(main())
