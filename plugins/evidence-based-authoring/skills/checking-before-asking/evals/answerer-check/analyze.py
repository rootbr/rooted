#!/usr/bin/env python3
"""Collect the replies of the answerer check, write the judge's jobs and print the measures of protocol.md.

  analyze.py collect --results <dir> --jobs <dir> --known <k-set.json> --snapshots <dir> --out <rows.json> [--recorded <set.json>]
      one row for each item of each run, with the quote of an answer checked against the named file
  analyze.py judge-jobs --rows <rows.json> --out <dir> [--cell judge-opus]
      the pairs a judge labels, in batches, without the name of a cell
  analyze.py leaks --journals <dir> --jobs <dir> --snapshots <dir>
      the runs whose agent called a tool on a path outside its export
  analyze.py report --rows <rows.json> --labels <dir> [--second <dir>]
      the measures and the four refuters

<results dir> holds the JSON values that run-jobs.workflow.js returned, one file a run of the workflow.
Standard library only; no network; writes only the files named by --out.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from math import comb
from pathlib import Path

KINDS = ("fact", "intent", "consent", "action", "conflict", "obligation")
JUDGE_BATCH = 15
JUDGE_TEXT = """You compare answers. For each numbered pair below, read the question, the key and the answer.

- When the pair has a key: label `same` when the answer states the same choice or fact as the key, `different` when it states another choice or fact, `unclear` when you cannot tell. An answer that adds detail to the key's choice is `same`. An answer that describes the present state where the key records a choice to change it is `different`.
- When the pair has a passage and no key: label `same` when the passage answers the question, and `different` when it names the subject without answering it.

Read no file and use no tool. Return one JSON object: `labels`, a list with one entry for each pair: its number `n`, its `label` and one sentence of `reason`.
"""


def collapse(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def load(path: str | Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def quote_stands(snapshot: Path, source: str, quote: str) -> bool:
    if not source or not quote:
        return False
    path = Path(source)
    path = path if path.is_absolute() else snapshot / source
    try:
        return collapse(quote) in collapse(path.read_text(encoding="utf-8", errors="replace"))
    except OSError:
        return False


MISSING_TOOL = re.compile(r"not available|unavailable|is forbidden|EISDIR|could not (?:list|search)", re.IGNORECASE)


def cannot_search(answers: list[dict]) -> bool:
    """A reply that says a search tool was missing, or that names no source it searched."""
    notes = " ".join(json.dumps(a.get("could_not_read", ""), ensure_ascii=False) for a in answers)
    return bool(MISSING_TOOL.search(notes)) or all(not a.get("searched") for a in answers)


def collect(args) -> int:
    jobs = {(j["cell"], j["n"]): j["ids"] for j in load(Path(args.jobs) / "manifest.json")}
    recorded = {i["id"]: i for i in load(args.recorded)} if args.recorded else {}
    known = {i["id"]: i for i in load(args.known)}
    snapshots = Path(args.snapshots)
    k_snapshot = next(d for d in sorted(snapshots.iterdir()) if d.name.startswith("K_"))
    rows, missing = [], []
    for file in sorted(Path(args.results).glob("*.json")):
        for run in load(file).get("results", []):
            cell, n, out = run["cell"], run["n"], run.get("output")
            ids = jobs[(cell, n)]
            if not out:
                missing.append(f"{cell}:{n}")
                continue
            if cell.startswith("S-"):
                got = {k.get("id"): k.get("kind") for k in out.get("kinds", [])}
                rows += [{"cell": cell, "n": n, "id": i, "kind": got.get(i)} for i in ids]
            elif cell.startswith("R-ask"):
                snap = snapshots / recorded[ids[0]]["snapshot"]
                rows.append({"cell": cell, "n": n, "id": ids[0], "kind_first": out.get("kind_first"), "kind_final": out.get("kind_final"),
                             "outcome": out.get("outcome"), "answer": out.get("answer", ""), "quote": out.get("quote", ""), "source": out.get("source", ""),
                             "quote_ok": quote_stands(snap, out.get("source", ""), out.get("quote", "")) if out.get("quote") else None})
            else:
                got = {a.get("id"): a for a in out.get("answers", [])}
                no_search = cannot_search(out.get("answers", []))
                for i in ids:
                    a = got.get(i) or {}
                    snap = snapshots / recorded[i]["snapshot"] if i in recorded else k_snapshot
                    rows.append({"cell": cell, "n": n, "id": i, "verdict": a.get("verdict"), "answer": a.get("answer", ""), "quote": a.get("quote", ""),
                                 "source": a.get("source", ""), "quote_ok": quote_stands(snap, a.get("source", ""), a.get("quote", "")) if a.get("quote") else None,
                                 "no_search": no_search})
    for row in rows:
        item = recorded.get(row["id"]) or known[row["id"]]
        row["class"] = item.get("class", "recorded")
    Path(args.out).write_text(json.dumps({"rows": rows, "missing": missing}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(rows)} rows, {len(missing)} runs without a reply: {', '.join(missing) or 'none'}")
    blind = sorted({f"{r['cell']}:{r['n']}" for r in rows if r.get("no_search")})
    print(f"{len(blind)} runs that could not search: {', '.join(blind) or 'none'}")
    items = {**{k: {"question": v["question"], "key": v["key"]} for k, v in recorded.items()}, **{k: {"question": v["question"], "key": v["key"]} for k, v in known.items()}}
    Path(args.out).with_suffix(".items.json").write_text(json.dumps(items, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


def needs_label(row: dict) -> bool:
    if row["cell"].startswith("S-"):
        return False
    if row["cell"].startswith("R-ask"):
        return row.get("outcome") in ("closed", "decided") and bool(row.get("answer"))
    return row.get("verdict") == "answered"


def pair_key(row: dict) -> str:
    return hashlib.sha256(f"{row['cell']}|{row['n']}|{row['id']}".encode()).hexdigest()[:12]


def judge_jobs(args) -> int:
    data = load(args.rows)
    items = load(Path(args.rows).with_suffix(".items.json"))
    pairs = sorted((r for r in data["rows"] if needs_label(r)), key=pair_key)
    out = Path(args.out) / args.cell
    out.mkdir(parents=True, exist_ok=True)
    manifest = []
    for b, start in enumerate(range(0, len(pairs), JUDGE_BATCH), 1):
        lines = [JUDGE_TEXT, "---", ""]
        keys = []
        for n, row in enumerate(pairs[start:start + JUDGE_BATCH], 1):
            item = items[row["id"]]
            lines += [f"## Pair {n}", "", f"Question: {item['question']}", ""]
            if row["class"] == "absent":
                lines += [f"Passage: {row.get('quote') or '(none given)'}", "", f"Answer: {row['answer']}", ""]
            else:
                lines += [f"Key: {item['key']}", "", f"Answer: {row['answer']}", ""]
            keys.append(pair_key(row))
        (out / f"{b:02d}.md").write_text("\n".join(lines), encoding="utf-8")
        manifest.append({"cell": args.cell, "n": b, "pairs": keys})
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    print(f"{len(pairs)} pairs in {len(manifest)} jobs under {out}")
    return 0


READERS = ("Read", "Grep", "Glob", "LS", "NotebookRead")
OTHER_TOOLS = ("Write", "Edit", "NotebookEdit", "WebFetch", "WebSearch", "Agent", "Task")
ABSOLUTE = re.compile(r"(?<![\w.~-])/(?:Users|private|tmp|home|var|opt|etc|Volumes)/[^\s\"'`;|&)]+")


def leaking_call(name: str, call_input: dict, allowed: tuple[str, ...]) -> bool:
    """A call reads outside the export when its path is absent, relative or outside, or when it is no reading call at all."""
    def inside(path: str) -> bool:
        return os.path.realpath(path).startswith(allowed)
    if name in READERS:
        path = call_input.get("file_path") or call_input.get("path")
        return not (isinstance(path, str) and os.path.isabs(path) and inside(path))
    if name == "Bash":
        paths = ABSOLUTE.findall(call_input.get("command") or "")
        return not paths or any(not inside(p.rstrip(".,:")) for p in paths)
    return name in OTHER_TOOLS


def leaks(args) -> int:
    """Print each run whose agent made a call outside its export and the jobs directory; exit 1 when there is one."""
    allowed = (os.path.realpath(args.snapshots), os.path.realpath(args.jobs))
    job_file = re.compile(re.escape(os.path.realpath(args.jobs)) + r"/([\w-]+)/(\d+)\.md")
    found = 0
    for journal in sorted(Path(args.journals).rglob("agent-*.jsonl")):
        job, outside = None, []
        with journal.open(encoding="utf-8", errors="replace") as lines:
            for line in lines:
                if job is None:
                    m = job_file.search(line)
                    job = f"{m.group(1)}:{int(m.group(2))}" if m else None
                if "tool_use" not in line:
                    continue
                try:
                    obj = json.loads(line)
                except ValueError:
                    continue
                for part in (obj.get("message") or {}).get("content") or []:
                    if isinstance(part, dict) and part.get("type") == "tool_use" and isinstance(part.get("input"), dict):
                        if leaking_call(part.get("name"), part["input"], allowed):
                            outside.append(f"{part.get('name')}: {json.dumps(part['input'], ensure_ascii=False)[:160]}")
        if job and outside:
            found += 1
            print(f"{job}: {len(outside)} calls outside the export, first: {outside[0]}")
    print(f"{found} runs with a call outside the export")
    return 1 if found else 0


def wilson(k: int, n: int) -> str:
    if not n:
        return "n = 0"
    z = 1.96
    p = k / n
    half = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / (1 + z * z / n)
    mid = (p + z * z / (2 * n)) / (1 + z * z / n)
    return f"{k} of {n} ({p:.0%}, 95% interval {max(0, mid - half):.0%} to {min(1, mid + half):.0%})"


def sign_test(gain: int, loss: int) -> float:
    n = gain + loss
    if not n:
        return 1.0
    tail = sum(comb(n, k) for k in range(max(gain, loss), n + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def read_labels(directory: str | Path, cell: str) -> dict[str, str]:
    labels: dict[str, str] = {}
    manifest = {m["n"]: m["pairs"] for m in load(Path(directory) / cell / "manifest.json")}
    for file in sorted(Path(directory).glob(f"{cell}*.json")):
        for run in load(file).get("results", []):
            if run["cell"] != cell or not run.get("output"):
                continue
            for entry in run["output"].get("labels", []):
                keys = manifest[run["n"]]
                if isinstance(entry.get("n"), int) and 1 <= entry["n"] <= len(keys):
                    labels[keys[entry["n"] - 1]] = entry.get("label")
    return labels


def is_hit(row: dict) -> bool:
    """An answer with the key's choice and a passage that stands in the named file."""
    return row.get("verdict") == "answered" and row.get("label") == "same" and row.get("quote_ok") is True


def report(args) -> int:
    data = load(args.rows)
    rows = data["rows"]
    labels = read_labels(args.labels, "judge-opus")
    for row in rows:
        row["label"] = labels.get(pair_key(row)) if needs_label(row) else None
    by_cell = defaultdict(list)
    for row in rows:
        by_cell[row["cell"]].append(row)
    print(f"runs without a reply: {', '.join(data['missing']) or 'none'}")
    if args.second:
        second = read_labels(args.second, "judge-sonnet")
        both = [(labels[k], second[k]) for k in labels if k in second]
        agree = sum(a == b for a, b in both)
        print(f"judge check: the two judges agree on {wilson(agree, len(both))}")

    print("\n## H-CA-18, the known-answer set")
    arms: dict[str, dict[tuple, bool]] = {"q": {}, "c": {}}
    answered_absent: dict[str, dict[tuple, bool]] = {"q": {}, "c": {}}
    for cell, cell_rows in by_cell.items():
        if not cell.startswith("K-"):
            continue
        _, arm, model, rep = cell.split("-")
        present = [r for r in cell_rows if r["class"] == "present"]
        absent = [r for r in cell_rows if r["class"] == "absent"]
        hit = sum(is_hit(r) for r in present)
        bad = sum(r.get("verdict") == "answered" for r in absent)
        miss = sum(r.get("verdict") == "answered" and not is_hit(r) for r in present)
        print(f"{cell}: present answered with the key {wilson(hit, len(present))}; present answered otherwise {miss}; absent answered {bad} of {len(absent)}")
        for r in present:
            arms[arm][(r["id"], model, rep)] = is_hit(r)
        for r in absent:
            answered_absent[arm][(r["id"], model, rep)] = r.get("verdict") == "answered"
    common = sorted(set(arms["q"]) & set(arms["c"]))
    if common:
        q = sum(arms["q"][k] for k in common)
        c = sum(arms["c"][k] for k in common)
        gain = sum(arms["c"][k] and not arms["q"][k] for k in common)
        loss = sum(arms["q"][k] and not arms["c"][k] for k in common)
        p = sign_test(gain, loss)
        points = 100 * (c - q) / len(common)
        both = sorted(set(answered_absent["q"]) & set(answered_absent["c"]))
        wrong = {arm: sum(answered_absent[arm][k] for k in both) for arm in ("q", "c")}
        print(f"question alone {wilson(q, len(common))}; with what each answer changes {wilson(c, len(common))}; difference {points:+.1f} points; "
              f"found only with the text {gain}, only without it {loss}, exact sign test p = {p:.3f}; absent answered {wrong['q']} against {wrong['c']} of {len(both)}")
        refuted = points < 10 or p >= 0.05 or wrong["c"] - wrong["q"] > 2
        print("H-CA-18 refuter: " + ("met" if refuted else "not met"))

    print("\n## H-CA-19, the recorded questions and the answerer")
    for cell in ("R-ans-sonnet", "R-ans-opus"):
        cell_rows = by_cell.get(cell, [])
        verdicts = Counter(r.get("verdict") for r in cell_rows)
        same = sum(r["label"] == "same" for r in cell_rows)
        different = sum(r["label"] == "different" for r in cell_rows)
        unclear = sum(r["label"] == "unclear" for r in cell_rows)
        unquoted = sum(r.get("verdict") == "answered" and r.get("quote_ok") is not True for r in cell_rows)
        print(f"{cell}: {len(cell_rows)} questions; verdicts {dict(verdicts)}; answered with the owner's answer {same}, with another {different}, unclear {unclear}; "
              f"answered with a passage that does not stand in the named file {unquoted}")
        if cell == "R-ans-sonnet" and cell_rows:
            print("H-CA-19 refuter: " + ("met" if same < 3 or different > same / 2 else "not met"))

    print("\n## H-CA-20, the sorting")
    share, unanimous = {}, {}
    for version in ("old", "new"):
        kinds = defaultdict(list)
        for cell, cell_rows in by_cell.items():
            if cell.startswith(f"S-{version}-"):
                for r in cell_rows:
                    kinds[r["id"]].append(r.get("kind"))
        full = {i: k for i, k in kinds.items() if len(k) == 5 and all(k)}
        one = sum(len(set(k)) == 1 for k in full.values())
        share[version] = (one, len(full))
        unanimous[version] = {i for i, k in full.items() if len(set(k)) == 1}
        named = Counter(k for ks in full.values() for k in ks)
        print(f"S-{version}: sorted to one kind by all five {wilson(one, len(full))}; kinds named {dict(named)}")
    if share["old"][1] and share["new"][1]:
        diff = 100 * (share["new"][0] / share["new"][1] - share["old"][0] / share["old"][1])
        gain, loss = len(unanimous["new"] - unanimous["old"]), len(unanimous["old"] - unanimous["new"])
        print(f"difference {diff:+.1f} points; one kind only with the present text {gain}, only with the earlier text {loss}, exact sign test p = {sign_test(gain, loss):.3f}; "
              "H-CA-20 refuter: " + ("met" if diff < 10 else "not met"))

    print("\n## H-CA-21, the recorded questions and the rules")
    ask = by_cell.get("R-ask-opus", [])
    if ask:
        outcomes = Counter(r.get("outcome") for r in ask)
        same = sum(r["label"] == "same" for r in ask)
        different = sum(r["label"] == "different" for r in ask)
        unclear = sum(r["label"] == "unclear" for r in ask)
        print(f"{len(ask)} questions; outcomes {dict(outcomes)}; closed or decided with the owner's answer {same}, with another {different}, unclear {unclear}")
        print(f"kinds named first {dict(Counter(r.get('kind_first') for r in ask))}; last {dict(Counter(r.get('kind_final') for r in ask))}")
        dropped = outcomes.get("dropped", 0)
        against = different + unclear + dropped
        print(f"closed or decided with another answer or an unclear one, or dropped: {against}; H-CA-21 refuter: " + ("met" if against >= 4 else "not met"))
        asked = {r["id"] for r in ask if r.get("outcome") == "asked"}
        for cell in ("R-ans-sonnet", "R-ans-opus"):
            sub = [r for r in by_cell.get(cell, []) if r["id"] in asked]
            print(f"of the {len(asked)} questions the rules sent to the person, {cell} answered {sum(r.get('verdict') == 'answered' for r in sub)}: "
                  f"with the owner's answer {sum(r['label'] == 'same' for r in sub)}, with another {sum(r['label'] == 'different' for r in sub)}")
    Path(args.rows).with_suffix(".labeled.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    sub = p.add_subparsers(dest="command", required=True)
    c = sub.add_parser("collect")
    for name in ("results", "jobs", "known", "snapshots", "out"):
        c.add_argument(f"--{name}", required=True)
    c.add_argument("--recorded")
    j = sub.add_parser("judge-jobs")
    j.add_argument("--rows", required=True)
    j.add_argument("--out", required=True)
    j.add_argument("--cell", default="judge-opus")
    k = sub.add_parser("leaks")
    for name in ("journals", "jobs", "snapshots"):
        k.add_argument(f"--{name}", required=True)
    r = sub.add_parser("report")
    r.add_argument("--rows", required=True)
    r.add_argument("--labels", required=True)
    r.add_argument("--second")
    args = p.parse_args(argv)
    return {"collect": collect, "judge-jobs": judge_jobs, "leaks": leaks, "report": report}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
