#!/usr/bin/env python3
"""The queue of a long run: its units, their states, and the cap on active ones.

`queue.json` in the run directory is the one place that says what is launched next; the
orchestrator reads it at every check-in and a new session reads it first. States:

    pending  - not launched
    running  - launched; `wf` or `task` names the run
    cut      - launched and ended by a limit, a kill or a session end; continued from its journal
    failed   - ran and failed on its input; surfaced to the operator, not relaunched by default
    done     - its product is written

A unit may wait for others: `add <id> --after <id>` records each unit it waits for in its `after`
list, an edge of the run's dependency graph, and refuses a unit the queue does not hold yet, so the
edges point only to units queued earlier and form no cycle.

`next` prints the ids to launch now: the first pending units in order whose `after` units are all
done, as many as the cap leaves free after the running ones. A cap of 0 is the pause: nothing is
printed.

A queue this script creates carries `"format": "agent-runs-queue-1"`, and every later write keeps
it; the checkpoint hook acts only on a run directory whose queue names that format. A queue file
without the field still loads.

Every command that writes holds an exclusive advisory lock on the run directory from its read of
`queue.json` to its write, so a concurrent checkpoint or queue command neither overwrites its change
nor loses its own; where `fcntl` is unavailable the commands run without the lock.

Examples
--------
    queue.py work/topic/.state/queue.json init --cap 2
    queue.py work/topic/.state/queue.json add topic-a topic-b topic-c
    queue.py work/topic/.state/queue.json add topic-merge --after topic-a --after topic-b
    queue.py work/topic/.state/queue.json next
    queue.py work/topic/.state/queue.json set topic-a running --wf wf_123 --task t_456
    queue.py work/topic/.state/queue.json set topic-a done
    queue.py work/topic/.state/queue.json cap 0
"""
import argparse
import contextlib
import datetime as _dt
import json
import os
import sys

try:
    import fcntl
except ImportError:  # a platform without advisory locks: writers run unlocked
    fcntl = None

FORMAT = "agent-runs-queue-1"
STATES = ("pending", "running", "cut", "failed", "done")
ACTIVE = ("running",)
WRITING_COMMANDS = ("init", "add", "set", "cap")


def now():
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


@contextlib.contextmanager
def locked(queue_path):
    """Hold the exclusive advisory lock of the run directory that holds queue_path; blocks until free.

    The lock is taken on the directory itself, so no lock file appears in the directory a
    checkpoint commits. The directory must exist. Without `fcntl`, and on a file system that
    refuses the lock, the block runs unlocked.
    """
    if fcntl is None:
        yield
        return
    fd = os.open(os.path.dirname(os.path.abspath(queue_path)), os.O_RDONLY)
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
        except OSError:  # a file system without advisory locks: the writer runs unlocked
            pass
        yield
    finally:
        os.close(fd)  # closing the descriptor releases the lock


def load(path):
    if not os.path.exists(path):
        return {"format": FORMAT, "cap": 1, "units": []}
    with open(path, "r", encoding="utf-8") as fh:
        q = json.load(fh)
    q.setdefault("cap", 1)
    q.setdefault("units", [])
    return q


def save(path, q):
    tmp = f"{path}.tmp.{os.getpid()}"
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(q, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, path)


def find(q, unit_id):
    for u in q["units"]:
        if u["id"] == unit_id:
            return u
    return None


def counts(q):
    c = {s: 0 for s in STATES}
    for u in q["units"]:
        c[u.get("state", "pending")] += 1
    return c


def next_ids(q):
    active = sum(1 for u in q["units"] if u.get("state") in ACTIVE)
    free = max(0, int(q.get("cap", 0)) - active)
    done = {u["id"] for u in q["units"] if u.get("state") == "done"}
    ready = [u["id"] for u in q["units"] if u.get("state") == "pending" and all(a in done for a in u.get("after", []))]
    return ready[:free]


def cmd_init(q, args):
    q["format"] = FORMAT
    q["cap"] = args.cap
    return q


def cmd_add(q, args):
    after = list(dict.fromkeys(args.after or []))
    unknown = [a for a in after if find(q, a) is None]
    if unknown:
        sys.stderr.write(f"queue: --after names {', '.join(unknown)}, not queued before this command\n")
        raise SystemExit(2)
    for unit_id in args.ids:
        if find(q, unit_id) is not None:
            sys.stderr.write(f"queue: {unit_id} already queued\n")
            continue
        unit = {"id": unit_id, "state": "pending"}
        if after:
            unit["after"] = after
        if args.note:
            unit["note"] = args.note
        q["units"].append(unit)
    return q


def cmd_set(q, args):
    u = find(q, args.id)
    if u is None:
        sys.stderr.write(f"queue: {args.id} is not queued\n")
        raise SystemExit(2)
    u["state"] = args.state
    if args.wf:
        u["wf"] = args.wf
    if args.task:
        u["task"] = args.task
    if args.note:
        u["note"] = args.note
    if args.state == "running":
        u["launched"] = now()
        u.pop("ended", None)
    elif args.state in ("cut", "failed", "done"):
        u["ended"] = now()
    return q


def cmd_cap(q, args):
    q["cap"] = args.cap
    return q


def cmd_next(q, args):
    for unit_id in next_ids(q):
        print(unit_id)
    return None


def cmd_show(q, args):
    if args.json:
        print(json.dumps({"cap": q["cap"], "counts": counts(q), "next": next_ids(q), "units": q["units"]}, ensure_ascii=False, indent=2))
        return None
    c = counts(q)
    print(f"cap {q['cap']}; " + ", ".join(f"{c[s]} {s}" for s in STATES) + f"; next: {' '.join(next_ids(q)) or '-'}")
    for u in q["units"]:
        extra = " ".join(f"{k}={u[k]}" for k in ("wf", "task", "launched", "ended") if k in u)
        if u.get("after"):
            extra += f" after={','.join(u['after'])}"
        agents = u.get("agents")
        if agents:
            extra += f" agents={agents.get('done', 0)}/{agents.get('failed', 0)}/{agents.get('open', 0)}"
        print(f"  {u['id']:40} {u.get('state', 'pending'):8} {extra}".rstrip())
    return None


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Queue of a long run.", formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    p.add_argument("path", help="queue.json")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("init", help="create the queue with a cap"); s.add_argument("--cap", type=int, required=True); s.set_defaults(fn=cmd_init)
    s = sub.add_parser("add", help="append pending units in order"); s.add_argument("ids", nargs="+"); s.add_argument("--note")
    s.add_argument("--after", action="append", metavar="ID", help="a queued unit the added units wait for; repeatable"); s.set_defaults(fn=cmd_add)
    s = sub.add_parser("set", help="set a unit's state"); s.add_argument("id"); s.add_argument("state", choices=STATES)
    s.add_argument("--wf"); s.add_argument("--task"); s.add_argument("--note"); s.set_defaults(fn=cmd_set)
    s = sub.add_parser("cap", help="set the cap on active units; 0 pauses"); s.add_argument("cap", type=int); s.set_defaults(fn=cmd_cap)
    s = sub.add_parser("next", help="print the ids to launch now"); s.set_defaults(fn=cmd_next)
    s = sub.add_parser("show", help="print the queue"); s.add_argument("--json", action="store_true"); s.set_defaults(fn=cmd_show)
    return p.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if args.cmd not in WRITING_COMMANDS:
        args.fn(load(args.path), args)
        return 0
    os.makedirs(os.path.dirname(os.path.abspath(args.path)), exist_ok=True)
    with locked(args.path):
        updated = args.fn(load(args.path), args)
        if updated is not None:
            save(args.path, updated)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
