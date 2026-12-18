# Rooted

Claude Code plugin marketplace — rooted in evidence.

## Orientation

Read `README.md`, then run `./overview.sh` to orient.
Read individual files only if the output is not sufficient for the user's request.

## Quality Gate

MUST run `/auditing-ai-context` on every SKILL.md or agent prompt change before committing.

`python3 check-skill-layout.py` passes before a commit that touches `plugins/`.

`python3 check-rule-index.py` passes before a commit that touches `plugins/`. Each plugin's `rule-index.json` gives every rule id its file and line. Run `python3 check-rule-index.py --write` to renew it. When you move a rule or change its id, add a line for it to the `moved` block of that index and name the rule in the commit's release line.

`python3 -I plugins/evidence-based-authoring/skills/scientific-method/scripts/check_record.py --root . --staged` passes before a commit that touches a provenance map or a list of hypotheses.

`python3 -I plugins/evidence-based-authoring/skills/scientific-method/scripts/check_coverage.py --root . --staged` passes before a commit that touches a skill's run-set file (`SKILL.md`, `references/`, `agents/`, a plugin's `agents/`), and a sentence the commit adds there counts as covered when a line of its skill's provenance map or list of hypotheses quotes five consecutive words of it.

`python3 check-spelling.py --staged` passes before every commit.

`python3 check-private-words.py --staged` passes before every commit on a clone whose `git config rooted.privateWords` names a word list; the list stays outside the repository, and a commit message is checked by the `commit-msg` hook.

## Method

The repository admits rules by the scientific method: a rule that claims a technique works rests on a test that could have refuted the claim.

Before adding or changing a rule, a checklist item or a review criterion, take it through `/scientific-method` and write its record: a decision with its owner and goal, a definition with its term, a norm with its document opened, a claim with its refuting outcome and its test. A claim with no test yet waits in its skill's list of hypotheses, and a claim that names no refuting outcome stays out.

The full method — four kinds of statement, seven standings of a claim, seven rules, one acceptance path with a path of its own for a claim about one event — is `plugins/evidence-based-authoring/skills/scientific-method/references/method.md`.
