# Maintenance of `solving-problems`

Nothing under `maintenance/` is read or executed in a run; this file is the maintainer's guide. The run set is `SKILL.md` alone, as the skill's `README.md` § Layout lists.

## What the maps hold

- `maintenance/skill-provenance.md` — one line per rule of `SKILL.md`, keyed by its id `SP-<nn>`, and one line per section that states no technique (the description, the persona, the inputs, the opening sentence of the workflow, the closing message, the output, the pointer to this file). A rule's line quotes the rule's sentences verbatim, summarizes what the research found for and against the technique, points to the cluster reports under `research/problem-solving/` that hold every source, and closes with its record in the format of `../../scientific-method/references/record-format.md`. SP-08 also points to `research/idea-generation/08-selection-bottleneck.md`, the report behind its sibling rule DI-01 of `developing-ideas`. Every rule is the owner's decision, and its record names the claim behind it as `H-SP-<nn>`. The routing rule SP-05 states no technique, so its record names no claim.
- `maintenance/pending-evidence.md` — one line per claim `H-SP-<nn>` at the standing `hypothesis`: what the technique changes in the agent's output, its measure, its comparison, its scope, the outcome that would refute it, and the published sources found beside it with what each showed and the conditions it ran under. No test of our own is planned for these claims yet; a test that is planned names its file in `test`, with its threshold and runs, and is committed here before it runs.

A rule changes together with its line: a sentence that is added to or reworded in `SKILL.md` is quoted on its line in `skill-provenance.md` in the same commit, and a change to what the rule claims changes its hypothesis line too. A rule that is added or changed goes through `/scientific-method` first.

SP-05 and SP-11 send a question through `/checking-before-asking`, and SP-05 names the three ways that skill ends a question. A change to those endings in `checking-before-asking` changes the text of SP-05 and its line in the same commit. The planned test `H-CA-11` of `checking-before-asking` runs this skill together with that skill and its gate; its result bears on `H-SP-02` and `H-SP-03` and is recorded on the line `H-CA-11`.

## Checks before a commit

Run from the repository root:

- `python3 check-skill-layout.py` — the run set names nothing under `maintenance/` apart from the pointer line, and carries no source.
- `python3 -I plugins/evidence-based-authoring/skills/scientific-method/scripts/check_record.py --root . --require plugins/evidence-based-authoring/skills/solving-problems/maintenance/skill-provenance.md plugins/evidence-based-authoring/skills/solving-problems/maintenance/pending-evidence.md` — every line carries a well-formed record.
- `python3 -I plugins/evidence-based-authoring/skills/scientific-method/scripts/check_coverage.py --root . plugins/evidence-based-authoring/skills/solving-problems/SKILL.md` — every sentence of `SKILL.md` stands quoted on a line of the two maps.
- The audit of `AGENTS.md` § Quality Gate on a changed `SKILL.md`.
