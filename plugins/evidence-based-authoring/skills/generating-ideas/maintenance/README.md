# Maintenance of `generating-ideas`

Nothing under `maintenance/` is read or executed in a run; this file is the maintainer's guide. The run set is `SKILL.md` and `references/inventive-principles.md`, as the skill's `README.md` § Layout lists.

## What the maps hold

- `maintenance/skill-provenance.md` — one line per rule of `SKILL.md`, keyed by its id `GI-<nn>`, one line per section that states no technique (the description, the persona, the inputs, the output, the pointer to this file), and one definition line that quotes the list of `references/inventive-principles.md`. A rule's line quotes the rule's sentences verbatim, summarises what the research found for and against the technique, points to the cluster report under `research/idea-generation/` that holds every source, and closes with its record in the format of `../../scientific-method/references/record-format.md`. Every rule is the owner's decision, and its record names the claim behind it as `H-GI-<nn>`.
- `maintenance/pending-evidence.md` — one line per claim `H-GI-<nn>` at the standing `hypothesis`: what the technique changes in the agent's output, its measure, its comparison, its scope, the outcome that would refute it, and the published sources found beside it with what each showed and the conditions it ran under. No test of our own is planned yet; a test that is planned names its file in `test`, with its threshold and runs, and is committed here before it runs.

A rule changes together with its line: a sentence that is added to or reworded in `SKILL.md` is quoted on its line in `skill-provenance.md` in the same commit, and a change to what the rule claims changes its hypothesis line too. A rule that is added or changed goes through `/scientific-method` first.

## Checks before a commit

Run from the repository root:

- `python3 check-skill-layout.py` — the run set names nothing under `maintenance/` apart from the pointer line, and carries no source.
- `python3 -I plugins/evidence-based-authoring/skills/scientific-method/scripts/check_record.py --root . --require plugins/evidence-based-authoring/skills/generating-ideas/maintenance/skill-provenance.md plugins/evidence-based-authoring/skills/generating-ideas/maintenance/pending-evidence.md` — every line carries a well-formed record.
- `python3 -I plugins/evidence-based-authoring/skills/scientific-method/scripts/check_coverage.py --root . plugins/evidence-based-authoring/skills/generating-ideas/SKILL.md plugins/evidence-based-authoring/skills/generating-ideas/references/inventive-principles.md` — every sentence of the run set stands quoted on a line of the two maps.
- The audit of `AGENTS.md` § Quality Gate on a changed `SKILL.md`.
