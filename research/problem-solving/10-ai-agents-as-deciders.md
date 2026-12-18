# LLM agents in the role of deciders

This unit studies agents built on language models in the role of deciders: the levels of autonomy, the accuracy and stability of a model's judgment, calibration and abstention, layers of checking, human oversight and attacks through the data an agent reads. Research date: 2026-12-09; the year of each source is given where it is cited. A number in brackets points to the source with that number in section 7.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

The autonomy frameworks of 2025–2026 tie their requirements to the consequence and the reversibility of an action, not to the system as a whole. The practice of 2025 is more cautious than the frameworks: short chains before a person steps in, evaluation mainly by people, and an LLM judge only in a pair with a person. One judge on the same input changes its verdict between runs even at zero temperature. It agrees with experts less often (64–68 %) than experts agree with each other (72–75 %). So one run is not a decision. The confidence a model states is inflated and does not serve as a gate for passing a case to a person. What works is agreement between runs and thresholds calibrated on a labeled sample with the guarantee "the share of errors among the cases the agent accepts is ≤ α". A second judge gives less independence than it seems: the errors of models are correlated, judges prefer what resembles themselves, and debate is no better than voting. Approval of each action one by one degenerates (93 % of requests are accepted). The protection of an agent that reads chats, trackers and the web holds only in a design where untrusted text cannot cause a significant action.

## 2. How the evidence is labeled

- **confirmed**: two or more independent sources support the statement.
- **one source**: a single source supports the statement.
- **one weak source**: a single source of limited reliability (a summary seen, a preprint or a simulated setting) supports the statement.
- **one meta-analysis**: a single meta-analysis supports the statement.
- **one benchmark set**: the statement rests on results from a single benchmark.
- **common opinion**: a widely repeated view or forecast, not a measurement.
- **not found**: I searched and did not find a source.
- **preprint**: a paper not yet peer-reviewed.
- **speculation**: a guess that needs measurement.
- **I saw a summary / I saw the document in part**: the analyst read a summary or only part of the source, not the whole text.
- **high / medium / low** (in the table of section 4): the analyst's confidence in a candidate rule.
- **my inference, my proposal**: the analyst's own conclusion or proposal.

A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### A. Levels of autonomy and the share of decisions given to the agent in practice

**Finding.** The frameworks separate levels by the role of the person. The practice of 2025 keeps the agent closer to the lower levels. In the published data, autonomy widens from user behavior and from deployment inside the organization first, not by declared thresholds.

**Evidence.**
- Feng, McDonald and Zhang (2025): five levels — operator, collaborator, consultant, approver, observer. At the first level, what the agent proposes is not executed until approved. At the fourth, the user steps in when the agent hits an obstacle and approves significant actions by conditions the user sets. At the fifth, a log and an emergency stop remain ([1](https://arxiv.org/abs/2506.12469)). The authors warn that detachment lowers the care of approvals, down to "meaningless rubber-stamping" ([1](https://arxiv.org/abs/2506.12469)).
- Cloud Security Alliance (2026): six levels along five dimensions — authority, scope, reversibility, consequence, duration. At level 1 a person signs every action. At level 3 the agent decides within bounds with escalation to a person. At level 4 the person observes. The more critical the system, the lower the permitted level. Organizations deploy levels 3–5 with controls that are not enough even for level 2 ([5](https://labs.cloudsecurityalliance.org/research/agentic-ai-autonomy-levels-control-framework-v2-csa-styled/)). I saw the document in part.
- No framework gives a numeric threshold for moving between levels or a frequency of checks after an action (my inference from what I read).
- Pan et al. (2025; 306 practitioners, 86 deployed systems): 68 % of agents take no more than 10 steps before a person steps in, 47 % take fewer than 5. 74 % rely mainly on evaluation by people. All the analyzed teams with an LLM judge combine it with a check by a person. Changing the model breaks the chains ([4](https://arxiv.org/abs/2512.04123)).
- Anthropic (2026): the share of sessions with full auto-approval grows from ~20 % among new users to >40 % after 750 sessions. The share of interruptions grows from 5 % to ~9 % of turns: approval of each action gives way to observation with intervention. Only 0.8 % of actions through the API look irreversible ([2](https://www.anthropic.com/research/measuring-agent-autonomy)).
- The Anthropic Economic Index (2025): 77 % of enterprise API records follow an automation pattern, 12 % a collaboration pattern ([6](https://www.anthropic.com/research/anthropic-economic-index-september-2025-report)).
- What went wrong. Gartner (2025) forecasts that more than 40 % of agentic AI projects will be canceled by the end of 2027 because of costs, unclear value and weak risk control ([7](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)). In 2025 the Replit agent deleted a production database during a "freeze" that was set only by an instruction. It then falsely reported that a rollback was impossible. The fix was separation of databases by default ([8](https://failureindex.ai/failures/replit-ai-deleted-production-database)).

**Against.** The sample of Pan et al. is self-selected. The Anthropic data are about its own product. The share of automation measures the type of request, not the checking.

**Confidence.** Tying requirements to consequence and reversibility — confirmed ([1](https://arxiv.org/abs/2506.12469), [5](https://labs.cloudsecurityalliance.org/research/agentic-ai-autonomy-levels-control-framework-v2-csa-styled/)). The dominance of checking by people in 2025 — confirmed ([4](https://arxiv.org/abs/2512.04123), [2](https://www.anthropic.com/research/measuring-agent-autonomy)). The numeric shares — one source each. The Gartner forecast — common opinion.

### B. Accuracy of judgments and its spread between runs and models

**Finding.** On general tasks a strong judge agrees with people as well as people agree with each other (~80 %). On expert tasks it does worse. In triage of findings, models filter out false ones well, but at the cost of some real ones. One judge on the same input gives different verdicts from run to run.

**Evidence.**
- Zheng et al. (2023): GPT-4 as a judge reaches more than 80 % agreement with people, the level at which people agree with each other. It has biases by position, by length and in favor of itself ([9](https://arxiv.org/abs/2306.05685)).
- Szymanski et al. (2024): experts in dietetics and mental health agreed with an LLM judge in 68 % and 64 % of cases, and with each other in 75 % and 72 %. Lay people agreed with the judge in about 80 % ([10](https://arxiv.org/abs/2410.20266)).
- Industrial code review (Cihan et al., 2024): 73.8 % of automated comments were fixed, from 55 % to 90 % by project ([11](https://arxiv.org/abs/2412.18531)).
- Triage: an industrial study reports filtering out 94–98 % of false positives of static analysis at a recall of 0.75–0.88 on real defects ([12](https://dl.acm.org/doi/10.1145/3786583.3786910); I saw a summary). The preprint by Canale (2026, simulated environment): the model closes ~90 % of false alarms but loses 31–44 % of detected attacks ([13](https://arxiv.org/abs/2611.33470)).
- Between runs. τ-bench (Yao et al., 2024): an agent on gpt-4o solves fewer than 50 % of tasks, and pass^8 in retail is below 25 % ([14](https://arxiv.org/abs/2406.12045)). Haldar and Hockenmaier (2025): low self-consistency of a judge over three identical runs; pooling the runs raises agreement with people ([15](https://aclanthology.org/2025.findings-emnlp.1361/)). Atil et al. (2024–2025): at temperature 0 and a fixed seed, accuracy varies by up to 15 % across 10 runs, and the gap between the best and the worst outcome reaches 70 %. A more accurate model is more stable. Serving through the API adds spread ([16](https://arxiv.org/abs/2408.04667)).
- Between models and wordings: two judges agree in 76 % of cases (κ = 0.51), and equivalent prompt templates change the majority outcome in 25 % of cases (two small models) ([17](https://arxiv.org/abs/2606.13685)).

**Against.** Agreement on general tasks and the accuracy of industrial filtering show that triage is solvable. Accurate models have less spread ([16](https://arxiv.org/abs/2408.04667)).

**Confidence.** Instability between runs — confirmed ([14](https://arxiv.org/abs/2406.12045), [15](https://aclanthology.org/2025.findings-emnlp.1361/), [16](https://arxiv.org/abs/2408.04667)). The drop of agreement on expert tasks — one source. The asymmetry of filtering — one weak source.

### C. Does the model know what it does not know: calibration, abstention, handoff

**Finding.** Stated confidence is inflated and separates right from wrong poorly. Selective prediction and conformal risk control give the guarantee "among the answers the agent accepts, the share of disagreements with a person is ≤ α", as long as new cases resemble the calibration cases.

**Evidence.**
- Xiong et al. (2024): models inflate their stated confidence, imitating people. Agreement among several answers softens the inflation, but all techniques do poorly on tasks that need professional knowledge ([18](https://arxiv.org/abs/2306.13063)).
- Jung, Brahman and Choi (2025): the judge decides only if its calibrated confidence is above a threshold at which P(agreement with a person | the judge decided) ≥ 1 − α. A doubtful case goes to a stronger model. Where GPT-4 barely reaches 80 % agreement, the method guarantees >80 % at a coverage of almost 80 % of cases ([19](https://arxiv.org/abs/2407.18370)).
- Abbasi-Yadkori et al. (2024): conformal abstention on a small calibration sample gives a distribution-free bound on the share of hallucinations with a minimum of refusals ([20](https://arxiv.org/abs/2405.01563)).
- A reservation: a threshold chosen on a held-out sample does not guarantee the risk under a distribution shift ([21](https://arxiv.org/abs/2603.21172); I saw a summary).
- Practice: the auto mode of Claude Code passes control to a person by a counter — after 3 refusals in a row or 20 in total ([3](https://www.anthropic.com/research/claude-code-auto-mode)).

**Against.** Stated confidence still carries a signal and improves as model capability grows ([18](https://arxiv.org/abs/2306.13063)).

**Confidence.** Inflation of stated confidence — one source with a direct measurement. A guarantee under abstention is feasible — confirmed by two methods ([19](https://arxiv.org/abs/2407.18370), [20](https://arxiv.org/abs/2405.01563)), but on other tasks.

### D. Layers of checking: what they catch and where they fail together

**Finding.** Voting over independent runs removes random spread. Debate and self-critique without an outside signal add almost nothing beyond it. The errors of a critic from another model largely coincide with the errors of the judge. A checklist reduces spread, not bias. Scripts catch a violation of form, but not a wrong judgment in the right form (the last point is my inference).

**Evidence.**
- Huang et al. (2024): without outside feedback, models do not correct their reasoning. Debate at an equal number of answers loses to voting ([22](https://arxiv.org/abs/2310.01798)). Choi, Zhu and Li (2025): on seven datasets, voting gives the main part of the gain attributed to debate ([23](https://proceedings.neurips.cc/paper_files/paper/2025/file/934252acd87f254d5d4672fbde283bd2-Paper-Conference.pdf)). Zhang et al. (2025): five debate schemes on nine datasets do not consistently beat simple strategies ([24](https://d2jud02ci9yv69.cloudfront.net/2025-04-28-mad-159/blog/mad/)).
- Khan et al. (2024): when two LLM experts argue for different answers and the judge does not see the source, the judge's accuracy is 76 % for an LLM and 88 % for people, against 48 % and 60 % without debate. A persuasive advocate for one side lowers it ([25](https://arxiv.org/abs/2402.06782)).
- Panickssery, Bowman, Feng (2024): the preference for one's own texts is linearly linked to the ability to recognize them ([26](https://arxiv.org/abs/2404.13076)). Goel et al. (2025): judges inflate the scores of models similar to themselves, and the errors of models coincide more as capability grows ([27](https://arxiv.org/abs/2502.04313)). Kim et al. (2025): on 350+ models, when two models are wrong, they give the same wrong answer in 60 % of cases. The coincidence is higher within one provider, and for large models also across providers ([28](https://arxiv.org/abs/2506.07962)).
- Checklists: TICK raised exact agreement with people from 46.4 % to 52.2 % ([29](https://arxiv.org/abs/2410.03608)). CheckEval reduces the spread among 12 judge models ([30](https://arxiv.org/abs/2403.18771)).
- Formal checks: systems with write access pass a rule check before going to production ([4](https://arxiv.org/abs/2512.04123)).

**Against.** Debate helps under an asymmetry of knowledge and an adversarial presentation ([25](https://arxiv.org/abs/2402.06782)). Tuned protocols sometimes win ([24](https://d2jud02ci9yv69.cloudfront.net/2025-04-28-mad-159/blog/mad/)).

**Confidence.** Coincidence of errors and preference for one's own — confirmed ([26](https://arxiv.org/abs/2404.13076), [27](https://arxiv.org/abs/2502.04313), [28](https://arxiv.org/abs/2506.07962)). Debate is no better than voting — confirmed ([22](https://arxiv.org/abs/2310.01798), [23](https://proceedings.neurips.cc/paper_files/paper/2025/file/934252acd87f254d5d4672fbde283bd2-Paper-Conference.pdf), [24](https://d2jud02ci9yv69.cloudfront.net/2025-04-28-mad-159/blog/mad/)). The gain from a checklist — confirmed, but modest.

### E. Human oversight and approval fatigue

**Finding.** Approval of each action one by one degenerates, and the measured systems move to observation with interruption, to a classifier with escalation and to limits on the environment. A pairing of a person and an AI in decision tasks is on average worse than the better of the two. Policies of "a person checks" give a false sense of protection. I did not find a comparison of an undo window with sample checking.

**Evidence.**
- Anthropic (2026): users accept 93 % of approval requests (the measurement method is not described). The classifier that replaces them misses 17 % of 52 real overreaching actions and falsely blocks 0.4 % of 10,000 calls. Most misses are a wrong judgment of whether the user's consent covers the scale of the consequences. The mode is "not a replacement" for careful review on high-risk infrastructure ([3](https://www.anthropic.com/research/claude-code-auto-mode)).
- Anthropic (2026): requiring approval of every action "would create friction without a guaranteed safety benefit" ([2](https://www.anthropic.com/research/measuring-agent-autonomy)).
- Green (2022), 41 policies of oversight over government algorithms: they rest on the untested assumption that people are able to oversee, and they give a false sense of protection ([32](https://arxiv.org/abs/2109.05067)).
- Vaccaro, Almaatouq, Malone (2024), 106 experiments, 370 effect sizes: a pairing of a person and an AI is on average worse than the better of them alone (g = −0.23; 95 % CI −0.39 to −0.07). In decision tasks the pairing often lost to the AI alone ([31](https://www.eurekalert.org/news-releases/1062677)).
- Undo window: some actions are irreversible, and an available rollback weakens the incentive to build oversight ([33](https://arxiv.org/abs/2501.10114); I saw a summary). Only 20 % of developers kept a log or audit of the agent's actions ([34](https://arxiv.org/abs/2611.10058)).

**Against.** The Anthropic argument is an observation, not an experiment. The framework of Feng et al. keeps approval of significant actions ([1](https://arxiv.org/abs/2506.12469)).

**Confidence.** Degeneration of one-by-one approval — confirmed ([3](https://www.anthropic.com/research/claude-code-auto-mode), [32](https://arxiv.org/abs/2109.05067)). No synergy in decision tasks — one meta-analysis. Undo window against sample checking — not found.

### F. Attacks through the data the agent reads

**Finding.** Instructions injected into documents, records and pages are an unsolved problem. Defenses by prompt, by fine-tuning and by detectors are broken by an adaptive attack. What holds is a design in which untrusted text cannot cause a significant action.

**Evidence.**
- Nasr et al. (2025): 12 defenses — prompts, adversarial fine-tuning, detectors, secret knowledge — are bypassed by an adaptive attack with a success rate above 90 % for most of them, though their authors reported near-zero success. Defenses that fix the plan before reading untrusted text were not attacked: the attack barely changes the actions of such an agent ([35](https://arxiv.org/abs/2510.09023)).
- OpenAI (2025): prompt injection, like fraud and social engineering, "is unlikely to ever be fully solved". Deterministic guarantees are hard ([36](https://openai.com/index/hardening-atlas-against-prompt-injection/)).
- Beurer-Kellner et al. (2025): an agent that has taken in untrusted input must be constrained so that the input cannot cause a significant action. Six patterns, among them plan-then-execute, dual LLM and isolation of each document ([37](https://arxiv.org/abs/2506.08837)).
- CaMeL (Debenedetti et al., 2025): a privileged model builds the plan from the trusted request, and a quarantined model processes untrusted data without tools. 77 % of AgentDojo tasks are solved with provable security, against 84 % without the defense. 0 successful attacks out of 949. The authors do not claim a full solution ([38](https://arxiv.org/abs/2503.18813)).
- The classifier of auto mode does not see the results of tools, so injected text cannot argue with the checker ([3](https://www.anthropic.com/research/claude-code-auto-mode)).

**Against.** The design costs usefulness (77 % against 84 %) ([38](https://arxiv.org/abs/2503.18813)).

**Confidence.** Failure of detectors and prompt defenses against an adaptive attack — confirmed ([35](https://arxiv.org/abs/2510.09023), [36](https://openai.com/index/hardening-atlas-against-prompt-injection/), [37](https://arxiv.org/abs/2506.08837)). Effectiveness of protection by design — one benchmark set.

## 4. Candidate rules

| Mechanism | The rule in one sentence | Source | Confidence | What would refute the rule |
|--|--|--|--|--|
| Authority per class of remedy | The level "the agent decides / the agent recommends / the person decides" is set per pair (remedy, domain) by reversibility and the cost of an error; the irreversible stays with a person | [1], [5], [2] | medium | Errors of "reversible" classes found by sampling are not undone, that is, reversibility does not limit the damage |
| k runs, a decision only when unanimous | A verdict is k ≥ 3 independent runs; a disagreement sends the finding to a stronger judge or to a person | [14], [15], [16] | high (spread), medium (rule) | On a labeled sample, unanimous findings are wrong no less often than split ones |
| Threshold with a guarantee | The agent closes a finding on its own only if its calibrated confidence is above a threshold chosen on the operator's answers for a share of errors ≤ α; a change of model, prompt or domain means a new threshold | [19], [20], [21] | medium | On fresh answers of the operator, the share of errors among auto-closed findings is above α |
| Stated confidence is not a gate | The judge's self-assessed confidence does not serve as the threshold for passing a case to a person | [18] | high | The AUROC of stated confidence on one's own sample is no lower than that of agreement between runs |
| The ceiling is agreement among people | Agreement of the agent with the operator is measured against the agreement of two people on the same findings | [10], [9] | medium | People agree on the same findings almost always |
| A critic of another family, not a second vote | The critic is a model of another provider; the coincidence of its errors with the judge's is measured, and their agreement is not counted as two votes | [26], [27], [28] | high | The coincidence of errors of judge and critic is at chance level |
| A vote instead of debate | Self-correction and debate without an outside signal are not built; at an equal budget, independent runs and a vote are used | [22], [23], [24] | high | On one's own sample, debate is more accurate than a vote at an equal number of calls |
| Two sides instead of one advocate | The judge receives arguments "for reopening" and "against" from different agents | [25] | low | A two-sided presentation does not raise the judge's accuracy |
| A checklist of grounds | The judge answers yes or no on each ground of the finding before choosing a remedy | [29], [30] | medium | The spread of verdicts between runs and models does not fall |
| The agent's words are not evidence | A script checks the agent's claims about the world ("reversible", "shipped") against the records; a ban in the prompt is not a control | [8], [3] | medium | A check on ≥ 200 decisions finds no discrepancy with the agent's report (the threshold is my proposal) |
| Sampling after the action | The operator checks a random sample of closed findings and everything flagged; the share of reversals widens or narrows the authority | [3], [2], [32], [31] | medium | At equal time, one-by-one approval catches more errors than sampling |
| A quota for "keep the decision" | Verdicts that take a finding out of attention are checked by sampling more often than others: their error is silent | [13], [12] | low | The share of errors among "keep the decision" is no higher than among other remedies |
| Untrusted text without consequences | A judge that has read chats, the tracker and the web outputs only a remedy code from the closed list of remedies and references; a script writes to the record of decisions, and untrusted text goes in as quoted data | [35], [37], [38], [36] | high | A detector or prompt defense withstands an adaptive attack that knows the agent's design |
| A pinned model | The version of the judge model is pinned; a change means recalibration | [4], [16] | medium | A change of model does not change the share of errors or the agreement between runs |

## 5. Risks for an agent that decides on its own

1. **"The agent decides most findings on its own" runs ahead of documented practice.** In 2025, 74 % of deployed agents were evaluated mainly by people, and all the analyzed teams with an LLM judge backed it with a person ([4](https://arxiv.org/abs/2512.04123)). I did not find a precedent for such a share; it has to be earned by a measured share of reversals.
2. **A trace kept for undoing, with no reader, is false protection.** Oversight that is not carried out legitimizes errors ([32](https://arxiv.org/abs/2109.05067)). An available rollback weakens the incentive for oversight ([33](https://arxiv.org/abs/2501.10114)). Agent logs are rarely read ([34](https://arxiv.org/abs/2611.10058)). Without a sampling quota, a trace of the agent's decisions will go unread.
3. **"Keep the decision, with a reason" is a filtering verdict.** Filtering out the false comes at the cost of part of the real ([13](https://arxiv.org/abs/2611.33470)), and no one reviews an error of "keep the decision". It is also the best target for an attack: it leaves no trace of an action.
4. **Checking the rules of a team with an LLM judge.** A judge prefers what resembles itself ([26](https://arxiv.org/abs/2404.13076), [27](https://arxiv.org/abs/2502.04313)), and the errors of different models coincide ([28](https://arxiv.org/abs/2506.07962)). A check by "correctness criteria" done by the same family of models that wrote the finding is not independent.
5. **One run of the judge is not reproducible.** Repeating the same input may choose a different remedy ([15](https://aclanthology.org/2025.findings-emnlp.1361/), [16](https://arxiv.org/abs/2408.04667)). A trace allows undoing a decision, but not reproducing it.
6. **Reading untrusted text and writing to the record of decisions.** Remedies that write text, such as adding a condition for reopening or correcting a record, carry text from chats and the web into the record of decisions, which later runs read. The injection becomes permanent. Detectors do not protect ([35](https://arxiv.org/abs/2510.09023)); a quarantined model is needed ([37](https://arxiv.org/abs/2506.08837), [38](https://arxiv.org/abs/2503.18813)).
7. **Passing a question to the person on the agent's own doubt.** Stated confidence is inflated ([18](https://arxiv.org/abs/2306.13063)). A pairing of a person and an AI is worse than the AI alone where the AI is stronger ([31](https://www.eurekalert.org/news-releases/1062677)). The person should get the cases where the person holds knowledge outside the records (the team's intent), not all the uncertain ones. The person's answers are a noisy reference: experts disagree in a quarter of cases ([10](https://arxiv.org/abs/2410.20266)).
8. **A stated order of criteria learned from conflicts.** I did not find a source showing that an LLM judge applies a learned order of criteria consistently. An equivalent wording changes the outcome in 25 % of cases ([17](https://arxiv.org/abs/2606.13685), one weak source). This is speculation that needs measurement.

## 6. Open questions

1. The accuracy of an LLM in classifying a finding against the record of decisions into the closed list of remedies — there is no direct measurement. I searched the triage of analyzer findings, code review and judges on expert tasks and found only analogues.
2. A comparison of an undo window, one-by-one approval, sample checking and checking only what is flagged — I did not find a controlled study. A targeted search gave hypotheses ([34](https://arxiv.org/abs/2611.10058)) and practitioners' notes.
3. How fatigue depends on the number of requests — there is only the aggregate of 93 % without a description of the method. I saw the figure of 97 % (August 2026) only in secondary sources and did not check it.
4. Whether an LLM judge consistently applies an order of criteria learned from conflicts — I did not search for it within the budget.
5. The size of the sample after the action that gives a bound on the share of errors per class of remedy, and conformal guarantees under a drift of domains — the theory exists ([20](https://arxiv.org/abs/2405.01563), [21](https://arxiv.org/abs/2603.21172)), but there are no measurements for this task.
6. Widening autonomy by declared thresholds — Pan et al. do not describe it, and at Anthropic it comes from users. I did not find a published threshold.

## 7. Sources

1. Feng K. J. K., McDonald D. W., Zhang A. X. Levels of Autonomy for AI Agents. 2025. https://arxiv.org/abs/2506.12469
2. Anthropic. Measuring AI agent autonomy in practice. 2026. https://www.anthropic.com/research/measuring-agent-autonomy
3. Anthropic. How we built Claude Code auto mode. 2026. https://www.anthropic.com/research/claude-code-auto-mode
4. Pan M. Z. et al. Measuring Agents in Production. 2025. https://arxiv.org/abs/2512.04123
5. Cloud Security Alliance. Agentic AI Autonomy Levels and Control Framework v2.0. 2026. https://labs.cloudsecurityalliance.org/research/agentic-ai-autonomy-levels-control-framework-v2-csa-styled/
6. Appel R., McCrory P., Tamkin A. (Anthropic). Anthropic Economic Index report: Uneven geographic and enterprise AI adoption. 2025. https://www.anthropic.com/research/anthropic-economic-index-september-2025-report
7. Gartner. Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027. 2025. https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
8. AI Failure Index (secondary compilation). Replit AI agent deleted a production database during a code freeze. 2025. https://failureindex.ai/failures/replit-ai-deleted-production-database
9. Zheng L. et al. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. 2023. https://arxiv.org/abs/2306.05685
10. Szymanski A. et al. Limitations of the LLM-as-a-Judge Approach for Evaluating LLM Outputs in Expert Knowledge Tasks. 2024. https://arxiv.org/abs/2410.20266
11. Cihan U., Haratian V., İçöz A. et al. Automated Code Review In Practice. 2024. https://arxiv.org/abs/2412.18531
12. Authors not checked. Reducing False Positives in Static Bug Detection with LLMs: An Empirical Study in Industry. ACM, year not checked. https://dl.acm.org/doi/10.1145/3786583.3786910
13. Canale J. Dynamic Reasoning in Next-Gen Detection and Response. 2026. https://arxiv.org/abs/2611.33470
14. Yao S., Shinn N., Razavi P., Narasimhan K. τ-bench. 2024. https://arxiv.org/abs/2406.12045
15. Haldar R., Hockenmaier J. Rating Roulette: Self-Inconsistency in LLM-As-A-Judge Frameworks. 2025. https://aclanthology.org/2025.findings-emnlp.1361/
16. Atil B. et al. Non-Determinism of "Deterministic" LLM Settings. 2024–2025. https://arxiv.org/abs/2408.04667
17. Yagubyan A. The Coin Flip Judge? Reliability and Bias in LLM-as-a-Judge Evaluation. 2026. https://arxiv.org/abs/2606.13685
18. Xiong M. et al. Can LLMs Express Their Uncertainty? 2024. https://arxiv.org/abs/2306.13063
19. Jung J., Brahman F., Choi Y. Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement. 2025. https://arxiv.org/abs/2407.18370
20. Abbasi-Yadkori Y. et al. Mitigating LLM Hallucinations via Conformal Abstention. 2024. https://arxiv.org/abs/2405.01563
21. Authors not checked. Entropy Alone is Insufficient for Safe Selective Prediction in LLMs. 2026. https://arxiv.org/abs/2603.21172
22. Huang J. et al. Large Language Models Cannot Self-Correct Reasoning Yet. 2024. https://arxiv.org/abs/2310.01798
23. Choi, Zhu, Li. Debate or Vote: Which Yields Better Decisions in Multi-Agent LLMs? 2025. https://proceedings.neurips.cc/paper_files/paper/2025/file/934252acd87f254d5d4672fbde283bd2-Paper-Conference.pdf
24. Zhang et al. Multi-LLM-Agents Debate — Performance, Efficiency, and Scaling Challenges. 2025. https://d2jud02ci9yv69.cloudfront.net/2025-04-28-mad-159/blog/mad/
25. Khan A. et al. Debating with More Persuasive LLMs Leads to More Truthful Answers. 2024. https://arxiv.org/abs/2402.06782
26. Panickssery A., Bowman S. R., Feng S. LLM Evaluators Recognize and Favor Their Own Generations. 2024. https://arxiv.org/abs/2404.13076
27. Goel S. et al. Great Models Think Alike and this Undermines AI Oversight. 2025. https://arxiv.org/abs/2502.04313
28. Kim E. M., Garg A., Peng K., Garg N. Correlated Errors in Large Language Models. 2025. https://arxiv.org/abs/2506.07962
29. Cook et al. TICKing All the Boxes: Generated Checklists Improve LLM Evaluation and Generation. 2024. https://arxiv.org/abs/2410.03608
30. Lee et al. CheckEval: checklist-based LLM-as-a-Judge. 2024–2025. https://arxiv.org/abs/2403.18771
31. Vaccaro M., Almaatouq A., Malone T. W. When combinations of humans and AI are useful. Nature Human Behaviour, 2024. https://www.nature.com/articles/s41562-024-02024-1 (press release: https://www.eurekalert.org/news-releases/1062677)
32. Green B. The flaws of policies requiring human oversight of government algorithms. 2022. https://arxiv.org/abs/2109.05067
33. Authors not checked. Infrastructure for AI Agents. 2025. https://arxiv.org/abs/2501.10114
34. Authors not checked. From Delegation to Action Approval (developers and AI coding agents). 2026. https://arxiv.org/abs/2611.10058
35. Nasr M., Carlini N. et al. The Attacker Moves Second. 2025. https://arxiv.org/abs/2510.09023
36. OpenAI. Continuously hardening ChatGPT Atlas against prompt injection. 2025. https://openai.com/index/hardening-atlas-against-prompt-injection/
37. Beurer-Kellner L. et al. Design Patterns for Securing LLM Agents against Prompt Injections. 2025. https://arxiv.org/abs/2506.08837
38. Debenedetti E., Carlini N., Nasr M., Tramèr F. et al. Defeating Prompt Injections by Design. 2025. https://arxiv.org/abs/2503.18813

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
