#!/usr/bin/env python3
"""Hook entry for SubagentStop, TaskCompleted, PreCompact and SessionEnd: checkpoint every run under
the session's working directory.

The hook's JSON arrives on standard input; its `cwd` names the directory to search, and the process
working directory stands in when `cwd` is absent or not a directory. Inside a git work tree, a run
directory is one that holds `HANDOVER.md` beside a `queue.json` that git lists as tracked or as
untracked and not ignored, and whose `format` is the one scripts/queue.py writes; a directory that
merely holds the two file names is left alone. Each run directory is checkpointed with
`--commit --min-interval <n> --quiet`.

Environment:

    HANDOVER_MIN_INTERVAL   seconds between the commits of the per-agent events (default 300);
                            PreCompact and SessionEnd pass 0 and commit regardless
    HANDOVER_HOOK_COMMIT    0 refreshes the run directories without committing them

The entry prints nothing and exits 0 on every path, malformed input included, so a hook failure
never blocks the session.

Examples
--------
    echo '{"cwd": "/path/to/repo", "hook_event_name": "SessionEnd"}' | hook_checkpoint.py
"""
import importlib.util
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_MIN_INTERVAL = 300
FINAL_EVENTS = ("PreCompact", "SessionEnd")


def queue_format():
    # Loaded by path: the module's file name is also the name of a standard-library module.
    spec = importlib.util.spec_from_file_location("agent_runs_queue", os.path.join(HERE, "queue.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.FORMAT


def read_payload(text):
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return {}
    return payload if isinstance(payload, dict) else {}


def working_dir(payload):
    cwd = payload.get("cwd")
    if isinstance(cwd, str) and cwd and os.path.isdir(cwd):
        return cwd
    return os.getcwd()


def min_interval(event, environ):
    if event in FINAL_EVENTS:
        return 0
    try:
        return max(0, int(environ.get("HANDOVER_MIN_INTERVAL", DEFAULT_MIN_INTERVAL)))
    except ValueError:
        return DEFAULT_MIN_INTERVAL


def git(cwd, *args):
    return subprocess.run(["git", "-C", cwd, *args], capture_output=True, text=True)


def listed_queues(cwd):
    """Absolute paths of the queue.json files under cwd that git tracks or would track."""
    if git(cwd, "rev-parse", "--is-inside-work-tree").stdout.strip() != "true":
        return []
    # The index answers which files are tracked or not ignored without walking untracked data.
    listing = git(cwd, "ls-files", "-z", "--cached", "--others", "--exclude-standard",
                  "--", ":(glob)**/queue.json", "queue.json")
    if listing.returncode != 0:
        return []
    paths = []
    for rel in listing.stdout.split("\0"):
        path = os.path.join(cwd, rel)
        if rel and path not in paths and os.path.isfile(path):
            paths.append(path)
    return paths


def is_run_dir(queue_path, fmt):
    if not os.path.isfile(os.path.join(os.path.dirname(queue_path), "HANDOVER.md")):
        return False
    try:
        with open(queue_path, "r", encoding="utf-8") as fh:
            queue = json.load(fh)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return False
    return isinstance(queue, dict) and queue.get("format") == fmt


def checkpoint_command(run_dir, interval, environ):
    cmd = [sys.executable, os.path.join(HERE, "checkpoint.py"), "--run-dir", run_dir]
    if environ.get("HANDOVER_HOOK_COMMIT", "").strip() != "0":
        cmd.append("--commit")
    return cmd + ["--min-interval", str(interval), "--quiet"]


def main(stdin_text, environ):
    payload = read_payload(stdin_text)
    cwd = working_dir(payload)
    interval = min_interval(payload.get("hook_event_name"), environ)
    fmt = queue_format()
    for queue_path in listed_queues(cwd):
        if is_run_dir(queue_path, fmt):
            subprocess.run(checkpoint_command(os.path.dirname(queue_path), interval, environ),
                           stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


if __name__ == "__main__":
    try:
        main(sys.stdin.read(), os.environ)
    except Exception:  # noqa: BLE001 - isolation point: a hook failure must never block the session
        pass
    raise SystemExit(0)
