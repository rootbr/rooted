# Maintaining orchestrating-agent-runs

Paths in this file are relative to the skill's directory unless they name the repository.

- **One rule, one id, one sentence.** A rule stands once in a reference file as `**<id>.**` followed by its sentence, and the same sentence opens the rule's line in `maintenance/skill-provenance.md`. A change to the sentence is made in both places in one commit. The sentences an author added after a rule's sentence in a reference file explain how to apply it and state no rule of their own.
- **Records.** Each rule has a line in `maintenance/skill-provenance.md`: a decision with its owner and goal, or a norm with its issuer, version and locator. A decision that carries a belief that the rule works better names `H-<id>`, whose line stands in `maintenance/pending-evidence.md` with its measure, its comparison, its scope and the outcome that would refute it. A new or changed rule goes through the repository's `/scientific-method` skill before it enters, and its record is read by that skill's independent reader.
- **Sources.** A published source that bears on a rule stands under the rule's id in the repository's `research/2026-11-28_agent-runs-evidence.md`, with its passage, and the two closest stand in the `beside` field of the rule's hypothesis. A source says less than a rule or answers a neighbouring question unless the rule's record is a norm, so a source added there changes no standing by itself: a standing changes with a test of the claim.
- **The product's documentation moves.** Rules of the sections X, S, P, R, L and M state how Claude Code behaves, as its documentation was served when the rule entered. When a page changes, the rule's sentence, its line and the sentences beside it in the reference file follow the page; the rule's line says which month the page was read in.
- **A rule that leaves.** A rule taken out of a reference file leaves `maintenance/skill-provenance.md` with it. Its hypothesis keeps its line in `maintenance/pending-evidence.md`.
- **The two scripts and the protocol.** `scripts/write_marker.py`, `scripts/scan_markers.py`, `assets/marker.schema.json`, the rules of the section M in `references/markers.md` and the block that file gives for a dispatched prompt change together; `maintenance/tests/test_markers.py` holds the cases of the two scripts.
- **The handover tools.** `scripts/queue.py`, `scripts/checkpoint.py`, `scripts/journal_done.py`, `scripts/hook_checkpoint.py`, `assets/HANDOVER.template.md`, the plugin's `hooks/hooks.json`, the rules of the section L in `references/handover.md` and the commands that file shows change together; `maintenance/tests/test_handover.py` holds their cases. The hook recognises a run directory by the format name `queue.py` writes into a queue, so that name changes in both scripts at once.
- **The workflow journal.** Its layout is internal to Claude Code. `scripts/journal_done.py` and `scripts/checkpoint.py` read its records `started` and `result`; when a release changes them, the two scripts report a journal they cannot read, and the scripts, the rule L-13 and its record follow the new layout.
- **The table of what Claude Code keeps.** Each row of the table in `references/handover.md` states a behaviour as its documentation page stated it in the month the row entered; the page and the passage of each row stand in the repository's `research/2026-11-28_agent-runs-evidence.md` under the table's heading.
- **The code shapes.** `references/patterns.md` names, above each shape, the ids of the rules it is the code of; a rule that leaves or changes its id changes that line.
- **The executors.** `SKILL.md` names the plugin's two agent types by their namespaced names; a change of a name is made there and in the plugin's `agents/` and `README.md` together.
- **Nothing from outside.** No run-set file of the skill names a path, a skill, an agent type or a command the plugin does not ship, apart from Claude Code's own settings and commands.

## Tests

```
python3 -m unittest discover -s maintenance/tests -q
```

run from the skill's directory.

## Before a commit

From the repository root: `python3 check-skill-layout.py`, `python3 -I plugins/evidence-based-authoring/skills/scientific-method/scripts/check_record.py --root . --staged`, the audit of every changed reference file and of `SKILL.md` with `/auditing-ai-context`, and the tests above.
