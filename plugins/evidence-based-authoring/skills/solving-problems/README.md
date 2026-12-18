# solving-problems

Leads a problem from its statement to a choice that is acted on and recorded. It states the problem with its objectives, constraints, owner and criterion of done, lists the open questions and the assumptions that have no source, and settles each through `/checking-before-asking` before a question goes to a person. It writes candidate answers before it gathers evidence, chooses by criteria written beforehand, names the fact that decides the choice, checks the choice from outside its own reasoning, and records what would reverse the choice and how to undo it, in a problem file in the working directory. Producing ideas belongs to `/generating-ideas`, judging ideas on the table to `/developing-ideas`, and an answer by measurement to `/investigating-by-experiment`. Invoke it as `/solving-problems <problem>`.

## Layout

| Path | Who reads or runs it | When |
|--|--|--|
| `SKILL.md` | the session | at invocation |
| `maintenance/README.md` | a maintainer | when a rule is added, changed or re-verified; never in a run |
| `maintenance/skill-provenance.md` | a maintainer | to see what a rule of `SKILL.md` rests on, or to record it for a new rule; never in a run |
| `maintenance/pending-evidence.md` | a maintainer | to see which claims behind the rules wait for a test and which published sources stand beside them; never in a run |
