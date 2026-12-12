# Maintenance of `developing-ideas`

Nothing under `maintenance/` is read or executed in a run; this file is the maintainer's guide. The run set is `SKILL.md` alone, listed in the skill's `README.md` § Layout.

## What the maps hold

- `skill-provenance.md` — one line per rule of `SKILL.md`, keyed by its id `DI-<nn>`, and one line per section that carries no rule. A rule line quotes the rule verbatim, states what the research found for and against it, names the cluster report under `research/idea-generation/` that holds every source with its passage, and closes with its record in the format of `../../scientific-method/references/record-format.md`.
- `pending-evidence.md` — one hypothesis per rule, keyed `H-<id of its rule>`: the claim, its measure, its refuting outcome, and in `beside` the published sources found so far with their reading (`first-hand`, `abstract` or `relay`).

Every rule is the owner's decision, and its claim waits as a hypothesis: the techniques were tested on people or on other models and tasks, so applying them to this skill's agents is a transfer that no test of our own covers yet.

## A rule changes together with its line

A rule that is added or changed goes through `/scientific-method` first. In the same commit, its line in `skill-provenance.md` quotes the new wording, and its hypothesis in `pending-evidence.md` states the claim the new wording makes. A sentence added to `SKILL.md` without a line that quotes five consecutive words of it fails the coverage check. A rule removed from `SKILL.md` takes its line with it; a hypothesis that carries a `result` or a `refuted` or `contested` standing keeps its line.

## Checks before a commit

Run from the repository root:

- `python3 check-skill-layout.py` — the run set names nothing under `maintenance/` and no path under `research/`, and carries no source reference.
- `python3 -I plugins/evidence-based-authoring/skills/scientific-method/scripts/check_record.py --root . --staged` — every record of the two maps is well formed, and every added decision carries its reason with a date.
- `python3 -I plugins/evidence-based-authoring/skills/scientific-method/scripts/check_coverage.py --root . --staged` — every sentence the commit adds to `SKILL.md` stands quoted on a line of the two maps.
- The audit of `AGENTS.md` § Quality Gate on a changed `SKILL.md`.
