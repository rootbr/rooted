# generating-ideas

Generates original, workable ideas for a stated problem: it frames the problem, dispatches independent generation passes that each work from a seed technique of their own, pools and de-duplicates their ideas over one or more rounds, names the closest known work for each idea, and writes an ideas file with every idea marked untested. Selection, testing and repair of the ideas belong to `/developing-ideas`. Invoke it as `/generating-ideas <problem>`.

## Layout

| Path | Who reads or runs it | When |
|--|--|--|
| `SKILL.md` | the session | at invocation |
| `references/inventive-principles.md` | a generation pass on the contradiction seed | when it draws its inventive principles |
| `maintenance/README.md` | a maintainer | when a rule is added, changed or re-verified; never in a run |
| `maintenance/skill-provenance.md` | a maintainer | to see what a rule of `SKILL.md` rests on, or to record it for a new rule; never in a run |
| `maintenance/pending-evidence.md` | a maintainer | to see which claims behind the rules wait for a test and which published sources stand beside them; never in a run |
