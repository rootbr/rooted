# appraising-research

Critically appraises a finished research report or analytical document: seven independent critique methods run as background agents, an adjudicator deduplicates and ranks their findings, a debate stage stress-tests the highest-stakes ones, and the result is a ranked re-check list with revised confidence in the main conclusions. Invoke it as `/appraising-research <report>`.

## Layout

| Path | Who reads or runs it | When |
|--|--|--|
| `SKILL.md` | the session | at invocation |
| `agents/method-c0N-*/prompt.md` | each of the seven critique agents | when the session spawns it |
| `agents/decomposer/`, `agents/adjudicator/`, `agents/debate/`, `agents/synthesis/` | the single-agent stages | in their phase |
| `references/appraisal-methodology.md` | the session and the seven critique agents | when a method is applied |
| `references/finding-schema.md` | the session and every agent that emits or ranks findings | when a finding is written or ranked |
| `references/checkpointing-protocol.md` | the session | on start and on resume |
| `maintenance/README.md` | a maintainer | when the skill is evaluated, iterated or gated before a commit; never in a run |
| `maintenance/appraisal-methodology-provenance.md` | a maintainer | adding a method or re-verifying the source behind a methodology claim; never in a run |
| `maintenance/agents-provenance.md` | a maintainer | changing the agent type a stage runs on, what a spawn prompt supplies, when the synthesis stage counts as done, what the decomposer extracts or what the deliverables and the closing message show; never in a run |
| `maintenance/pending-evidence.md` | a maintainer | to see which claims about a rule or a technique wait for a test and which tests were found; never in a run |
| `maintenance/citations.json` | a maintainer | to check that the quoted words of the two files stand in their sources; never in a run |
