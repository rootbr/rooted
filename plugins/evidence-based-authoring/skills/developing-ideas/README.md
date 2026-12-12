# developing-ideas

Judges, tests, repairs and selects ideas that already exist, from `/generating-ideas`, from the user or from another agent. It fixes the criteria before reading the ideas, has a fresh background judge write an analysis of each idea before rating it, tests the leading ideas before ranking them, places the fault of a failed idea before rejecting it, repairs an idea only on a signal from outside its own judgement, and writes a verdicts file that keeps every rejected idea with its reason. Invoke it as `/developing-ideas <ideas or a file of ideas>`.

## Layout

| Path | Who reads or runs it | When |
|--|--|--|
| `SKILL.md` | the session | at invocation |
| `maintenance/README.md` | a maintainer | when a rule is added, changed or re-verified; never in a run |
| `maintenance/skill-provenance.md` | a maintainer | to see what a rule of `SKILL.md` rests on, or to record it for a new rule; never in a run |
| `maintenance/pending-evidence.md` | a maintainer | to see the claim behind each rule, its measure, its refuting outcome and the sources found beside it; never in a run |
