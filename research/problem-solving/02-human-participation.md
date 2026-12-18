# Human participation: default, silence and handoff

This unit studies how a person takes part in an agent's decisions: when silence in an objection window counts as consent, what a default proposed by the agent does to the person who reviews it, and when and how a decision is handed off to a person. Research date: December 2026. The numbers in brackets point to the numbered entries of section 7.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

Silence in an objection window works as consent only for reversible and uncontroversial changes. Where it has been adopted (lazy consensus at Apache, direct final rulemaking in the USA), three things hold it up: notice to those affected, a window of fixed length, and a rule by which one reasoned objection takes the change off the default path. Apache does not accept by silence the decisions that need official approval for legal or process reasons. The absence of objections does not prove consent. The default effect is d = 0.68, automation bias is not removed by training, physicians override 49–96 % of alerts, and users of a coding agent approve 93 % of requests. So a rate of reversals near zero says nothing about the quality of oversight. Without a budget of attention, "hand off to a person" becomes a formality: real authority passes to whoever holds the information, and the mark "a person confirmed" makes the operator a moral crumple zone. A handoff threshold is more reliable when it is built on a calibrated set of admissible steps than on the confidence the model states itself. A sample measures error, and not agreement, only if the reviewer decides blind. The less often the agent calls a person, the more the team must invest in manual practice.

## 2. How the evidence is labeled

- **confirmed**: two or more independent sources agree on the finding; the unit names them.
- **one source**: the finding rests on a single source and was not checked against another.
- **preprint**: the source has not passed peer review.
- **transfer from another field**: a finding measured in another field (open-source governance, rulemaking, medicine, banking, aviation) applied to the agent; the transfer itself is not tested.
- **my proposal**: a mechanism or measure the analyst derived from the findings; no source tests it.
- **my interpretation**: the analyst's reading of a source in a setting the source does not study.
- **my inference**: a conclusion the analyst drew from the cited sources; no source states it directly.
- **high / medium / low confidence**: the analyst's rating of a candidate rule in section 4.
- **not found**: the analyst searched and did not find a source; written as "I did not find".

A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### 3.1. Silence as consent: the window, who objects, notice

**Finding.** The traditions that accept silence as consent limit it to a class of decisions and to a rule of objection.

**Evidence.**

- **Apache.** Lazy consensus is "silence gives assent" ([1](https://www.apache.org/foundation/voting.html)). The window is "usually 72 hours", and an objection "should be accompanied by a legitimate reason". A vote is kept for "the few things that need official approval for legal or process reasons": a release and the admission of a committer ([2](https://community.apache.org/committers/lazyConsensus.html)). A veto without a justification is "invalid and has no weight", and a vote lasts no less than 72 hours ([1](https://www.apache.org/foundation/voting.html)). The premise that the window follows the cost of an error is right, but in another form: at Apache the reason is the need for official approval, not the cost of an error.
- **Direct final rulemaking.** A rule takes effect if no significant adverse comment arrives. ACUS 95-4 allows this only for rules that the agency considers "noncontroversial". The requirements are: no less than 30 days for comments, entry into force no earlier than 30 days after the notice, and a separate "confirmation notice" that there were no objections. A significant comment "explains why the rule would be inappropriate"; after one, the rule is withdrawn and goes through the ordinary procedure ([4](http://library.law.fsu.edu/Digital-Collections/ABA-AdminProcedureArchive/acus/305954.html)).
- **Advice process.** Harmel-Law requires asking "everyone who will be meaningfully affected" and the experts before a decision. The advice may be declined, but it must be recorded ([3](https://martinfowler.com/articles/scaling-architecture-conversationally.html)).
- **Sociocracy.** Consent means the absence of a reasoned, paramount objection, that is, an objection tied to the aim of the circle and not to taste ([6](https://dl.acm.org/doi/pdf/10.1145/2962695.2962701), [5](https://www.researchgate.net/publication/228053863_The_sociocratic_model_of_organizing)).

**What this means for the agent.**

- The right to object belongs to everyone the decision affects: the author, the owners of the affected places, the consumers of a contract.
- An objection weighs by its argument, not by the number of votes. One reasoned objection turns the change into a handoff to a person; an objection without a reason is only recorded. One or two engineers are enough if they explain the harm of the change; taste without an argument does not count as the team's position.
- A window has a lower bound: 72 hours at Apache, 30 days at ACUS. After the window, an explicit confirmation is needed.
- A change of an API contract or of a shared library is not "noncontroversial" in the sense of ACUS, and the path of silence does not apply to it.

**Gaps.** I did not find measurements of how trust in a default changes with a window from an hour to a quarter. The cost of delay is known only from the lower bounds: 72 hours, and about 60 days at ACUS. I did not find empirical work on sociocratic consent in engineering teams: there is only a practitioner's conceptual paper and a description of the model ([6](https://dl.acm.org/doi/pdf/10.1145/2962695.2962701), [5](https://www.researchgate.net/publication/228053863_The_sociocratic_model_of_organizing)).

**Confidence.** Confirmed by three independent traditions. The transfer to the agent is my proposal and is not tested.

### 3.2. What silence means and why reversals are near zero

**Finding.** When the agent proposes and the person does not object, this is to a large extent the default effect and automation bias, not consent.

**Evidence.**

- **Default effect.** A meta-analysis of 58 studies: d = 0.68 (95 % CI 0.53–0.83). The effect is stronger when the default reads as a recommendation (endorsement) or as the status quo (endowment) ([7](https://doi.org/10.1017/bpp.2018.43)). A proposal of the agent has both features.
- **Automation bias.** Errors of omission and of commission occur in novices and in experts, they "cannot be prevented by training or instructions", and they show up in teams ([8](https://pubmed.ncbi.nlm.nih.gov/21077562)). A review of 74 studies: the bias grows with workload, complexity and time pressure ([9](https://doi.org/10.1136/amiajnl-2011-000089)).
- **Clinic.** Alerts are overridden in 49–96 % of cases ([10](https://interruptions.net/literature/Sijs-JAmMedInformAssoc06.pdf)). Among 112 physicians, the probability of accepting a reminder fell by 30 % with each additional reminder per visit and by 10 % with each 5 percentage points of the share of repeated ones. There is no link with workload ([11](https://pubmed.ncbi.nlm.nih.gov/28395667/)).
- **Coding agent.** Users approve 93 % of permission requests, and this leads to approval fatigue, "where people stop paying close attention" ([12](https://www.anthropic.com/engineering/claude-code-auto-mode)).
- **The log as a formality.** Bainbridge (1983): "people can write down numbers without noticing what they are" ([14](https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf)).

Aghion and Tirole distinguish formal authority (the right to decide) from real authority (actual control). A subordinate's real authority grows with the superior's overload (a large span of control), with urgency, with lenient rules and with the measurement of results ([19](https://dash.harvard.edu/bitstream/1/4554125/1/Aghion_FormalRealA.pdf)). An operator with a large queue of questions decides alone formally, but real authority lies with the agent.

A moral crumple zone, after Elish, is responsibility attributed to a person with limited control; it "protects the integrity of the technological system, at the expense of the nearest human operator" ([16](https://estsjournal.org/index.php/ests/article/download/260/177/)). Green analyzed 41 policies of mandatory human oversight of algorithms in government. His conclusion: people do not perform the intended functions of oversight, the policies create "a false sense of security", and an institutional oversight is needed that justifies human participation empirically ([17](https://arxiv.org/pdf/2109.05067)).

**What this means for the agent.** Reversals near zero are compatible both with a good agent and with a counterweight that does not work. The sources give no signs that tell kinds of silence apart. The mechanisms above suggest these (my proposal): whether the question to the person was opened before the end of the window; how much time was spent on it; the share accepted without a change; agreement with a blind sample; a burst of acceptances before a vacation. The log must distinguish "confirmed after reading" from "did not object in the window".

**Confidence.** Automation bias and fatigue are confirmed by four independent sources. The 93 % is one report of a vendor, and its method of measurement is not described. The transfer of Aghion–Tirole to the pair "operator – agent" is my interpretation.

### 3.3. Handoff to a person: capacity, deadline, an unavailable person

**Finding.** A person's capacity for handoffs is finite. Beyond it, a handoff in fact becomes a decision to "keep" or a formal approval.

**Evidence.**

- **Google SRE.** An incident takes 6 hours on average, so a 12-hour shift holds no more than two. Alerts once an hour or more often tire people, and the serious ones get less attention ([13](https://sre.google/sre-book/being-on-call/)).
- **Coding agent.** After 3 refusals in a row or 20 in a session, the decision passes to a person, and without an interface the process ends ([12](https://www.anthropic.com/engineering/claude-code-auto-mode)). An observed failure triggers the handoff, not the model's self-assessment.

I did not find a direct study. Bainbridge: if a shutdown is simple and cheap, the system should shut down automatically. If a reliable fast response is unattainable, the process "should not be built if the costs of failure are unacceptable" ([14](https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf)). In the record of decisions, the safe stop corresponds to refusing to change the record while a handoff with a deadline stays open. ACUS lets silence through only to the noncontroversial ([4](http://library.law.fsu.edu/Digital-Collections/ABA-AdminProcedureArchive/acus/305954.html)). Waiting changes the choice only if the unchanged record does harm by itself; then a second addressee is needed (my proposal).

Even the calibrated KnowNo sometimes asks when it need not and sometimes acts without asking ([21](https://arxiv.org/pdf/2402.06529)). I did not find data that LLM agents overuse handoffs because errors are not equally visible. Harmel-Law describes people who take decisions "off-the-grid" for fear of being "shouted down" ([3](https://martinfowler.com/articles/scaling-architecture-conversationally.html)), but does not measure it. A meta-analysis of more than 100 experiments: the combination "human + AI" is on average worse than the better of the two alone, with losses in decision tasks. There is a gain when the human is stronger than the AI ([25](https://arxiv.org/abs/2405.06087)). Hence the rule: hand off what the person knows more about than the agent, not everything the agent is unsure of.

**What this means for the agent.** A daily budget of handoffs per operator is needed, computed from the measured time of one handoff. The hidden reserve is measured by the size and the age of the queue. A handoff has a second addressee and a deadline, and after the deadline it is marked overdue and does not quietly turn into "keep".

**Confidence.** Capacity and fatigue are confirmed (SRE, Ancker, van der Sijs). The 3/20 threshold is one source. The rule for the irreversible is my inference.

### 3.4. How to show a recommendation and what a sample measures; banks and aviation

**Finding.** If a ready recommendation is shown before the person's judgment, the review loses its use.

**Evidence.**

- **Goddard et al.** Among the measures against the bias are accountability, the place of the advice on the screen, and "providing information rather than recommendations" ([9](https://doi.org/10.1136/amiajnl-2011-000089)).
- **Buçinca et al.** (N = 199). Cognitive forcing functions, among them the requirement to decide before the AI's answer is shown, significantly reduced overreliance on the AI. But the combination still fell short of the model alone, and participants liked the effective forms less ([24](https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca21trust.pdf)).
- **Bainbridge.** A human can check a machine only at the meta level, and if the machine decides because the human's judgment is worse, "The human monitor has been given an impossible task" ([14](https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf)).

**Banks.** In a laboratory corruption game, the four-eyes principle increased corruption ([28](https://www.econstor.eu/bitstream/10419/104346/1/lmu-mdp_2011-03.pdf)). Lambsdorff's review explains this by solidarity and the diffusion of responsibility ([29](https://www.econstor.eu/bitstream/10419/125558/1/844794015.pdf)). Practitioners write that the second reviewer approves on the mark of the first, especially as the queue grows ([31](https://zampapartners.com/insights/the-four-eyes-principle-in-sanctions-monitoring)); the reliability of this source is low. I did not find regulatory sources on limits by the cost of an error.

**Aviation.** Wrong use or non-use of a checklist is often named as a factor in accidents; its use is influenced by culture, cockpit resource management and production pressure ([30](https://journals.sagepub.com/doi/10.1177/001872089303500209)). This is one source. The limit of the transfer: a checklist checks a finite set of steps, while findings form an open set of judgments. A question to the person is closer to a clinical alert.

**What this means for the agent.** A sample measures error only if the reviewer decides blind and compares afterwards; otherwise it measures agreement. A question to the person shows the facts and the options first, and the agent's recommendation after the answer. Two reviewers are not independent if both see the agent's verdict.

**Confidence.** The benefit of showing information instead of a recommendation is confirmed (Goddard, Buçinca, Bainbridge). The transfer from banking has low confidence.

### 3.5. The handoff threshold: red flags or calibrated uncertainty

**Finding.** The confidence number a model states does not measure the probability of an error without calibration on outcomes.

**Evidence.**

- **Xiong et al.** (ICLR 2024, five models): LLMs "tend to be highly overconfident when verbalizing their confidence" ([22](https://arxiv.org/pdf/2306.13063)).
- **Tian et al.** (EMNLP 2023): in models after RLHF, the stated confidence is often better calibrated than token probabilities, and a prompt with temperature scaling lowers ECE by more than 50 % ([23](https://aclanthology.org/2023.emnlp-main.330/)). Both works were done on question-answering benchmarks.
- **KnowNo** (2023). The choice is posed as a multiple-choice question. Conformal prediction on a calibration set builds a set of admissible options, and if it holds more than one, the system calls a person. The guarantee: success with probability 1−ε with minimal help. On ambiguous scenarios there are up to 24 % fewer requests than with a simple threshold ([20](https://arxiv.org/abs/2307.01928)). The guarantee holds only if the calibration set resembles future cases.

**What this means for the agent.** The closed list of remedies is exactly such a choice among options. "Hand off to a person" applies when the calibrated set holds more than one step. The calibration set comes from reversed decisions and from the blind sample. Without these labels, a threshold on stated confidence measures the model's manner, not the risk. Hard constraints work as red flags without computation. I did not check standing orders for nurses.

**Confidence.** Overconfidence is confirmed with a reservation: the two works differ in degree. KnowNo is one source plus a critique ([21](https://arxiv.org/pdf/2402.06529)).

### 3.6. Erosion of skill and out-of-the-loop

**Finding.** The less often a person decides, the worse that person decides when called.

**Evidence.**

- **Bainbridge.** Skills deteriorate without use. The most successful automation needs the largest investment in training. He proposes brief manual control in every shift and a simulator ([14](https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf)).
- **Endsley and Kiris.** The out-of-the-loop problem under full automation is significantly stronger than at intermediate levels ([15](https://doi.org/10.1518/001872095779064555)).
- **Google SRE.** Each engineer is on call at least once or twice a quarter. Gaps in knowledge show up only during an incident, and the "Wheel of Misfortune" trains the analysis ([13](https://sre.google/sre-book/being-on-call/)).
- **Colonoscopy.** After three months of work with AI, the adenoma detection rate in colonoscopies without AI fell from 28 % to 22 % (an observational study) ([26](https://pubmed.ncbi.nlm.nih.gov/40816301/)).
- **MIT preprint** (54 participants): LLM users had the weakest EEG connectivity; the term "cognitive debt" is introduced ([27](https://arxiv.org/abs/2506.08872)).

**What this means for the agent.** Signs:

- the share of findings that engineers decided themselves;
- the accuracy of their blind decisions;
- the time per handoff;
- the share of engineers who decided no finding in a quarter.

Countermeasures: a rotation in which each engineer decides a sample of findings blind, and a summary of the agent's decisions visible to the team.

**Confidence.** Confirmed (Bainbridge, Endsley–Kiris, Budzyń, SRE). "Cognitive debt" is one preprint.

## 4. Candidate rules

| Mechanism | Rule in one sentence | Source | Confidence | What would refute the rule |
|--|--|--|--|--|
| Class of decision for silence | Only reversible changes of a record within one area are accepted by silence; a contract, a shared library, a legal matter and anything irreversible are accepted only by an explicit answer | [1], [2], [4] | medium | Contracts accepted by silence produce neither a rollback nor a complaint in half a year |
| Reasoned objection | An objection with an argument about harm turns the change into a handoff to a person, and one without an argument is only recorded | [1], [4], [5] | high for people, medium for the agent | Reasoned objections block changes en masse without a later change of the decision |
| Notice to those affected | Before a change, the author, the owners of the affected places and the consumers of a contract are notified, and their argument weighs as much as the author's | [3], [4] | medium | More than half of the notices are not opened before the end of the window |
| Window and confirmation | The window is no shorter than 72 hours, and at its end an explicit record of entry into force is made | [2], [4] | medium | Errors after a window are found no less often than without a window |
| Budget of handoffs | The number of handoffs per day is limited by the measured time of one handoff, and the excess is deferred with a deadline | [13], [11] | medium | The accuracy of the blind sample does not fall as the number of handoffs grows |
| Deadline and second addressee | An unanswered handoff goes to a second addressee and is marked overdue; the size and age of the queue are visible | my proposal from [13], [19] | low | Overdue handoffs do not pile up even without the rule |
| Blind sample | The reviewer decides before the agent's step is shown | [9], [24] | high | Blind and open reviews give the same share of disagreements |
| Information before recommendation | A question to the person shows the facts and the options, and the recommendation opens after the answer | [9], [24] | medium | Time grows and accuracy does not change |
| Signs of formal approval | A growing share accepted without a change, with falling time, signals fatigue; zero reversals do not prove the agent right | [10], [11], [12], [17] | medium | Acceptance ≥ 95 % with short time coincides with high accuracy of the blind sample |
| Conformal threshold | Hand off when the calibrated set holds more than one step; do not use uncalibrated confidence in the threshold | [20], [22], [23] | medium | On labeled outcomes, the set does not give the stated coverage |
| Irreversible without a person | If no person is available, do not change the record and keep the handoff open | my inference from [14], [4] | low | The unchanged record did more harm than a wrong change |
| Reversals lower authority | N reversals in a row in an area move it from "the agent decides" to "the agent recommends" | my proposal from [12] | low | After the lowering, the share of reversals does not change |
| Manual practice | Each engineer decides a sample of findings blind once a quarter | [13], [14], [15] | medium | The accuracy of blind decisions does not fall as autonomy grows |
| Trail of responsibility | A decision names the rule and who approved it, and the mark distinguishes "read" from "did not object" | [16], [17], [18] | medium | The analysis of errors does not rely on this distinction |

## 5. Risks for an agent that decides on its own

1. **The mark "a person confirmed" as a safeguard.** Human oversight gives a false sense of security ([17](https://arxiv.org/pdf/2109.05067)), responsibility falls on the nearest operator ([16](https://estsjournal.org/index.php/ests/article/download/260/177/)), and a record can be kept without seeing what is recorded ([14](https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf)). A trail for reversal does not by itself make a decision accountable.
2. **The model of decisions learns from formal approvals.** The stated order of criteria is derived from which criterion won in conflicts. If wins are counted by the approvals of an overloaded operator, the model will learn the agent's preferences ([7](https://doi.org/10.1017/bpp.2018.43), [8](https://pubmed.ncbi.nlm.nih.gov/21077562), [19](https://dash.harvard.edu/bitstream/1/4554125/1/Aghion_FormalRealA.pdf)). This is my inference; there is no direct study.
3. **One operator is not four eyes.** There is no independent review, and even two people diffuse responsibility ([29](https://www.econstor.eu/bitstream/10419/125558/1/844794015.pdf)).
4. **A handoff can lower accuracy.** When the AI is stronger than the person, the combination does worse than the AI in decision tasks ([25](https://arxiv.org/abs/2405.06087)).
5. **The irony of automation.** The rarer the handoff, the less ready the person ([14](https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf), [15](https://doi.org/10.1518/001872095779064555)), and a design without manual practice has nothing against this. A queue of questions to the person far above the SRE norm of two analyses per shift ([13](https://sre.google/sre-book/being-on-call/)) already shows overflow.
6. **A threshold on the agent's confidence** without calibration measures the model's manner ([22](https://arxiv.org/pdf/2306.13063)).
7. **A window while the person is absent** turns a vacation into consent. ACUS requires notice and an explicit confirmation ([4](http://library.law.fsu.edu/Digital-Collections/ABA-AdminProcedureArchive/acus/305954.html)); a design without a confirmation step lacks this.

## 6. Open questions

1. Which signs distinguish consent from inattention, absence and submission? I did not find studies; I searched under lazy consensus, sociocracy and automation bias.
2. How does consent in the sense of sociocracy work in engineering teams? There are no peer-reviewed empirical works.
3. How does the length of the window affect trust and the cost of delay? Only the lower bounds are known.
4. Through which channel do a customer and a neighboring team learn of a change of a contract? I did not search: the budget went to the core of the unit.
5. How have banks set limits by the cost of an error, and what do regulators require against a formal second signature? I did not find regulatory sources.
6. Do agents overuse handoffs because errors are not equally visible? There are no direct data.
7. When can the step "hand off to a person" be removed from the list? I did not find sources.
8. How are standing orders for nurses set up? I did not search.
9. Why do developers of agent systems not discuss the moral crumple zone openly? It has not been studied empirically; Green explains it in part.

## 7. Sources

1. The Apache Software Foundation. Voting Process. https://www.apache.org/foundation/voting.html
2. The Apache Software Foundation. Lazy Consensus. https://community.apache.org/committers/lazyConsensus.html
3. Harmel-Law, A. Scaling the Practice of Architecture, Conversationally. 2021. https://martinfowler.com/articles/scaling-architecture-conversationally.html
4. ACUS. Recommendation 95-4: Procedures for Noncontroversial and Expedited Rulemaking. 1995. http://library.law.fsu.edu/Digital-Collections/ABA-AdminProcedureArchive/acus/305954.html
5. Romme, G., Endenburg, G. The sociocratic model of organizing (I did not check the year). https://www.researchgate.net/publication/228053863_The_sociocratic_model_of_organizing
6. Eckstein, J. Sociocracy: An Organization Model for Large-Scale Agile Development. 2016. https://dl.acm.org/doi/pdf/10.1145/2962695.2962701
7. Jachimowicz, J. et al. When and why defaults influence decisions. 2019. https://doi.org/10.1017/bpp.2018.43
8. Parasuraman, R., Manzey, D. Complacency and bias in human use of automation. 2010. https://pubmed.ncbi.nlm.nih.gov/21077562
9. Goddard, K., Roudsari, A., Wyatt, J. Automation bias: a systematic review. 2012. https://doi.org/10.1136/amiajnl-2011-000089
10. van der Sijs, H. et al. Overriding of drug safety alerts in CPOE. 2006. https://interruptions.net/literature/Sijs-JAmMedInformAssoc06.pdf
11. Ancker, J. et al. Effects of workload, work complexity, and repeated alerts on alert fatigue. 2017. https://pubmed.ncbi.nlm.nih.gov/28395667/
12. Anthropic Engineering. Claude Code auto mode. 2026. https://www.anthropic.com/engineering/claude-code-auto-mode
13. Google. Site Reliability Engineering: Being On-Call. 2016. https://sre.google/sre-book/being-on-call/
14. Bainbridge, L. Ironies of Automation. 1983. https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf
15. Endsley, M., Kiris, E. The Out-of-the-Loop Performance Problem and Level of Control in Automation. 1995. https://doi.org/10.1518/001872095779064555
16. Elish, M. C. Moral Crumple Zones. 2019. https://estsjournal.org/index.php/ests/article/download/260/177/
17. Green, B. The flaws of policies requiring human oversight of government algorithms. 2022. https://arxiv.org/pdf/2109.05067
18. Santoni de Sio, F., van den Hoven, J. Meaningful Human Control over Autonomous Systems. 2018. https://doi.org/10.3389/frobt.2018.00015
19. Aghion, P., Tirole, J. Formal and Real Authority in Organizations. 1997. https://dash.harvard.edu/bitstream/1/4554125/1/Aghion_FormalRealA.pdf
20. Ren, A. et al. Robots That Ask For Help. 2023. https://arxiv.org/abs/2307.01928
21. Introspective Planning (I did not check the authors). 2024. https://arxiv.org/pdf/2402.06529
22. Xiong, M. et al. Can LLMs Express Their Uncertainty? 2024. https://arxiv.org/pdf/2306.13063
23. Tian, K. et al. Just Ask for Calibration. 2023. https://aclanthology.org/2023.emnlp-main.330/
24. Buçinca, Z., Malaya, M., Gajos, K. To Trust or to Think. 2021. https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca21trust.pdf
25. Vaccaro, M., Almaatouq, A., Malone, T. When combinations of humans and AI are useful. 2024. https://arxiv.org/abs/2405.06087
26. Budzyń, K. et al. Endoscopist deskilling risk after exposure to AI in colonoscopy. 2025. https://pubmed.ncbi.nlm.nih.gov/40816301/
27. Kosmyna, N. et al. Your Brain on ChatGPT (preprint). 2025. https://arxiv.org/abs/2506.08872
28. Schikora, J. Bringing the Four-Eyes-Principle to the Lab. 2011. https://www.econstor.eu/bitstream/10419/104346/1/lmu-mdp_2011-03.pdf
29. Lambsdorff, J. Preventing Corruption by Promoting Trust (2015, by the series number). https://www.econstor.eu/bitstream/10419/125558/1/844794015.pdf
30. Degani, A., Wiener, E. Cockpit Checklists: Concepts, Design, and Use. 1993. https://journals.sagepub.com/doi/10.1177/001872089303500209
31. Zampa Partners. The Four Eyes Principle in Sanctions Monitoring (low reliability). https://zampapartners.com/insights/the-four-eyes-principle-in-sanctions-monitoring

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
