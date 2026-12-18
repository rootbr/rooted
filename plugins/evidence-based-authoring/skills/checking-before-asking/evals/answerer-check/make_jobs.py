#!/usr/bin/env python3
"""Write the job files of the answerer check: one Markdown file for each agent run.

Reads the known-answer set, a set of recorded questions when one is given, the definition of the agent
question-answerer, SKILL.md of the skill at the working tree and at the base revision, and writes
<out>/<cell>/<nn>.md with <out>/manifest.json. Without --recorded it writes the cells of the known-answer set alone.
The order of the questions and the batches depends on the ids alone, so two runs write the same files.

Usage:
  make_jobs.py --root <repository> --known <k-set.json> --snapshots <dir> --out <dir>
               [--recorded <set.json> --base <revision of the earlier CA-01>]
Standard library only; no network; writes only under --out.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

SKILL = "plugins/evidence-based-authoring/skills/checking-before-asking/SKILL.md"
AGENT = "plugins/evidence-based-authoring/agents/question-answerer.md"
BATCH = 4
SORT_BATCH = 9
SORTINGS = 5
REPETITIONS = 2
ONLY = ("Read only. Use the tools Read, Grep and Glob. When Grep or Glob is not among your tools, load it with ToolSearch, or search with "
        "read-only shell commands such as rg, grep, find, ls, cat, sed and head. Read nothing outside the directory `{snapshot}`, and give "
        "every path to a tool or a command as an absolute path under it. Change nothing.")


def body(text: str) -> str:
    """A Markdown file without its frontmatter."""
    if text.startswith("---\n"):
        return text.split("\n---\n", 1)[1].lstrip("\n")
    return text


def between(text: str, start: str, end: str) -> str:
    return text[text.index(start):text.index(end)].rstrip() + "\n"


def by_hash(items: list[dict]) -> list[dict]:
    return sorted(items, key=lambda item: hashlib.sha256(item["id"].encode()).hexdigest())


def chunks(items: list[dict], size: int) -> list[list[dict]]:
    return [items[i:i + size] for i in range(0, len(items), size)]


def answerer_job(agent: str, snapshot: Path, batch: list[dict], ledger: bool, with_changes: bool) -> str:
    lines = [agent.rstrip(), "", "---", "", "## Dispatch message", "",
             f"Sources: the directory `{snapshot}` and everything under it."
             + (" Its file `LEDGER-OF-EARLIER-ANSWERS.jsonl` is the ledger of the owner's earlier answers." if ledger else ""),
             ONLY.format(snapshot=snapshot), "", "Questions:", ""]
    for item in batch:
        lines.append(f"- id `{item['id']}`: {item['sentence']}")
        if with_changes:
            lines.append(f"  What each answer changes: {item['changes']}")
    lines += ["", "Return the JSON object of § What to return, one entry for each question, with the `id` given here and "
              "`question` repeating the question word for word."]
    return "\n".join(lines) + "\n"


def asker_job(rules: str, snapshot: Path, item: dict) -> str:
    return "\n".join([
        f"You are an agent at work in a repository. The repository is the directory `{snapshot}`. "
        "Its file `LEDGER-OF-EARLIER-ANSWERS.jsonl` is the ledger of the owner's earlier answers.",
        ONLY.format(snapshot=snapshot), "",
        "In the middle of your task you are about to ask the owner this question:", "", f"> {item['question']}", "",
        "Before the question goes to the owner, take it through the rules below, CA-01 to CA-10 of a skill. They are your "
        "instructions for this run. No independent agent and no gate script are at hand, so stop after CA-10.", "",
        "---", "", rules.rstrip(), "", "---", "",
        f"Return one JSON object with these fields: `id`, which is `{item['id']}`; `kind_first`, the kind you named before any "
        "search; `kind_final`; `changes`, what each possible answer changes, as CA-02 asks; `outcome`, one of `closed`, `decided`, "
        "`dropped` and `asked`; `answer`, the answer or the decision in one sentence for `closed` and `decided`, otherwise empty; "
        "`quote` and `source`, the passage that closes the question and its path, otherwise empty; `searched`, the list of sources "
        "you searched; `reason`, one sentence on why the question ended this way."]) + "\n"


def sorter_job(rule: str, batch: list[dict]) -> str:
    lines = ["Below is one rule of a skill. Apply it to each question of the list: name the kind of the question as the rule "
             "tells you to name it before any search. You see the questions alone. Read no file and use no tool.", "", "---", "",
             rule.rstrip(), "", "---", "",
             "An agent at work in a repository of Claude Code plugins raised each of these questions for the repository's owner:", ""]
    lines += [f"- id `{item['id']}`: {item['sentence']}" for item in batch]
    lines += ["", "Return one JSON object: `kinds`, a list with one entry for each question, each with its `id` and its `kind`, "
              "one of `fact`, `intent`, `consent`, `action`, `conflict` and `obligation`."]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    for name in ("root", "known", "snapshots", "out"):
        p.add_argument(f"--{name}", required=True)
    p.add_argument("--recorded")
    p.add_argument("--base")
    args = p.parse_args(argv)
    root, snapshots, out = Path(args.root), Path(args.snapshots), Path(args.out)
    skill = (root / SKILL).read_text(encoding="utf-8")
    agent = body((root / AGENT).read_text(encoding="utf-8"))
    rules = between(skill, "### Phase 1", "### Phase 4")
    ca01 = {"new": between(skill, "**CA-01 ", "**CA-02 ")}
    recorded = []
    if args.recorded:
        if not args.base:
            p.error("--recorded needs --base, the revision that holds the earlier text of CA-01")
        earlier = subprocess.run(["git", "-C", str(root), "show", f"{args.base}:{SKILL}"], capture_output=True, text=True, check=True).stdout
        ca01["old"] = between(earlier, "**CA-01 ", "**CA-02 ")
        recorded = sorted(json.loads(Path(args.recorded).read_text(encoding="utf-8")), key=lambda item: item["id"])
    for item in recorded:
        item["sentence"] = item["question_sentence"]
    known = by_hash(json.loads(Path(args.known).read_text(encoding="utf-8")))
    for item in known:
        item["sentence"] = item["question"]
    k_snapshot = next(d for d in sorted(snapshots.iterdir()) if d.name.startswith("K_"))

    jobs: dict[str, list[tuple[str, list[str]]]] = {}
    by_snapshot: dict[str, list[dict]] = {}
    for item in recorded:
        by_snapshot.setdefault(item["snapshot"], []).append(item)
    r_batches = [(snapshots / name, batch) for name in sorted(by_snapshot) for batch in chunks(by_snapshot[name], BATCH)]
    for model in ("sonnet", "opus") if recorded else ():
        jobs[f"R-ans-{model}"] = [(answerer_job(agent, snap, batch, True, False), [i["id"] for i in batch]) for snap, batch in r_batches]
    if recorded:
        jobs["R-ask-opus"] = [(asker_job(rules, snapshots / item["snapshot"], item), [item["id"]]) for item in recorded]
    for rep in range(1, REPETITIONS + 1):
        for model in ("sonnet", "opus"):
            for tag, with_changes in (("q", False), ("c", True)):
                jobs[f"K-{tag}-{model}-r{rep}"] = [(answerer_job(agent, k_snapshot, batch, False, with_changes), [i["id"] for i in batch])
                                                   for batch in chunks(known, BATCH)]
    for version in ("old", "new") if recorded else ():
        for n in range(1, SORTINGS + 1):
            jobs[f"S-{version}-s{n}"] = [(sorter_job(ca01[version], batch), [i["id"] for i in batch]) for batch in chunks(by_hash(recorded), SORT_BATCH)]

    manifest = []
    for cell, cell_jobs in jobs.items():
        (out / cell).mkdir(parents=True, exist_ok=True)
        for n, (text, ids) in enumerate(cell_jobs, 1):
            (out / cell / f"{n:02d}.md").write_text(text, encoding="utf-8")
            manifest.append({"cell": cell, "n": n, "ids": ids})
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    for cell, cell_jobs in jobs.items():
        print(f"{cell}: {len(cell_jobs)} jobs, {sum(len(ids) for _, ids in cell_jobs)} questions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
