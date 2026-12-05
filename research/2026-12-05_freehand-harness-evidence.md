# A minimal agent harness across model tiers — what arXiv:2612.02442 bears on

One source, *Freehand: The Bitter Lesson Comes to Agent Harnesses* (arXiv:2612.02442v1, 1 December 2026), was read in full and set against the rules and hypotheses of the three plugins. It tests none of the repository's claims, so no standing moves. It stands beside two hypotheses of `/auditing-ai-context`, H-G-10 and H-R-60, and it is the occasion on which rule card R-60 is keyed to the tier of the target model, a choice the repository owner left to the session. Four further sources read in the same pass bear on no line.

## What the source compared

The source compares agent harnesses whole. A first-party harness carries a long system prompt with rules, a tool suite, runtime reminders and automatic compaction of the history. Freehand, the authors' own harness, carries a prompt of about 200 words that describes the runtime, one bash tool and a history the model edits itself. Table 1 of the source gives the audited difference for the Claude pair:

| Harness | Static prefix | Rules | Default tools | Context management |
|--|--|--|--|--|
| Claude Code | about 8.5K tokens | read-before-edit, tool priority and reminders | 22 | automatic summarization and output clearing |
| Freehand | about 0.35K tokens | no preset rules | 1 (bash) | by the model |

The comparison across tiers runs on the 63 tasks of Terminal-Bench 4, five rounds per arm, at high reasoning effort (§5.2, Appendix G.4, Tables 6, 7, 12 and 13):

| Model | First-party harness | Freehand | Freehand minus first-party |
|--|--|--|--|
| Claude Sonnet 5.5 | Claude Code 41.6% | 34.9% | −6.7 pp, 95% CI [−13.7, +0.3], p = 0.023 |
| Claude Opus 5.5 | Claude Code 54.9% | 61.9% | +7.0 pp |
| GPT-6 Sol | Codex 34.9% | 29.2% | −5.7 pp, 95% CI [−13.0, +1.3], p = 0.057 |
| GPT-6-astra | Codex 54.6% | 57.1% | +2.5 pp |

The reversal between the two tiers of a family is +13.7 pp for the Claude family (95% CI [+4.1, +23.5], permutation p < 0.001) and +8.3 pp for the GPT-6 family (95% CI [−1.6, +18.1], p = 0.052). The intervals come from a two-level cluster bootstrap, the p-values from a paired sign-flip permutation test.

The source restores a first-party prompt in two ablations, both with the prompt of Codex. On GPT-6-astra, restoring the Codex system prompt and tool set inside the Freehand loop lowers accuracy by 3.8 pp on Agents' Last Exam (95% CI [−7.6, −0.5], p = 0.016, Holm-adjusted p = 0.064) and by 2.5 pp on Terminal-Bench 4 (p = 0.428). On one benign task of Agents' Last Exam, swapping in the Codex system prompt alone turns 10 passes of 10 runs into 10 refusals at the first turn (§5.4). No arm removes the constraints of one prompt on a Claude model.

## How it bears on the two hypotheses

| Hypothesis | Its comparison | Bearing of the source |
|--|--|--|
| H-G-10: constraints that raise a prompt's accuracy on one tier lower it on a stronger tier of the same family | the constrained prompt against plain step-by-step reasoning, on each tier | a neighbouring question pointing the claim's way: the measure and the two Claude tiers are the claim's, the comparison is of whole harnesses |
| H-R-60, as it stood: below 90% accuracy with a plain prompt, hard constraints raise accuracy, and above 95% they lower it | the same prompt with its hard constraints removed | a neighbouring question: on Claude Opus 5.5, at 54.9 to 61.9%, the heavier harness scored lower, which goes against the first half; on Claude Sonnet 5.5, at 34.9 to 41.6%, it scored higher, which goes its way |

Rule 3 of the method keeps a test with another comparison beside the claim, where it supports and refutes nothing. Both hypotheses stay at the standing `hypothesis`. The test that would move H-G-10 is one skill of this repository run with its constraints and without them on two Claude tiers.

## The rule that changed

Card R-60 set the number of hard constraints from the target model's measured accuracy on the task: constraints below 90%, both densities tried between 90 and 95%, a simple prompt above 95%. The thresholds follow the heuristic that Khan (arXiv:2510.22251 §6.2.1) proposes and does not test. The card's validator read the tier of the target model, since a context file names a model and carries no accuracy. In the two measurements behind the card, gpt-4o and gpt-5, tier and accuracy rise together. The Claude rows above separate them: both tiers score far below 90%, and the sign of the difference follows the tier.

The repository owner left the choice to the session, which keyed the card to the tier:

- the thesis sets the density of hard constraints by the tier of the target model, and where the task has an eval it has both densities run on the target model;
- the card's title, its file name and its row in `SKILL.md` name the tier;
- the goal of the record of R-60 names the tier;
- H-R-60 states the claim behind the new thesis: hard constraints added to a goal-oriented prompt raise task accuracy on a smaller tier and lower it on the frontier tier of the same family. The source stands beside it as the origin of its tier key, so it can never count as its test.

The rule stays the owner's decision. Its claim waits for the same test as H-G-10, with the card's own comparison: one prompt with its hard constraints and without them.

## Older entries of the two records

The method's independent reader compares every source of a record with the source's text. On the two records it accepted the entry of arXiv:2612.02442v1 and found, over its readings, three older entries that said more than their sources, said less, or pointed beside them. Each source was opened again in full text:

| Record | The entry as it stood | The source | The record states |
|--|--|--|--|
| H-R-60 | arXiv:2611.20195 at "§VII-A Table I" | the odds ratio of the Constraints element, 1.36 [0.68, 2.72], stands in §VII-B and Table II | the locator §III-C, §VII-A, §VII-B, Tables I and II |
| H-R-60 | arXiv:2611.20195, "72 participants of a requirements-engineering course" | §III-C: 72 of 76 respondents, recruited from a cohort of 300 people who had completed requirements-engineering coursework within the last five years | the recruitment as the source words it |
| H-G-10 | arXiv:2510.22251, named in `beside` with no sentence on its result or its bounds | Sculpting against Scaffolding at temperature 0 on three models (§3.2, §3.3, §3.5, §4.1, §4.2, §4.4) | the result as the claim's origin, and its bounds |
| H-G-10 and H-R-60 | arXiv:2510.22251, reported on gpt-4o and gpt-5 alone | Table 1 and §4.2: on gpt-4o-mini Sculpting scored 93.0% against 91.0% over 100 problems; §3.5 places gpt-4o-mini and gpt-4o in the GPT-4 family and calls the three models generations | all three models; under H-G-10 the source points both ways, since Sculpting scored higher on both models of the GPT-4 family |
| H-G-10 | arXiv:2610.19872v1 at "Abstract, §3" | the figures stand in §1, in §5 with Table 2 and in §6.2 with Table 9, the deployments in §4 | the locator Abstract, §1, §3, §4, §5, §6.2, Tables 2 and 9 |
| H-G-10 | arXiv:2610.19872v1, bounds that gave output caps of 2,048 and 4,096 tokens for all three question sets | §4: the development questions ran at 2,048 tokens for Qwen and Gemma, 1,024 for Llama and Mistral and 4,096 for Phi, MATH500 at a common 2,048 | the cap of each question set |

The reader also found the refuter of H-G-10 both wider and narrower than its claim. The claim speaks of constraints that raise accuracy on one tier. The refuter, "the constraints change accuracy in the same direction on both tiers", counted a fall on both tiers, which the claim does not rule out, and left out a rise on the smaller tier with no change on the stronger, which it does. The refuter states: the constraints raise accuracy on the smaller tier and do not lower it on the stronger. The hypothesis has no test of the repository's own, and each source beside it reads the same under both wordings.

## Three hypotheses the source stands near

The source reports observations close to three further hypotheses. None is entered beside them: each observation comes from the comparison of whole harnesses or from one case, and none changes how its hypothesis reads.

| Hypothesis | Observation of the source |
|--|--|
| H-S-03 of `/orchestrating-agent-runs`, a smaller first-request prefix | static prefixes of about 1.2K to 15.1K tokens in six audited harnesses against about 0.35K in Freehand (Table 1) |
| H-C-06 of `/orchestrating-agent-runs`, waiting on a job against polling it | under a 30-second command cutoff one Terminal-Bench 4 run turns a single wait into 334 polling calls (§1, §5.4) |
| H-R-16 and H-R-17 of `/auditing-ai-context`, how older context is cut | replacing the model's own editing of its history with compaction at 90% of the window leaves accuracy unchanged on two benchmarks and raises cost by 19% (p < 0.001) and 7% (p = 0.058), on GPT-6-astra (§5.2, Table 12) |

## Four sources that bear on no line

Four sources read in the same pass study what the plugins do not do. No rule of the plugins steers a model's activations, fine-tunes a model or measures a model by a questionnaire.

| Source | What it studies | How it was read |
|--|--|--|
| *Emergence of Psychopathological Computations in Large Language Models*, arXiv:2504.08016v3 | units found by a sparse autoencoder in open-weight models, measured and intervened on by activation steering | full text |
| *Subliminal Learning: Language models transmit behavioral traits via hidden signals in data*, Nature s41586-026-10319-8 | a student model fine-tuned on data that a teacher model generated | the preprint arXiv:2507.14805v1, full text; the journal page asks for a login |
| *Emotion Concepts and their Function in a Large Language Model*, arXiv:2604.07729v1 | internal representations of emotion concepts in one Claude model, and what steering them changes | full text |
| *Do Psychometric Tests Work for Large Language Models?*, ACL Anthology 2026.eacl-long.380 | the reliability and validity of human questionnaires on sexism, racism and morality across 17 models | abstract |

## Limits

- The source is a preprint by the authors of the harness it favours. No replication by another group was searched for.
- The lower-tier runs cover one benchmark, Terminal-Bench 4. The interval of the Claude Sonnet 5.5 row includes zero; the reversal between the tiers is what the source tests against zero.
- The hypotheses to set the source against were chosen by a search over the wording of the claim sentences in the lists of hypotheses of the three plugins. A hypothesis worded in other terms may have been missed.

## Sources

| Source | Locator | Read |
|--|--|--|
| Zeng, Zhao, Tian et al., *Freehand: The Bitter Lesson Comes to Agent Harnesses* | arXiv:2612.02442v1, 1 December 2026 | full text |
| Khan, *You Don't Need Prompt Engineering Anymore: The Prompting Inversion* | arXiv:2510.22251v1, 25 October 2025 | full text |
| Onagh and Nayebi, *How Specification Explicitness Shapes Failure in LLM-Generated Code* | arXiv:2611.20195 | full text |
| Zhang and Zhang, *RCCM: Diagnosing Gains and Harms in Reasoning-Prompt Transfer* | arXiv:2610.19872v1, 14 October 2026 | full text |

The quoted figures of the four stand in `plugins/evidence-based-authoring/skills/auditing-ai-context/maintenance/citations.json` under the ids `H-G-10/…` and `H-R-60/…`.
