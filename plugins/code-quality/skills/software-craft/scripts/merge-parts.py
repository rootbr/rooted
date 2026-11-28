#!/usr/bin/env python3
"""Join the outputs of a review workflow run in parts (scripts/craft-review-workflow.js with
`part: {index, of}`).

Usage:
  merge-parts.py --stage find   --out craft/raw.json      <find-part output.json> ...
  merge-parts.py --stage verify --out craft/verdicts.json <verify-part output.json> ...

A part output is the Workflow tool's task output (its `result`) or the result object itself.
Stage find concatenates the parts' raw entries into one array for `bundle-run.py --stage
aggregate --raw`, not-run entries included; stage verify joins the parts' verified findings,
re-sorts them by their ids, recomputes the tally the whole-run workflow reports and lists the
findings' not-run marks in `not_run`.

Inputs are joined in their order, and a finding of an id an earlier input holds replaces it, so
the output of a run with `only` laid over craft/verdicts.json replaces just the findings it ran:
  merge-parts.py --stage verify --out craft/verdicts.json craft/verdicts.json <only-run output.json>
Two inputs without `only` that name one part index stop the join. A finding with a not-run mark,
or without a verdict, counts as unsettled and in no verdict count. Standard library only."""
import json
import os
import sys


def load(path):
    with open(path, encoding="utf-8") as fh:
        d = json.load(fh)
    return d.get("result", d) if isinstance(d, dict) else d


def disposition_counts(findings):
    tally = {"confirmed": 0, "rejected": 0, "downgraded": 0, "upgraded": 0, "modified": 0, "restored": 0, "uncertain": 0, "unsettled": 0}
    for f in findings:
        v = f.get("verdict")
        if f.get("not_run") or not v:
            tally["unsettled"] += 1
            continue
        key = (v.get("verdict") or "").lower()
        tally[key] = tally.get(key, 0) + 1
        r = f.get("ruling") or {}
        if r.get("ruling") == "refuted":
            tally["restored"] += 1
        if r.get("ruling") == "uncertain":
            tally["uncertain"] += 1
    return tally


def id_key(f):
    rid, _, n = (f.get("id") or "").rpartition(".")
    return (rid, int(n) if n.isdigit() else 0)


def joined_findings(parts):
    """The parts' findings, a later input's finding of an id replacing an earlier one's."""
    by_id = {}
    for number, part in enumerate(parts):
        for position, f in enumerate(part.get("findings") or []):
            by_id[f.get("id") or (number, position)] = f
    return list(by_id.values())


def not_run_of(findings):
    return [{"stage": f["not_run"].get("stage"), "label": f["not_run"].get("label"), "id": f.get("id")}
            for f in findings if f.get("not_run")]


def options(argv):
    opts = {"stage": None, "out": None}
    paths = []
    i = 0
    while i < len(argv):
        if argv[i] in ("--stage", "--out") and i + 1 < len(argv):
            opts[argv[i][2:]] = argv[i + 1]
            i += 2
        else:
            paths.append(argv[i])
            i += 1
    if opts["stage"] not in ("find", "verify") or not opts["out"] or not paths:
        sys.exit(__doc__)
    return opts, paths


def check_part_indexes(paths, parts):
    """Stops the join at a part index two inputs without `only` both name."""
    seen = set()
    for p, part in zip(paths, parts):
        if part.get("only"):
            continue
        key = (part.get("part") or {}).get("index")
        if key in seen:
            sys.exit(f"merge-parts: part {key} appears twice ({p})")
        seen.add(key)


def find_output(parts):
    raw = []
    for part in parts:
        raw.extend(part.get("raw") or [])
    return raw, f"{len(raw)} finder result(s), {sum(len(r.get('findings') or []) for r in raw)} raw finding(s)"


def verify_output(parts):
    findings = joined_findings(parts)
    findings.sort(key=id_key)
    tally = disposition_counts(findings)
    unregistered = sorted({t for part in parts for t in (part.get("unregistered_types") or [])})
    out = {"stage": "verify", "findings": findings, "conflicts": parts[0].get("conflicts") or [], "tally": tally,
           "not_run": not_run_of(findings), "unregistered_types": unregistered,
           "agents_run": sum(int(part.get("agents_run") or 0) for part in parts), "inventory": parts[0].get("inventory"),
           "parts": len(parts)}
    return out, f"{len(findings)} finding(s), tally {tally}"


def main(argv):
    opts, paths = options(argv)
    parts = [load(p) for p in paths]
    check_part_indexes(paths, parts)
    out, summary = find_output(parts) if opts["stage"] == "find" else verify_output(parts)
    os.makedirs(os.path.dirname(os.path.abspath(opts["out"])), exist_ok=True)
    with open(opts["out"], "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print(f"{opts['out']}: {len(parts)} part(s), {summary}")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
