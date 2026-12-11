#!/usr/bin/env python3
"""Select the craft cards a developer dispatch carries: per step, the eligible cards whose triggers
match the write zone or the given texts, ranked and capped, printed as a Markdown block or as JSON.

Usage:  python3 select-cards.py --step <step> [--step <step> ...] [--cards-dir <dir> ...]
            [--zone <path> ...] [--text <file> ...] [--applies-to <facet> ...]
            [--include <RULE_ID> ...] [--cap <N>] [--format block|json]

Each --cards-dir adds a corpus; without one the universal corpus is read. A card is eligible for a
step when its step list holds the step. A card of a language corpus, whose applies_to carries a
language, is eligible only for a language the zone shows or an --applies-to names; the other
applies_to facets (tests, public-api, prose, ...) exclude no card, as the review pre-pass dispatches
by triggers and language alone and leaves the facet to the triggers. The zone shows a language by
the extension of a --zone path, a path that does not exist included, or of a file a --zone directory
holds.

A card matches by its triggers. A regular expression matches a line of a --zone file or of a --text
file; a --zone directory is walked for the files the review pre-pass reads, which leaves out
vendored, lock, generated, minified and unknown-language files. `signal:added_file` matches a --zone
path that does not exist yet and `signal:test_file` a zone path the pre-pass counts as a test file;
no other signal is measured. A card counts each matched line once, and a matched signal counts its
path as one line.

The steps are taken in the order given. At each step the matched cards not selected at an earlier
step are ranked by their distinct matched lines, then severity_default (critical, major, minor,
suggestion), then rule_id by prefix and number. Every matched card of severity critical is selected,
and the others fill the step up to --cap (default 20) by rank: a broad trigger outranks a narrow one
on line count, and the cap never drops a critical card for it. An
--include card is always selected, outside the cap: at the first given step its step list holds,
else at the first step given; it counts among that step's matched cards. A step's `matched` counts
the cards the step could select, `cut` those the cap left out; a step with none prints
`## Cards: <step> — none matched`.

Output, --format block (default), per step:
  ## Cards: <step> — <selected> of <matched> matched, <cut> cut
  ### <RULE_ID> · <title>
  path: <absolute card path>
  Thesis: <the card's Thesis block>
  Limits: <the card's Limits block>
--format json: {"steps": {"<step>": {"matched": N, "cut": N, "cards": [{"rule_id", "title", "path",
"thesis", "limits"}]}}}, the steps in the order given. Thesis and Limits carry the card's whole
`## Thesis` and `## Limits` blocks, every paragraph, since a later Limits paragraph states a scope
the rule does not reach.

Exit status 0; 1 when an --include id is held by no corpus, named on stderr while the selection is
still printed; 2 on a usage error, a missing cards directory, an unreadable --zone or --text file, or
a rule_id two cards hold. Language detection, the test-file pattern and the walk's deny-list are
static-craft.py's (language_of, kind_of, deny_reason, VENDORED_DIRS). Reads only the cards and the
named files; writes nothing; no network; standard library only; the same inputs give the same output.
"""
import argparse
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cardlib import (APPLIES_TO, SEVERITIES, STEPS, body_blocks, is_signal, language_of_card,  # noqa: E402
                     read_card, signal_name)

DEFAULT_CARDS = os.path.normpath(os.path.join(HERE, "..", "references", "craft-cards"))
DEFAULT_CAP = 20
UNIVERSAL = "universal"
ADDED_FILE, TEST_FILE = "added_file", "test_file"
RULE_ID = re.compile(r"([A-Z]+)-(\d+)$")
FORMATS = ("block", "json")


def _static_craft():
    """The review pre-pass module, whose language, test-file and deny-list helpers the walk shares."""
    spec = importlib.util.spec_from_file_location("static_craft", os.path.join(HERE, "static-craft.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SC = _static_craft()
PRUNED_DIRS = {d.rstrip("/") for d in SC.VENDORED_DIRS}


class InputError(Exception):
    """An input the selection cannot read: exit status 2."""


def load_cards(cards_dirs, on_skip=lambda message: None):
    """The cards of every directory, each read once with its absolute path; a card that does not
    parse is passed to `on_skip` and skipped, and a rule_id two cards hold raises InputError."""
    cards, seen = [], {}
    for cards_dir in dict.fromkeys(os.path.realpath(d) for d in cards_dirs):
        if not os.path.isdir(cards_dir):
            raise InputError(f"no cards directory at {cards_dir}")
        for name in sorted(os.listdir(cards_dir)):
            if not name.endswith(".md"):
                continue
            rec, err = read_card(os.path.join(cards_dir, name))
            if err:
                on_skip(f"card {name} skipped: {err}")
                continue
            rec["path"] = os.path.abspath(rec["path"])
            if rec["rule_id"] in seen:
                raise InputError(f"rule_id {rec['rule_id']} is held by {seen[rec['rule_id']]} and {rec['path']}")
            seen[rec["rule_id"]] = rec["path"]
            cards.append(rec)
    return cards


def read_text(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            return handle.read()
    except OSError as error:
        raise InputError(f"cannot read {path}: {error}") from error


def is_test_path(path):
    return SC.kind_of(path.replace(os.sep, "/"), SC.language_of(path)) == "test"


def walk(directory):
    """[(path, text)] of the files under the directory the review pre-pass reads, in path order;
    vendored directories are not entered."""
    found = []
    for root, dirs, files in os.walk(directory):
        dirs[:] = sorted(d for d in dirs if d not in PRUNED_DIRS)
        for name in sorted(files):
            path = os.path.join(root, name)
            rel = os.path.relpath(path, directory).replace(os.sep, "/")
            if SC.deny_reason(rel, None) is not None:
                continue
            try:
                text = read_text(path)
            except InputError:
                continue
            if SC.deny_reason(rel, text) is None:
                found.append((path, text))
    return found


def read_zone(zone_paths):
    """The zone: the files whose lines the triggers search, the languages it shows, and the paths
    each file-level signal matches."""
    files, languages, signals = [], set(), {ADDED_FILE: [], TEST_FILE: []}
    for zone in zone_paths:
        if os.path.isdir(zone):
            members = walk(zone)
        elif os.path.exists(zone):
            members = [(zone, read_text(zone))]
        else:
            members = []
            signals[ADDED_FILE].append(zone)
            if is_test_path(zone):
                signals[TEST_FILE].append(zone)
            languages.add(SC.language_of(zone))
        for path, text in members:
            files.append((path, text))
            languages.add(SC.language_of(path))
            if is_test_path(path):
                signals[TEST_FILE].append(path)
    languages.discard(None)
    return files, languages, signals


def eligible(card, step, languages, facets):
    if step not in card["step"]:
        return False
    language = language_of_card(card)
    return language is None or language in languages or language in facets


def matched_lines(cards, sources, signals):
    """{rule_id: number of distinct matched lines} of the cards over the sources' lines, each line
    searched once per distinct pattern, plus one per path a card's file-level signal matches."""
    where = {}
    for index, (_path, text) in enumerate(sources):
        for number, line in enumerate(text.splitlines(), 1):
            where.setdefault(line, []).append((index, number))
    hits_of_pattern = {}
    counts = {}
    for card in cards:
        hits = set()
        for trigger in card["triggers"]:
            if is_signal(trigger):
                hits.update(("signal", path) for path in signals.get(signal_name(trigger), ()))
                continue
            if trigger not in hits_of_pattern:
                pattern = re.compile(trigger)
                hits_of_pattern[trigger] = [key for line, keys in where.items() if pattern.search(line) for key in keys]
            hits.update(hits_of_pattern[trigger])
        counts[card["rule_id"]] = len(hits)
    return counts


def rank_key(card, lines):
    found = RULE_ID.match(card["rule_id"])
    order = (found.group(1), int(found.group(2))) if found else (card["rule_id"], 0)
    return -lines.get(card["rule_id"], 0), SEVERITIES.index(card["severity_default"]), order


def select(cards, steps, zone=(), texts=(), facets=(), include=(), cap=DEFAULT_CAP):
    """The selection as {"steps": {step: {"matched", "cut", "cards": [card records]}}} and the --include
    ids no card holds. `texts` are (path, text) pairs; `zone` the --zone paths."""
    steps = list(dict.fromkeys(steps))
    facets = set(facets)
    files, languages, signals = read_zone(zone)
    by_id = {card["rule_id"]: card for card in cards}
    unknown = [rule_id for rule_id in dict.fromkeys(include) if rule_id not in by_id]
    included = [by_id[rule_id] for rule_id in dict.fromkeys(include) if rule_id in by_id]
    candidates = [c for c in cards if any(eligible(c, step, languages, facets) for step in steps)]
    lines = matched_lines(list({c["rule_id"]: c for c in candidates + included}.values()), files + list(texts), signals)
    home = {card["rule_id"]: next((s for s in steps if s in card["step"]), steps[0]) for card in included}
    chosen, result = set(), {"steps": {}}
    for step in steps:
        forced = [c for c in included if home[c["rule_id"]] == step and c["rule_id"] not in chosen]
        forced_ids = {c["rule_id"] for c in forced}
        pool = [c for c in candidates if lines[c["rule_id"]] and c["rule_id"] not in chosen
                and c["rule_id"] not in forced_ids and eligible(c, step, languages, facets)]
        pool.sort(key=lambda c: rank_key(c, lines))
        critical = [c for c in pool if c["severity_default"] == "critical"]
        rest = [c for c in pool if c["severity_default"] != "critical"]
        picked = sorted(forced + critical + rest[:max(cap - len(critical), 0)], key=lambda c: rank_key(c, lines))
        chosen.update(c["rule_id"] for c in picked)
        matched = len(pool) + len(forced)
        result["steps"][step] = {"matched": matched, "cut": matched - len(picked), "cards": picked}
    return result, unknown


def card_record(card):
    blocks = body_blocks(read_text(card["path"]))
    return {"rule_id": card["rule_id"], "title": card["title"], "path": card["path"],
            "thesis": blocks.get("Thesis", ""), "limits": blocks.get("Limits", "")}


def render(result, fmt):
    steps = {step: dict(entry, cards=[card_record(c) for c in entry["cards"]]) for step, entry in result["steps"].items()}
    if fmt == "json":
        return json.dumps({"steps": steps}, indent=1, ensure_ascii=False) + "\n"
    out = []
    for step, entry in steps.items():
        if not entry["matched"]:
            out.append(f"## Cards: {step} — none matched\n")
            continue
        out.append(f"## Cards: {step} — {len(entry['cards'])} of {entry['matched']} matched, {entry['cut']} cut")
        for card in entry["cards"]:
            out.append(f"### {card['rule_id']} · {card['title']}\npath: {card['path']}\n"
                       f"Thesis: {card['thesis']}\nLimits: {card['limits']}\n")
    return "\n".join(out)


def parse_args(argv):
    parser = argparse.ArgumentParser(prog="select-cards.py", description=__doc__.split("\n\n")[0])
    parser.add_argument("--step", action="append", required=True, choices=STEPS)
    parser.add_argument("--cards-dir", action="append", default=[])
    parser.add_argument("--zone", action="append", default=[])
    parser.add_argument("--text", action="append", default=[])
    parser.add_argument("--applies-to", action="append", default=[], choices=APPLIES_TO)
    parser.add_argument("--include", action="append", default=[])
    parser.add_argument("--cap", type=int, default=DEFAULT_CAP)
    parser.add_argument("--format", choices=FORMATS, default="block")
    opts = parser.parse_args(argv)
    if opts.cap < 0:
        parser.error("--cap must be 0 or more")
    return opts


def warn(message):
    print(f"select-cards: {message}", file=sys.stderr)


def main(argv):
    opts = parse_args(argv)
    try:
        cards = load_cards(opts.cards_dir or [DEFAULT_CARDS], warn)
        texts = [(path, read_text(path)) for path in opts.text]
        result, unknown = select(cards, opts.step, opts.zone, texts, opts.applies_to, opts.include, opts.cap)
        sys.stdout.write(render(result, opts.format))
    except InputError as error:
        warn(str(error))
        return 2
    if unknown:
        warn(f"no card holds the --include id {', '.join(unknown)}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
