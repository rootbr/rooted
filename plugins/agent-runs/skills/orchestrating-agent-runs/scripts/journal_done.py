#!/usr/bin/env python3
"""Map a workflow journal to the results its finished agents returned.

A Workflow run's `journal.jsonl` holds one `started` record per agent call (`key`, `agentId`,
`label`, `phase`) and one `result` record per finished call (`key`, `agentId`, `result`). This
script prints `{label: result}` for every call whose result is present and not null, so a
continuation script can take it as `args.done` and skip those units. A null result is an agent a
limit or a kill ended; an open call (started, no result) is one in flight or lost; both are left
out, and the counts go to stderr.

A result that is a bare string is usually a refusal or a free-text answer where a JSON object was
expected (an agent resumed after an operator's status question refuses its task); `--drop-strings`
leaves such results out, `--drop <label>` leaves out a named one.

The journal layout belongs to Claude Code and may change between its releases. A journal file that
holds lines but no `started` record with a `key` is not read as an empty run: the script prints
nothing on stdout, names the file on stderr and exits 2. A file without any line counts zero
started and exits 0.

Examples
--------
    journal_done.py journal.jsonl --wrap done > args.json
    journal_done.py work/topic/.state/journals/topic-a.journal.jsonl.gz --phase Draft --drop-strings
"""
import argparse
import gzip
import json
import sys


def parse_args(argv=None):
    p = argparse.ArgumentParser(
        description="Print {label: result} for the finished agents of a workflow journal.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument("journals", nargs="+", help="journal.jsonl files, plain or gzipped; later files win per label")
    p.add_argument("--by", choices=("label", "key"), default="label", help="Map key: the agent's label (default) or its call key.")
    p.add_argument("--phase", action="append", default=[], help="Keep only calls of this phase (repeatable).")
    p.add_argument("--drop", action="append", default=[], metavar="LABEL", help="Leave this label out (repeatable).")
    p.add_argument("--drop-strings", action="store_true", help="Leave out results that are bare strings.")
    p.add_argument("--wrap", default=None, metavar="KEY", help="Print {KEY: {...}} instead of the bare map.")
    p.add_argument("--indent", type=int, default=2)
    return p.parse_args(argv)


class UnreadableJournal(ValueError):
    """A journal file holds lines but no `started` record with a `key`."""

    def __init__(self, path):
        super().__init__(f"{path}: lines but no started record; this journal's layout is not the one the script reads")
        self.path = path


def read_records(path):
    """Return (records, line_count): the JSON objects of the file and its non-blank lines."""
    records, lines = [], 0
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            lines += 1
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(rec, dict):
                records.append(rec)
    return records, lines


def collect(paths, by="label", phases=(), drop=(), drop_strings=False):
    """Return (done_map, counts). counts: started, done, failed, open, strings_dropped, dropped.

    Raises UnreadableJournal for the first file that holds lines but no `started` record with a `key`.
    """
    started, results = {}, {}
    for path in paths:
        records, lines = read_records(path)
        file_started = 0
        for rec in records:
            t = rec.get("type")
            if t == "started" and "key" in rec:
                started[rec["key"]] = {"label": rec.get("label"), "phase": rec.get("phase")}
                file_started += 1
            elif t == "result" and "key" in rec:
                results[rec["key"]] = rec.get("result")
        if lines and not file_started:
            raise UnreadableJournal(path)
    counts = {"started": len(started), "done": 0, "failed": 0, "open": 0, "strings_dropped": 0, "dropped": 0}
    done = {}
    phases, drop = set(phases), set(drop)
    for key, meta in started.items():
        if phases and meta.get("phase") not in phases:
            continue
        if key not in results:
            counts["open"] += 1
            continue
        result = results[key]
        if result is None:
            counts["failed"] += 1
            continue
        name = (meta.get("label") or key) if by == "label" else key
        if name in drop:
            counts["dropped"] += 1
            continue
        if drop_strings and isinstance(result, str):
            counts["strings_dropped"] += 1
            continue
        counts["done"] += 1
        done[name] = result
    return done, counts


def main(argv=None):
    args = parse_args(argv)
    try:
        done, counts = collect(args.journals, args.by, args.phase, args.drop, args.drop_strings)
    except UnreadableJournal as err:
        sys.stderr.write(f"journal_done: {err}\n")
        return 2
    out = {args.wrap: done} if args.wrap else done
    print(json.dumps(out, ensure_ascii=False, indent=args.indent))
    sys.stderr.write(
        "journal_done: {started} started, {done} done, {failed} failed (null result), {open} open, "
        "{strings_dropped} strings dropped, {dropped} dropped by name\n".format(**counts)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
