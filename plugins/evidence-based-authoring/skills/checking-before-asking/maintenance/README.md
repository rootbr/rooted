# Maintenance of `checking-before-asking`

Nothing under `maintenance/` or `evals/` is read or executed in a run; this file is the maintainer's guide. The run set is `SKILL.md`, the gate script `scripts/question_gate.py` and the plugin agent `../../agents/question-answerer.md`, as the skill's `README.md` § Layout lists. Paths are relative to the skill directory.

## What the maps hold

- `maintenance/skill-provenance.md` — one line per rule of `SKILL.md`, keyed by its id `CA-<nn>`, one line per section that states no technique (the description, the persona, the inputs, the parts of § The gate, the output, the pointer to this file), and one line per part of the agent `../../agents/question-answerer.md`, keyed `Agent:`. A rule's line quotes the rule's sentences verbatim, summarizes what the research found for and against the technique, points to the cluster reports under `research/problem-solving/` and to the maps of `../handing-over-to-readers/` that hold every source, and closes with its record in the format of `../scientific-method/references/record-format.md`. Every rule is the owner's decision, and its record names the claim behind it as `H-CA-<nn>`.
- `maintenance/pending-evidence.md` — one line per claim `H-CA-<nn>` at the standing `hypothesis`: what the technique changes in the agent's output, its measure, its comparison, its scope, the outcome that would refute it, and the published sources found beside it with what each showed and the conditions it ran under. `H-CA-11` names the planned test of our own, `evals/planted-facts/protocol.md`, with its threshold and runs. That line is committed before the first run, and the result enters in a later commit, so that `PREDICTION` of the record check finds the prediction unchanged at the base.

A rule changes together with its line: a sentence that is added to or reworded in `SKILL.md` or in the agent is quoted on its line in `skill-provenance.md` in the same commit, and a change to what the rule claims changes its hypothesis line too. A rule that is added or changed goes through `/scientific-method` first.

## What changes together

- The gate: `SKILL.md` § The gate, `scripts/question_gate.py`, whose docstring states the record format, the checks and the exit statuses, its tests in `maintenance/tests/`, the hook entries in `../../hooks/hooks.json`, and the lines of `skill-provenance.md` keyed `SKILL.md § The gate`. The record format and the exit statuses are the surface that other plugins and pipelines call, so a change to either is announced to them.
- The independent attempt: CA-11, the agent `../../agents/question-answerer.md`, the third check of the gate, which looks for the dispatch of that agent with the question, and the lines keyed `Agent:`.
- The planned test: `evals/planted-facts/protocol.md` and the line `H-CA-11`. The files of the package that the protocol names stay unchanged between the commit that registers the hypothesis and the last run.
- The answerer check: `evals/answerer-check/protocol.md` and the line `H-CA-18`. The protocol and the line are committed before a run, and the results enter in the commit that moves a standing. A change of `../../agents/question-answerer.md` or of CA-01 to CA-10 after the protocol's commit is a change of what it tests: register the check again before a run.

## Checks before a commit

Run from the repository root:

- `python3 check-skill-layout.py` — the run set names nothing under `maintenance/` or `evals/` apart from the pointer line, and carries no source.
- `python3 -I plugins/evidence-based-authoring/skills/scientific-method/scripts/check_record.py --root . --require plugins/evidence-based-authoring/skills/checking-before-asking/maintenance/skill-provenance.md plugins/evidence-based-authoring/skills/checking-before-asking/maintenance/pending-evidence.md` — every line carries a well-formed record, and the planned test that `H-CA-11` names exists.
- `python3 -I plugins/evidence-based-authoring/skills/scientific-method/scripts/check_coverage.py --root . plugins/evidence-based-authoring/skills/checking-before-asking/SKILL.md plugins/evidence-based-authoring/agents/question-answerer.md` — every sentence of `SKILL.md` and of the agent stands quoted on a line of the two maps.
- `python3 -m unittest discover -s plugins/evidence-based-authoring/skills/checking-before-asking/maintenance/tests -p 'test_*.py'` — the tests of the gate script, its hook modes included.
- The audit of `AGENTS.md` § Quality Gate on a changed `SKILL.md` or agent.
