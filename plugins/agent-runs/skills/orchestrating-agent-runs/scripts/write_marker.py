#!/usr/bin/env python3
"""Write a durable, atomic completion marker for a sub-agent.

A sub-agent calls this as its FINAL action, after its output file is fully written. The marker's
presence is what certifies the task finished; because it is written last and installed atomically
(temp file in the same directory, then os.replace), a reader never sees a half-written marker and a
present `done` marker never lies about completion.

The return summary is read from stdin as a JSON object (use `<<'JSON' ... JSON` heredoc, or pipe a
file). On a failed task, pass `--status failed --error "..."` and an empty `{}` on stdin.

Two statuses are terminal: `done` (every output fully written) and `failed`. A third, `partial`, is
an advisory in-progress checkpoint: after each artifact is completely written, rewrite the marker
with `--status partial --progress <artifacts so far>`. The final `done` write replaces it. A
`partial` marker found on resume means the task was interrupted and `progress` lists exactly what
needs no redoing.

For edit-in-place work (editing long-lived shared files rather than creating new ones), record each
input's hash BEFORE the first edit with `--input-sha path=sha256` (repeatable) or
`--inputs-sha-file hashes.json` ({"path": "sha256", ...}), so resume can tell whether a shared file
changed at all and attribute the change.

Examples
--------
    python3 write_marker.py --dir run/_status --id p5--my-slug --status done \\
      --outputs permanent/my-slug.md <<'JSON'
    {"links_hints": ["a", "b"], "questions_for_user": []}
    JSON

    python3 write_marker.py --dir run/_status --id p5--my-slug --status partial \\
      --progress permanent/part-one.md permanent/part-two.md <<'JSON'
    {}
    JSON

    python3 write_marker.py --dir run/_status --id p5--my-slug --status failed \\
      --error "chapter file unreadable" <<'JSON'
    {}
    JSON
"""
import argparse
import datetime as _dt
import json
import os
import sys


def parse_args(argv=None):
    p = argparse.ArgumentParser(
        description="Atomically write a sub-agent completion marker (status JSON).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument("--dir", required=True, help="Status directory; created if missing.")
    p.add_argument("--id", required=True, help="Stable task id; also the marker filename (<id>.json).")
    p.add_argument("--status", choices=("done", "failed", "partial"), required=True)
    p.add_argument("--phase", default=None, help="Optional phase tag recorded in the marker.")
    p.add_argument("--error", default=None, help="Error detail (use with --status failed).")
    p.add_argument(
        "--outputs",
        nargs="*",
        default=[],
        help="Relative paths of the artifacts this task wrote (for resume integrity checks).",
    )
    p.add_argument(
        "--progress",
        nargs="*",
        default=[],
        help="With --status partial: relative paths of the artifacts fully written so far, "
        "in completion order.",
    )
    p.add_argument(
        "--input-sha",
        action="append",
        default=[],
        metavar="PATH=SHA256",
        help="Edit-in-place work: a shared input file's path and its sha256 as found before the "
        "first edit (repeatable).",
    )
    p.add_argument(
        "--inputs-sha-file",
        default=None,
        help='Read the pre-edit input hashes from this JSON file ({"path": "sha256", ...}).',
    )
    p.add_argument(
        "--summary-file",
        default=None,
        help="Read the return summary from this JSON file instead of stdin.",
    )
    p.add_argument(
        "--now",
        default=None,
        help="Override the written_at timestamp (ISO-8601); defaults to current UTC time.",
    )
    return p.parse_args(argv)


def _load_summary(args):
    """Return the summary object, or exit non-zero if the input is not valid JSON."""
    if args.summary_file:
        with open(args.summary_file, "r", encoding="utf-8") as fh:
            raw = fh.read()
        source = args.summary_file
    else:
        raw = sys.stdin.read()
        source = "stdin"
    raw = raw.strip()
    if not raw:
        return {}
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        sys.stderr.write(f"write_marker: summary from {source} is not valid JSON: {exc}\n")
        raise SystemExit(2)


def _load_input_shas(args):
    """Merge --input-sha pairs and --inputs-sha-file into one {path: sha256} dict."""
    shas = {}
    if args.inputs_sha_file:
        with open(args.inputs_sha_file, "r", encoding="utf-8") as fh:
            loaded = json.load(fh)
        if not isinstance(loaded, dict):
            sys.stderr.write("write_marker: --inputs-sha-file must hold a JSON object\n")
            raise SystemExit(2)
        shas.update(loaded)
    for pair in args.input_sha:
        path, sep, sha = pair.partition("=")
        if not sep or not path or not sha:
            sys.stderr.write(f"write_marker: --input-sha expects PATH=SHA256, got {pair!r}\n")
            raise SystemExit(2)
        shas[path] = sha
    for path, sha in shas.items():
        if len(sha) != 64 or any(c not in "0123456789abcdef" for c in sha.lower()):
            sys.stderr.write(f"write_marker: {path}: {sha!r} is not a sha256 hex digest\n")
            raise SystemExit(2)
    return shas


def build_marker(args, summary, now, input_shas):
    marker = {
        "task_id": args.id,
        "phase": args.phase,
        "status": args.status,
        "written_at": now,
        "outputs": list(args.outputs),
        "summary": summary,
        "error": args.error,
    }
    if args.progress:
        marker["progress"] = list(args.progress)
    if input_shas:
        marker["inputs_sha256"] = {p: s.lower() for p, s in input_shas.items()}
    return marker


def atomic_write_json(path, obj):
    """Install obj as JSON at path via temp-file-then-rename (atomic on one filesystem)."""
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    tmp = f"{path}.tmp.{os.getpid()}"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)  # atomic on POSIX same-filesystem rename


def main(argv=None):
    args = parse_args(argv)
    summary = _load_summary(args)
    input_shas = _load_input_shas(args)
    now = args.now or _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    marker = build_marker(args, summary, now, input_shas)
    path = os.path.join(args.dir, f"{args.id}.json")
    atomic_write_json(path, marker)
    sys.stderr.write(f"write_marker: wrote {args.status} marker -> {path}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
