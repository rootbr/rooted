# investigating-by-experiment

Answers a question by evidence the agent produces itself: a computation, a measurement, a run of code, a simulation, an intervention on one factor, a derivation, or a question to the person who holds the fact. It writes the prediction and the refuting result before the run, varies one factor against a control, counts every run, checks that each run measured what it was meant to, and writes a findings file that labels each claim by its kind of evidence and keeps the commands with their output. Finding published sources belongs to `/researching-topics`. Invoke it as `/investigating-by-experiment <question>`.

## Layout

| Path | Who reads or runs it | When |
|--|--|--|
| `SKILL.md` | the session | at invocation |
| `maintenance/README.md` | a maintainer | when a rule is added, changed or re-verified; never in a run |
| `maintenance/skill-provenance.md` | a maintainer | to see what a rule of `SKILL.md` rests on, or to record it for a new rule; never in a run |
| `maintenance/pending-evidence.md` | a maintainer | to see which claims behind the rules wait for a test and which published sources stand beside them; never in a run |
