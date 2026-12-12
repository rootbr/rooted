# researching-topics

Researches a question on the web with source verification and critical analysis: it classifies the query, chooses sources by its class, verifies each claim across independent sources and presents the findings with the certainty the sources support. A broad topic first gets a question map from `/discovering-subtopics`, and the report on it is appraised by `/appraising-research`. Invoke it as `/researching-topics <question>`.

## Layout

| Path | Who reads or runs it | When |
|--|--|--|
| `SKILL.md` | the session | at invocation |
| `agents/<stage>/prompt.md` | a stage agent of the plugin that the research block dispatches: question research, cluster plan, merge, fold of an appraisal, run files | in a run a caller's Workflow script starts |
| `scripts/orchestration-block.js` | a caller's Workflow script, which splices the block between its two marker lines and calls `researchRun`, `researchMap` or `researchAppraise` | at the caller's launch |
| `scripts/orchestration-workflow.js` | the Workflow tool, for a session or a caller that still has its `workflow()` level; it holds the block byte for byte | per run |
| `scripts/orchestration-block.contract.json` | a caller's launch check: the block's markers, entries, fields, top-level names, agent types and contract version | at the caller's launch |
| `maintenance/README.md` | a maintainer | when a rule is added, changed or re-verified; never in a run |
| `maintenance/skill-provenance.md` | a maintainer | to see what a rule rests on, or to record it for a new rule; never in a run |
| `maintenance/scripts/build_research_block.py` | a maintainer | after a change to a stage table, a spawn-prompt template or a stated constant of the three research skills; writes the block's generated region, the workflow script and the contract; never in a run |
| `maintenance/tests/` | a maintainer | before a commit: the block under stub hooks and the generator; never in a run |
| `maintenance/agents-provenance.md` | a maintainer | to see what a stage prompt's rule rests on; never in a run |
| `maintenance/pending-evidence.md` | a maintainer | to see which claims wait for a test and which tests were found; never in a run |
| `maintenance/citations.json` | a maintainer | to check that the quoted words of the two files stand in their sources; never in a run |
