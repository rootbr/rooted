# Problem-solving research: where each candidate rule went

The cluster reports of this directory close with candidate rules. Reports 01 to 12 give them as a table, and a candidate is named by the report's number and the place of its row: `09-2` is the second row of "Candidate rules" in `09-finding-solutions.md`. Reports 13 to 16 give them as a numbered list: `13-6` is item 6 of report 13, and `16-3` is rule R3 of report 16. Item 14 of report 13 holds three defaults that the evidence does not support; they are named `13-14a`, `13-14b` and `13-14c` in their order. Each candidate below stands under the rule that carries it, or under the reason it carries none. `against` names a candidate that speaks against the rule, and `bounds` names one that limits it. A technique tested on people, or on other models and tasks, is a transfer to this repository's agents: its rule is the owner's decision, and the claim behind it waits as a hypothesis in the skill's `maintenance/pending-evidence.md`.

## /solving-problems

Skill: `plugins/evidence-based-authoring/skills/solving-problems/SKILL.md`.

- **SP-01** State the problem before any candidate — 13-6, 13-7, 09-1, 09-3, 06-1, 13-8
- **SP-02** List the open questions and the assumptions — 14-6, 13-3
- **SP-03** Cut the list — 05-5, 09-14
- **SP-04** Split a question only for a check — 14-3, 13-2
- **SP-05** Settle each open question before it reaches a person — 15-1, through `/checking-before-asking`
- **SP-06** Candidate answers before the evidence — 13-1, 09-2, 13-9 (its early candidates)
- **SP-07** Gather the evidence that tells the candidates apart — 09-5, 13-1, 05-5
- **SP-08** Criteria before comparing — 08-1, 04-12 (its criteria fixed in advance)
- **SP-09** The fact that decides and the fact that blocks — 08-9, 08-10, 06-12, 04-7, 06-6
- **SP-10** Check the choice from outside — 14-5, 09-8, 10-7, 04-14, 04-1, 03-13, 12-4, 10-2 (its independent runs); bounds: 04-2, 04-3, 05-13, 06-10, 07-4, 10-6
- **SP-11** Consent before a step that cannot be undone — 10-1, 08-12, 02-11, 01-15, 02-1 (its explicit answer), 06-11 (the owner's word on what cannot be undone)
- **SP-12** A short plan, revised — 14-1, 14-2
- **SP-13** Monitor and abandon — 13-4, 14-9
- **SP-14** Record the choice — 06-3, 03-1, 08-14, 09-12 (03-1, 08-14 and 09-12 without their date of a check)
- **SP-15** A named method is no evidence — 13-14a, 13-14b, 13-14c
- **SP-16** A tree hides what it leaves out — 13-3
- **SP-17** A wrong plan costs more than no plan — 14-2

## /checking-before-asking

Skill: `plugins/evidence-based-authoring/skills/checking-before-asking/SKILL.md`.

- **CA-01** Name the kind of the question — 15-2, 16-3
- **CA-02** Name what the answer changes — 05-5, 14-7
- **CA-03** Ask early what only the person holds — 15-2, 16-3, 11-7
- **CA-04** Read each fact in the source of its kind — 16-3
- **CA-05** Search before asking — 15-1, 15-7, 14-6
- **CA-06** Fix the budget of the search and stop by what an outcome would change — 15-4, 05-7, 05-5, 09-14
- **CA-07** Write the search record — 16-1, 16-6, 16-8, 15-6
- **CA-08** Settle by a quotation — 16-2, 09-7
- **CA-09** Decide what is yours — 15-5, 10-4, 02-10 (its half on stated confidence), 01-9, 08-12
- **CA-10** What goes to the person — 10-1, 11-7, 06-14 (its first half, as an `obligation`)
- **CA-11** Let an independent agent try first — 16-2, 14-7, 04-1
- **CA-12** A held question returns with its reason — 16-4
- **CA-13** Ask with what you found and a recommendation — 15-3; against: 02-8, 06-7, 11-5
- **CA-14** Keep the answer where the next search finds it — 15-7
- **CA-15** A search record nobody checks is filled in without the search — 16-1, 10-10
- **CA-16** Fewer questions is not the aim — 14-8 (its two counts reported apart; not its threshold set on labeled examples)
- **CA-17** The gate measures itself — 16-5
- **`question-answerer`**, the plugin agent that CA-11 dispatches (`plugins/evidence-based-authoring/agents/question-answerer.md`) — 16-2, 16-3, 16-6, 10-13

## Candidates that carry no rule

- **It measures or governs a class of decisions over many cases** (sampling of closed decisions, seeded errors, earned authority, error budgets, thresholds calibrated on labeled cases, panels of judges), and one session of an agent has no such series — 01-3, 01-4, 01-5, 01-6, 01-7, 01-8, 01-11, 01-12, 01-14, 02-12, 03-3, 03-5, 03-6, 03-7, 03-8, 03-17, 04-4, 04-8, 04-9, 04-10, 04-13, 05-6, 05-14, 05-15, 06-5, 06-8, 06-9, 06-15, 07-2, 07-5, 07-6, 07-12, 07-13, 08-13, 09-10, 09-11, 09-13, 09-15, 10-3, 10-5, 10-11, 10-12, 10-14, 11-1, 11-2, 11-3, 11-4, 11-8, 11-9, 11-11, 11-12, 12-1, 12-3, 12-5, 12-6, 12-7, 12-8, 12-10, 12-11.
- **It concerns the upkeep of a record of decisions** (correcting a record, review dates, precedents, the order of criteria learned from collisions) — 02-2, 02-3, 02-4, 03-4, 03-9, 03-10, 03-11, 03-12, 03-14, 03-15, 04-6, 05-1, 05-2, 05-3, 05-4, 05-9, 05-10, 05-12, 06-4, 06-13, 07-1, 07-3, 07-8, 07-9, 07-10, 07-11, 08-2, 08-3, 08-4, 08-5, 08-6, 08-7, 08-8, 09-4, 12-9.
- **It concerns how a person reviews the agent** (blind verdicts of the reviewer, the size of the reviewer's queue, session length, accountability), which the reader of a question owns — 01-10, 02-5, 02-7, 02-9, 02-13, 02-14, 03-2, 06-2, 07-7, 11-6, 11-10.
- **No test of its outcome was found, and no rule of the two skills needs it** — 02-6, 05-8 and 05-11 (my proposal), 13-10 (open), 13-13 (open; no outcome test).
- **A sibling skill of the plugin already carries it** — `/developing-ideas`, judging by a judge apart from the author: 03-16, 04-5, 04-11, 08-11, 09-9, 10-8, 10-9, 12-2, 13-11; `/researching-topics`, corroborating web sources: 09-6; `/scientific-method`, weighing rival explanations: 13-12.
- **It configures the setting the agent works in** (where its authority is written, who may change it, how its edits are marked), which the owner of the project sets and the text of a skill does not — 01-1, 01-2, 01-13.
- **A rule of the skills already applies to every case the candidate would select** — 14-4 (SP-04 looks up or tests every part, and CA-08 settles a fact only by a quotation), 16-7 (CA-11 sends every question of the kind `fact` to the answerer).
- **Tested on people alone, and neither skill has the step it would act in** — 13-5 (neither skill reuses a worked solution).
