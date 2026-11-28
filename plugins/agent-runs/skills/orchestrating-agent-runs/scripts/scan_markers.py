#!/usr/bin/env python3
"""Scan completion markers and classify a fan-out's tasks for resume.

The orchestrator runs this on resume. Given the directory of markers and the set of task ids that
were expected for a phase, it classifies every task as:

    done     - marker present, status == "done"      (recover its summary from the marker)
    failed   - marker present, status == "failed"     (surface to the user; do not blindly retry)
    partial  - marker present, status == "partial"    (interrupted mid-work; progress lists what
                                                       is already complete -> resume or re-dispatch
                                                       only the remainder)
    missing  - expected, but no marker                (never ran or interrupted before its first
                                                       checkpoint -> re-dispatch)

and reports, separately:

    stale    - marker present but NOT in the expected set (left by a prior run whose inputs changed)
    invalid  - a marker file that does not parse or lacks a usable status

The exit code is 0 only when every expected id is done and there are no invalid markers; otherwise
it is non-zero, so the scan composes into shell/automation as a gate.

Expected ids come from --expected (a file with one id per line; blank lines and `#` comments
ignored) and/or repeated --expected-id. With neither, every present marker is reported but nothing
can be classified as missing.

Examples
--------
    python3 scan_markers.py --dir run/_status --expected run/_status/p5.expected --prefix p5--
    python3 scan_markers.py --dir run/_status --expected run/_status/p5.expected --json
"""
import argparse
import json
import os
import sys


def parse_args(argv=None):
    p = argparse.ArgumentParser(
        description="Classify fan-out tasks (done/failed/missing/stale) from completion markers.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument("--dir", required=True, help="Status directory holding <id>.json markers.")
    p.add_argument(
        "--expected",
        action="append",
        default=[],
        help="File with expected ids, one per line (repeatable). '#' comments and blanks ignored.",
    )
    p.add_argument("--expected-id", action="append", default=[], help="An expected id (repeatable).")
    p.add_argument(
        "--prefix",
        default=None,
        help="Only consider markers whose id starts with this prefix (scope to one phase).",
    )
    p.add_argument("--json", action="store_true", help="Emit the classification as JSON.")
    return p.parse_args(argv)


def load_expected(args):
    ids = list(args.expected_id)
    for path in args.expected:
        with open(path, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line and not line.startswith("#"):
                    ids.append(line)
    # preserve order, drop duplicates
    seen, ordered = set(), []
    for i in ids:
        if i not in seen:
            seen.add(i)
            ordered.append(i)
    return ordered


def read_markers(status_dir, prefix):
    """Return (markers_by_id, invalid_ids). markers_by_id maps id -> parsed marker dict."""
    markers, invalid = {}, []
    if not os.path.isdir(status_dir):
        return markers, invalid
    for name in sorted(os.listdir(status_dir)):
        if not name.endswith(".json"):
            continue
        task_id = name[: -len(".json")]
        if prefix and not task_id.startswith(prefix):
            continue
        path = os.path.join(status_dir, name)
        try:
            with open(path, "r", encoding="utf-8") as fh:
                obj = json.load(fh)
            status = obj.get("status")
            if status not in ("done", "failed", "partial"):
                invalid.append(task_id)
                continue
            markers[task_id] = obj
        except (json.JSONDecodeError, OSError):
            invalid.append(task_id)
    return markers, invalid


def classify(expected, markers):
    expected_set = set(expected)
    done, failed, partial, missing, stale = [], [], [], [], []
    for task_id in expected:  # ordered by the expected list
        marker = markers.get(task_id)
        if marker is None:
            missing.append(task_id)
        elif marker["status"] == "done":
            done.append(task_id)
        elif marker["status"] == "partial":
            partial.append(task_id)
        else:
            failed.append(task_id)
    for task_id in sorted(markers):
        if task_id not in expected_set:
            stale.append(task_id)
    return {"done": done, "failed": failed, "partial": partial, "missing": missing, "stale": stale}


def render_report(buckets, invalid, have_expected, markers):
    lines = []
    n = {k: len(v) for k, v in buckets.items()}
    if have_expected:
        total = n["done"] + n["failed"] + n["partial"] + n["missing"]
        lines.append(
            f"Expected {total}: {n['done']} done, {n['failed']} failed, "
            f"{n['partial']} partial, {n['missing']} missing."
        )
    else:
        lines.append(
            f"{n['done']} done, {n['failed']} failed, {n['partial']} partial markers present "
            "(no expected set given)."
        )
    if buckets["missing"]:
        lines.append("MISSING (re-dispatch — never ran or interrupted before its first checkpoint):")
        lines += [f"  - {i}" for i in buckets["missing"]]
    if buckets["partial"]:
        lines.append("PARTIAL (interrupted mid-work; progress lists what needs no redoing):")
        for i in buckets["partial"]:
            progress = markers.get(i, {}).get("progress") or []
            lines.append(f"  - {i} ({len(progress)} artifact(s) recorded complete)")
    if buckets["failed"]:
        lines.append("FAILED (surface to the user; retry only if the input is fixable):")
        lines += [f"  - {i}" for i in buckets["failed"]]
    if buckets["stale"]:
        lines.append("STALE (marker present but not expected — prior run, review):")
        lines += [f"  - {i}" for i in buckets["stale"]]
    if invalid:
        lines.append("INVALID (unparseable or no status — treat as not done):")
        lines += [f"  - {i}" for i in invalid]
    return "\n".join(lines)


def main(argv=None):
    args = parse_args(argv)
    expected = load_expected(args)
    markers, invalid = read_markers(args.dir, args.prefix)
    buckets = classify(expected, markers)

    if args.json:
        out = dict(buckets)
        out["invalid"] = invalid
        out["progress"] = {
            i: (markers.get(i, {}).get("progress") or []) for i in buckets["partial"]
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(render_report(buckets, invalid, have_expected=bool(expected), markers=markers))

    complete = (
        not buckets["missing"] and not buckets["failed"] and not buckets["partial"] and not invalid
    )
    return 0 if complete else 1


if __name__ == "__main__":
    raise SystemExit(main())
