# Responsibility, legitimacy and trust

This unit studies who answers for a decision that an AI agent makes instead of a person, what makes such a decision legitimate and trusted by a team, how trust in the agent is calibrated by a sample audit, and what the law requires. Research date: December 2026. An author and year in square brackets is an inline link to the source; section 7 lists every source by number.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

"Pass it to a person" is not the safest default. A person without time, authority and competence does not catch the errors of the automation. Such a person becomes a "crumple zone" that takes the blame, and the person's signature legitimizes the system ([Green 2022](https://arxiv.org/pdf/2109.05067), [Elish 2019](https://estsjournal.org/index.php/ests/article/download/260/177/)). A long queue of questions to one operator is exactly such a condition. The agent's authority derives from recognition by the team ([Tyler 2006](https://www.annualreviews.org/doi/10.1146/annurev.psych.57.102904.190038)). Recognition grows when the people affected have a voice, even one given after the decision ([Lind et al. 1990](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Justice/Lind_et_al_1990_Voice_control.pdf)), and when they can correct the automation ([Dietvorst et al. 2018](https://faculty.wharton.upenn.edu/wp-content/uploads/2016/08/Dietvorst-Simmons-Massey-2018.pdf)). But explanations raise agreement with a wrong conclusion too, unless they make checking cheaper ([Bansal et al. 2021](https://arxiv.org/pdf/2006.14779), [Vasconcelos et al. 2023](https://cicl.stanford.edu/papers/vasconcelos2023explanations.pdf)). Calibration of trust is measured by a sample audit ([Lee & See 2004](https://scispace.com/pdf/trust-in-automation-designing-for-appropriate-reliance-2uiy4o89ga.pdf), [Schemmer et al. 2023](https://arxiv.org/pdf/2302.02187)). A panel of LLM judges is not independent in such an audit ([Kim et al. 2025](https://arxiv.org/abs/2506.07962)). EU law today does not touch decisions about code. The regime changes when the agent evaluates people or allocates work to them by their behavior ([AI Act, Annex III item 4(b)](https://artificialintelligenceact.eu/annex/3/)). The nearest path there is the agent reading the team's chats.

## 2. How the evidence is labeled

- **confirmed**: two or more sources support the statement.
- **one source**: one source supports the statement.
- **not found**: I searched for evidence and did not find it.
- **not verified**: the analyst did not check the statement or the detail against its source.
- **from the abstract**: the figures are taken from the abstract of the work, not from its full text.
- **analyst's proposal**: the analyst's assumption or proposal; no source tests it.
- **my proposal, my adaptation**: the analyst's own proposal, or a measure the analyst adapted from a source; no source tests it in this form.
- **my conclusion, my reading**: the analyst's inference from the cited sources.
- **extrapolation, analogy**: a finding carried from the setting where it was measured into another setting.
- **high, medium, low** (in section 4): the analyst's confidence in a candidate rule.
- A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### 3.1. Who is responsible, and is "pass it to a person" safe

**Finding.** A person at the end of the chain does not close the responsibility gap. The one who must answer is the one who set up the mechanism and owns the domain, not the one who last pressed the button.

**Evidence.**
- The operator of a learning machine cannot predict its behavior and therefore cannot answer for it by traditional standards ([Matthias 2004](https://philpapers.org/rec/MATTRG)).
- There are four gaps: culpability, moral accountability, public accountability and active (forward-looking) responsibility. They arise in non-learning systems too. The remedy is meaningful human control with the conditions of tracking and tracing ([Santoni de Sio & Mecacci 2021](https://link.springer.com/content/pdf/10.1007/s13347-021-00450-x.pdf)).
- On the cases of Three Mile Island and Air France 447: a "moral crumple zone" protects the system at the cost of the nearest operator, who had little control ([Elish 2019](https://estsjournal.org/index.php/ests/article/download/260/177/)).
- Green studied 41 policies of human oversight of algorithms. People cannot perform the oversight expected of them. "Meaningful" oversight is defined nowhere. The policies themselves legitimize flawed algorithms. Green proposes institutional oversight ([Green 2022](https://arxiv.org/pdf/2109.05067)).
- The law requires that oversight be assigned to people with "the necessary competence, training and authority" ([AI Act, Art. 26(2)](https://artificialintelligenceact.eu/article/26/)).
- Ringi is bottom-up approval in which a document circulates ([Machizawa, Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1002/9781118339893.wbeccp459)). A manager who puts a seal on it bears limited responsibility. The diffusion makes it hard to admit that an earlier decision was a mistake ([Ala & Cordeiro](https://go.gale.com/ps/i.do?asid=dd34ae02&id=GALE%7CA70659001&it=r&p=AONE&sid=AONE&u=googlescholar&v=2.1)).
- The functions of a manager. People explain the fairness of a manager's decisions by the manager's authority, and the fairness of an algorithm's decisions by its efficiency. A human decision also gives social recognition ([Lee 2018](https://philpapers.org/rec/LEEUPO)). My conclusion: a panel of judges gives an explanation (moral accountability), but neither culpability nor active responsibility.

**Against.** Green and Elish studied high-stakes decisions. Carrying their findings to internal engineering decisions is an extrapolation.

**Confidence.** "A person in the chain is not responsibility" is confirmed by three sources. Ringi: one source. The loss of prioritization and context: not found.

### 3.2. What trust and legitimacy rest on

**Finding.** Trust in a decision without a manager's signature rests on a procedure that the team recognizes as fair. Its core is voice and the ability to correct. A sufficient trace names the agent's accuracy in the domain, the rule applied, the criterion served and the way to revoke the decision. Without recognition, formally granted authority stays on paper: people bypass it.

**Evidence.**
- Legitimacy makes people comply with decisions voluntarily, from a sense of obligation. Influence by power alone is hard ([Tyler 2006](https://www.annualreviews.org/doi/10.1146/annurev.psych.57.102904.190038)).
- With 179 participants, voice both before and after the decision raised the rating of procedural fairness compared with no voice. Voice before the decision raised it more ([Lind et al. 1990](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Justice/Lind_et_al_1990_Voice_control.pdf)). The effect holds even when the outcome is opposite to the speaker's position ([OECD 2016](https://www.oecd.org/content/dam/oecd/en/publications/reports/2016/12/perceived-fairness-and-regulatory-policy_054cc819/1629d397-en.pdf)).
- With the right to change an algorithm's forecast, even in a limited way, people used the algorithm more often and forecast more accurately ([Dietvorst et al. 2018](https://faculty.wharton.upenn.edu/wp-content/uploads/2016/08/Dietvorst-Simmons-Massey-2018.pdf)).
- The bases of trust in automation are performance, process and purpose ([Lee & See 2004](https://scispace.com/pdf/trust-in-automation-designing-for-appropriate-reliance-2uiy4o89ga.pdf)).
- The legal minimum of a trace: human intervention and the right to express one's view and to contest ([GDPR, Art. 22(3)](https://gdpr-info.eu/art-22-gdpr/)); the right to "disregard, override or reverse" the output ([AI Act, Art. 14(4)(d)](https://artificialintelligenceact.eu/article/14/)). Contestability as a property of design: [Alfrink et al. 2022](https://research.tudelft.nl/en/publications/contestable-ai-by-design-towards-a-framework/). People can contest without knowledge of the subject, including as a group ([Lyons et al. 2021](https://dl.acm.org/doi/abs/10.1145/3449180)).
- Signs of lost trust. Abandonment of automation (disuse) is usually caused by false alarms. Automation introduced without regard to people produces both disuse and overtrust ([Parasuraman & Riley 1997](https://scispace.com/papers/humans-and-automation-use-misuse-disuse-abuse-4z7c2r6dfn)). After seeing the same error, people lose confidence in an algorithm faster than in a human ([Dietvorst et al. 2015](https://psycnet.apa.org/doiLanding?doi=10.1037%2Fxge0000033)).
- The first reaction. In tasks of "human" judgment, an algorithm's decisions seem less fair and provoke more negative emotion. People also see the algorithm as a tool of surveillance ([Lee 2018](https://philpapers.org/rec/LEEUPO)). Experienced professionals relied on the algorithm less than novices did, and this lowered their accuracy ([Logg et al. 2019](http://www.jennlogg.com/uploads/2/8/9/2/2892148/algorithm_appreciation__logg_minson_moore_2019_.pdf)). So the intuition "a machine must not do this" does not by itself prove a risk, although real threats stand behind it (sections 3.3 and 3.6).

**Against.** Laypeople value an algorithm's advice above a human's ([Logg et al. 2019](http://www.jennlogg.com/uploads/2/8/9/2/2892148/algorithm_appreciation__logg_minson_moore_2019_.pdf)). A review of 58 studies finds a wide spread of fairness measures. The data are almost entirely Western, and 11 works studied the consequences ([Starke et al. 2022](https://journals.sagepub.com/doi/pdf/10.1177/20539517221115189)).

**Confidence.** The effects of voice and control are confirmed (Lind, Dietvorst 2018, Tyler). Emotions by type of task: one source, and the sample is not of engineers. The set of signs of lost trust is my proposal. I did not check the court of biys against primary sources.

### 3.3. Calibrating trust by a sample audit

**Finding.** Calibration is checked on an audited sample: the agent's error rate is compared with which of its decisions people revoke and which they keep. A long explanation does not help. What helps is a trace after which checking is easier than agreeing, and a forcing step.

**Evidence.**
- Calibration is the match between trust and the capabilities of the automation. Resolution is whether trust distinguishes levels of reliability ([Lee & See 2004](https://scispace.com/pdf/trust-in-automation-designing-for-appropriate-reliance-2uiy4o89ga.pdf)). An example of poor resolution is equal trust in systems with 60 % and 90 % reliability ([NASA 2020](https://ntrs.nasa.gov/api/citations/20205003378/downloads/NASA-TM-20205003378.pdf)).
- RAIR is the share of correct advice accepted among all correct advice. RSR is the share of correct rejections of wrong advice ([Schemmer et al. 2023](https://arxiv.org/pdf/2302.02187)).
- With 1,626 participants, explanations raised reliance on a wrong recommendation too and did not outperform showing the model's confidence ([Bansal et al. 2021](https://arxiv.org/pdf/2006.14779)).
- Forcing functions (one's own judgment first) reduced overreliance more than explanations did, but people liked them less ([Buçinca et al. 2021](https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca21trust.pdf)).
- Explanations reduce overreliance when they make checking cheaper ([Vasconcelos et al. 2023](https://cicl.stanford.edu/papers/vasconcelos2023explanations.pdf)). The regulator requires awareness of the tendency toward automatic reliance ([AI Act, Art. 14(4)(b)](https://artificialintelligenceact.eu/article/14/)).

**Measure (my adaptation).** For each pair "domain × kind of remedy", the audit yields: the agent's error rate; the share revoked by people among the erroneous decisions (an analog of RSR); the share kept among the correct ones (an analog of RAIR). Resolution is good if the acceptance rate across domains falls as the error rate rises.

**Against.** The Schemmer measure assumes that the human decides first. In a system where the agent decides, this is usually not so.

**Confidence.** The definitions and the effect of explanations are confirmed. The measure for the agent is my proposal.

### 3.4. The cost of the apparatus, and who stays outside the record

**Finding.** I did not find evidence for "more control is better". There is evidence for the opposite: external approval of changes worsens delivery. I did not find a comparison of the cost of the apparatus with the cost of the errors it prevents, nor measurements of who drops out of the record of decisions.

**Evidence.**
- Under external approval of changes (a CAB or a senior manager), respondents were 2.6 times more likely to fall into the low-performance group. This rests on more than 31,000 responses over six years ([DORA 2019](https://dora.dev/research/2019/dora-report/2019-dora-accelerate-state-of-devops-report.pdf)). There is no evidence that formal external review lowers the change failure rate. DORA recommends peer review and automation ([DORA](https://dora.dev/capabilities/streamlining-change-approval/)).
- In a study of ADRs, two teams of 8 and 6 people ran a system for 19,000 employees. 83 % of the six people interviewed said that decisions are documented rarely or occasionally. Another developer reviewed an ADR, and a developer forum discussed it; users were not in the loop ([Ahmeti et al. 2024](https://rebekkaa.github.io/files/2024_ECSA.pdf)). About half of 900+ repositories with ADRs hold fewer than five records ([Buchgeher et al. 2023](https://www.researchgate.net/publication/371709784_Using_Architecture_Decision_Records_in_Open_Source_Projects-An_MSR_Study_on_GitHub)).

**Against.** The DORA data come from one research project and are survey-based and correlational. The Buchgeher figures are taken from the abstract.

**Confidence.** The harm of external approval: one source (the DORA project). The exclusion of the people affected: not found.

### 3.5. Chats, consent and law

**Finding.** An employee's consent is a weak basis. If the record of decisions names the author of a chat message, reading the chat becomes surveillance of people. EU law does not regulate decisions about code, but it does regulate conclusions about people.

**Evidence.**
- An employee can hardly refuse consent to an employer without fear of consequences. Free consent is possible only in exceptional cases ([EDPB 05/2020](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_202005_consent_en.pdf)).
- A meta-analysis of 70 samples: monitoring has no relation to performance (r = −0.01); its relation to counterproductive behavior is r = 0.09 ([Siegel et al. 2022](https://www.sciencedirect.com/science/article/pii/S2451958822000616)).
- After the 2013 reports of surveillance, views of "sensitive" Wikipedia articles fell by almost 30 %, and the trend changed for a long time ([Penney 2016](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2769645); [Citizen Lab](https://citizenlab.ca/2016/04/jon-penney-publishes-paper-chilling-effects-online-surveillance/)).
- High risk covers systems that allocate tasks by individual behavior or evaluate people's work ([AI Act, Annex III item 4(b)](https://artificialintelligenceact.eu/annex/3/)). In that case workers are informed in advance, and logs are kept for at least six months ([Art. 26(6–7)](https://artificialintelligenceact.eu/article/26/)). Annex III applies from 2 December 2027 ([artificialintelligenceact.eu](https://artificialintelligenceact.eu/article/14/)) after the postponement by the Digital Omnibus ([sota.io](https://sota.io/blog/eu-ai-act-digital-omnibus-final-adoption-december-2027-delay-explained-2026)). I did not check EUR-Lex.
- GDPR Art. 22 concerns solely automated decisions with significant effects on the data subject ([GDPR](https://gdpr-info.eu/art-22-gdpr/)). By my reading, a decision about code does not fall under it. I did not find a legal commentary.

**Against.** Penney studied state surveillance, and Siegel studied performance monitoring. There is no direct study of an agent reading a work chat.

**Confidence.** The norms come from the primary source. The chilling effect is confirmed in adjacent settings; carrying it to chats is an analyst's proposal. The team's jurisdiction is not named; I considered only the EU.

### 3.6. The agent's voice, disagreement among agents, and the memory of "why"

**Finding.** It is useful to mark a reversible resolution by the agent as the position of one "champion", which does not mean the team's agreement, on the model of the Rust language team. Agreement among LLM judges is weak evidence; their disagreement is a strong signal. A "why" survives a change of people only if it points to grounds that can be checked.

**Evidence.**
- Rust: an experiment is a "champion's decision". It goes ahead if no one on the team has asked for escalation before FCP. Approval "does not mean support for the feature"; objections are recorded without blocking ([Rust lang team](https://lang-team.rust-lang.org/how_to/experiment.html)). Experiments are open to trusted participants ([RFC 3764](https://rust-lang.github.io/rfcs//3764-Project-Goals-2025h1.html)).
- When both models of a pair err on HELM, they agree in about 60 % of cases against 1/3 by chance. A judge inflates the scores of models that share its errors ([Kim et al. 2025](https://arxiv.org/abs/2506.07962)). LLM evaluators prefer their own texts ([Panickssery et al. 2024](https://arxiv.org/abs/2404.13076)).
- Chain-of-thought reasoning can be systematically wrong: a model justifies an answer that a hidden cue pushed it toward, without mentioning the cue. The accuracy of GPT-3.5 fell by as much as 36.3 % ([Turpin et al. 2023](https://arxiv.org/abs/2305.04388)).
- Implicit design decisions "evaporate" into the architecture ([Jansen & Bosch 2005](https://research.rug.nl/en/publications/software-architecture-as-a-set-of-architectural-design-decisions/)).

**Against.** The work [arXiv 2512.23032](https://arxiv.org/pdf/2512.23032) disputes Turpin; I did not open its text. Rust is an open project; the transfer is an analogy.

**Confidence.** "Judges are not independent voices" is confirmed by two works. Rust: one primary source. The condition for the "why" is my proposal.

## 4. Candidate rules

| Mechanism | Rule | Source | Confidence | What would refute it |
|--|--|--|--|--|
| Owner of the mechanism | A resolution names the owner of the domain or of the rule who answers for the mechanism. | Santoni de Sio & Mecacci 2021; Green 2022; AI Act Art. 26(2) | medium | With an owner, errors are not corrected faster |
| Passing by capacity | The agent passes to the person no more questions than the person can review with checking (the threshold is my proposal). | Green 2022; Elish 2019 | medium | As the queue grows, the share of errors the operator finds does not fall |
| Way to revoke | The owner revokes a resolution in one action; the trace says how. | Dietvorst et al. 2018; GDPR Art. 22(3); AI Act Art. 14(4)(d) | high | Teams with revocation accept resolutions no more often than others |
| Voice after the decision | An objection to an accepted resolution goes into the next review. | Lind et al. 1990; OECD 2016 | medium | The fairness rating in a survey does not change |
| Three grounds in the trace | The trace shows the agent's accuracy in the domain, the rule and the criterion. | Lee & See 2004 | medium | Calibration is no better than without the error rate in the trace |
| Anchor instead of a story | The trace gives an anchor by which checking is faster than agreeing. | Vasconcelos et al. 2023; Bansal et al. 2021 | medium | The share of accepted erroneous resolutions does not fall |
| Forcing step | On a high-stakes question to the person, the person gives a verdict before seeing the agent's verdict. | Buçinca et al. 2021 | medium | The analog of RSR does not rise |
| Calibration measure | For each pair "domain × kind of remedy", the audit yields the error rate and the analogs of RSR and RAIR. | Lee & See 2004; Schemmer et al. 2023 | medium | Acceptance does not depend on the error rate, and there are no failures |
| Signals of lost trust | Manual edits that bypass the agent and ignored questions to the person move the domain to "the agent recommends" (my proposal). | Parasuraman & Riley 1997; Dietvorst et al. 2015 | low | The signals grow without a fall in accuracy and without complaints |
| Judges are not independent | Judges from one vendor count as one voice; disagreement leads to a script or to the person. | Kim et al. 2025; Panickssery et al. 2024 | medium | Agreement of homogeneous judges on the audit is no worse than that of heterogeneous ones |
| "Champion" position | A resolution is marked as the agent's position, and the owner decides what is irreversible. | Rust lang team; RFC 3764 | low | The mark does not change the number of contests |
| "Why" on anchors | A justification in the record of decisions points to code, a record or a quotation, not to the model's reasoning. | Turpin et al. 2023; Jansen & Bosch 2005 | medium | Newcomers understand decisions from the model's retellings no worse |
| Chats without names | A chat message goes into the record of decisions without its author, and the reading is announced. | EDPB 05/2020; Penney 2016; Siegel et al. 2022 | medium | The volume and the share of dissenting messages do not change |
| Regulatory switch | A conclusion about people moves the domain to "the owner decides"; logs are kept for at least six months. | AI Act Annex III item 4(b), Art. 26; GDPR Art. 22 | high for the norms | A lawyer of the team's jurisdiction classes such conclusions as low risk |
| Cost of control | A control step that catches nothing on the audit is removed. | DORA 2019 | low | Removing the step raises the error rate |

## 5. Risks for an agent that decides on its own

- **"Pass it to a person" as a safe measure.** A person without capacity is a crumple zone, and the person's signature legitimizes errors ([Green 2022](https://arxiv.org/pdf/2109.05067), [Elish 2019](https://estsjournal.org/index.php/ests/article/download/260/177/)).
- **A panel of "independent" judges.** Correlated errors and the preference for one's own texts devalue the agreement of judges ([Kim et al. 2025](https://arxiv.org/abs/2506.07962), [Panickssery et al. 2024](https://arxiv.org/abs/2404.13076)).
- **The trace as a source of trust.** An explanation raises agreement with a wrong conclusion too ([Bansal et al. 2021](https://arxiv.org/pdf/2006.14779)).
- **Models write and read the justifications.** The justifications can be wrong ([Turpin et al. 2023](https://arxiv.org/abs/2305.04388)), and the "why" evaporates ([Jansen & Bosch 2005](https://research.rug.nl/en/publications/software-architecture-as-a-set-of-architectural-design-decisions/)).
- **An unattended change to a decision the team discussed.** One visible error of the agent hits trust harder than the same error of a human ([Dietvorst et al. 2015](https://psycnet.apa.org/doiLanding?doi=10.1037%2Fxge0000033), [Lee 2018](https://philpapers.org/rec/LEEUPO)).
- **A bias toward "keep".** Under diffuse responsibility, people are reluctant to admit an earlier error ([Ala & Cordeiro](https://go.gale.com/ps/i.do?asid=dd34ae02&id=GALE%7CA70659001&it=r&p=AONE&sid=AONE&u=googlescholar&v=2.1)). The audit should be weighted toward "keep" resolutions (my proposal).
- **Reading chats.** Consent is weak ([EDPB 05/2020](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_202005_consent_en.pdf)). Names in the record of decisions lead to a chilling effect ([Penney 2016](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2769645)) and to high risk ([Annex III](https://artificialintelligenceact.eu/annex/3/)).
- **A goal without a measured error rate.** Without an audit, calibration cannot be checked ([Lee & See 2004](https://scispace.com/pdf/trust-in-automation-designing-for-appropriate-reliance-2uiy4o89ga.pdf)). Control without a measurement of its benefit repeats the harm of external approval ([DORA 2019](https://dora.dev/research/2019/dora-report/2019-dora-accelerate-state-of-devops-report.pdf)).

## 6. Open questions

1. **How far the on-call engineer, the newcomer and the customer drop out of the record of decisions.** I looked for empirical work on ADRs; Ahmeti 2024 and Buchgeher 2023 do not measure this.
2. **Whether anyone has compared the cost of an apparatus for managing decisions with the cost of the errors it prevents.** I found only DORA on change approval.
3. **Whether an agent reading a work chat inhibits candor.** There is no direct study; the adjacent ones are Penney and Siegel.
4. **Which functions of a manager (priorities, context) are lost when a stated order of criteria and a panel of judges replace the manager.** There is no empirical work; there is theory (Santoni de Sio & Mecacci) and Lee 2018.
5. **The first reaction of engineers specifically to an unattended change by the agent.** There is only the general sample of Lee 2018.
6. **The court of biys and ringi.** I did not search for the court of biys; on ringi there is one article whose year is not verified.
7. **The team's jurisdiction.** The study does not name it; what in section 3.5 is mandatory depends on it.
8. **The operator's capacity** for the threshold of passing questions to the person: there is no number; it has to be measured.

## 7. Sources

1. Elish, M. C. Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction. 2019. https://estsjournal.org/index.php/ests/article/download/260/177/
2. Green, B. The flaws of policies requiring human oversight of government algorithms. 2022. https://arxiv.org/pdf/2109.05067
3. Matthias, A. The responsibility gap. 2004. https://philpapers.org/rec/MATTRG
4. Santoni de Sio, F.; Mecacci, G. Four Responsibility Gaps with Artificial Intelligence. 2021. https://link.springer.com/content/pdf/10.1007/s13347-021-00450-x.pdf
5. Ala, M.; Cordeiro, W. Can We Learn Management Techniques From the Japanese Ringi Process? Year not verified. https://go.gale.com/ps/i.do?asid=dd34ae02&id=GALE%7CA70659001&it=r&p=AONE&sid=AONE&u=googlescholar&v=2.1
6. Machizawa, S. Ringi. Encyclopedia of Cross-Cultural Psychology, Wiley. Year not verified. https://onlinelibrary.wiley.com/doi/abs/10.1002/9781118339893.wbeccp459
7. Tyler, T. R. Psychological Perspectives on Legitimacy and Legitimation. 2006. https://www.annualreviews.org/doi/10.1146/annurev.psych.57.102904.190038
8. Lind, E. A.; Kanfer, R.; Earley, P. C. Voice, Control, and Procedural Justice. 1990. https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Justice/Lind_et_al_1990_Voice_control.pdf
9. OECD. Perceived Fairness and Regulatory Policy. 2016. https://www.oecd.org/content/dam/oecd/en/publications/reports/2016/12/perceived-fairness-and-regulatory-policy_054cc819/1629d397-en.pdf
10. Dietvorst, B. J.; Simmons, J. P.; Massey, C. Algorithm aversion. 2015. https://psycnet.apa.org/doiLanding?doi=10.1037%2Fxge0000033
11. Dietvorst, B. J.; Simmons, J. P.; Massey, C. Overcoming Algorithm Aversion. 2018. https://faculty.wharton.upenn.edu/wp-content/uploads/2016/08/Dietvorst-Simmons-Massey-2018.pdf
12. Logg, J. M.; Minson, J. A.; Moore, D. A. Algorithm appreciation. 2019. http://www.jennlogg.com/uploads/2/8/9/2/2892148/algorithm_appreciation__logg_minson_moore_2019_.pdf
13. Lee, M. K. Understanding perception of algorithmic decisions. 2018. https://philpapers.org/rec/LEEUPO
14. Starke, C. et al. Fairness perceptions of algorithmic decision-making: A systematic review. 2022. https://journals.sagepub.com/doi/pdf/10.1177/20539517221115189
15. Alfrink, K. et al. Contestable AI by Design: Towards a Framework. 2022. https://research.tudelft.nl/en/publications/contestable-ai-by-design-towards-a-framework/
16. Lyons, H.; Velloso, E.; Miller, T. "Conceptualising Contestability". 2021. https://dl.acm.org/doi/abs/10.1145/3449180
17. Lee, J. D.; See, K. A. Trust in Automation: Designing for Appropriate Reliance. 2004. https://scispace.com/pdf/trust-in-automation-designing-for-appropriate-reliance-2uiy4o89ga.pdf
18. NASA. Designing and Training for Appropriate Trust. 2020. https://ntrs.nasa.gov/api/citations/20205003378/downloads/NASA-TM-20205003378.pdf
19. Parasuraman, R.; Riley, V. Humans and Automation: Use, Misuse, Disuse, Abuse. 1997. https://scispace.com/papers/humans-and-automation-use-misuse-disuse-abuse-4z7c2r6dfn
20. Schemmer, M. et al. Appropriate Reliance on AI Advice. 2023. https://arxiv.org/pdf/2302.02187
21. Bansal, G. et al. Does the Whole Exceed its Parts? 2021. https://arxiv.org/pdf/2006.14779
22. Buçinca, Z.; Malaya, M. B.; Gajos, K. Z. To Trust or to Think. 2021. https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca21trust.pdf
23. Vasconcelos, H. et al. Explanations Can Reduce Overreliance on AI Systems During Decision-Making. 2023. https://cicl.stanford.edu/papers/vasconcelos2023explanations.pdf
24. DORA / Google Cloud. 2019 Accelerate State of DevOps Report. 2019. https://dora.dev/research/2019/dora-report/2019-dora-accelerate-state-of-devops-report.pdf
25. DORA. Streamlining change approval. No date. https://dora.dev/capabilities/streamlining-change-approval/
26. Ahmeti, B. et al. Architecture Decision Records in Practice: An Action Research Study. 2024. https://rebekkaa.github.io/files/2024_ECSA.pdf
27. Buchgeher, G. et al. Using Architecture Decision Records in Open Source Projects. 2023. https://www.researchgate.net/publication/371709784_Using_Architecture_Decision_Records_in_Open_Source_Projects-An_MSR_Study_on_GitHub
28. EDPB. Guidelines 05/2020 on consent. 2020. https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_202005_consent_en.pdf
29. Siegel, R.; König, C. J.; Lazar, V. The impact of electronic monitoring on employees: A meta-analysis. 2022. https://www.sciencedirect.com/science/article/pii/S2451958822000616
30. Penney, J. W. Chilling Effects: Online Surveillance and Wikipedia Use. 2016. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2769645
31. Citizen Lab. Jon Penney publishes paper on chilling effects. 2016. https://citizenlab.ca/2016/04/jon-penney-publishes-paper-chilling-effects-online-surveillance/
32. EU. GDPR, Article 22. 2016. https://gdpr-info.eu/art-22-gdpr/
33. EU. AI Act, Article 14. 2024. https://artificialintelligenceact.eu/article/14/
34. EU. AI Act, Article 26. 2024. https://artificialintelligenceact.eu/article/26/
35. EU. AI Act, Annex III. 2024. https://artificialintelligenceact.eu/annex/3/
36. sota.io. EU AI Act Digital Omnibus Final Adoption. 2026. https://sota.io/blog/eu-ai-act-digital-omnibus-final-adoption-december-2027-delay-explained-2026
37. Rust lang team. Experiments. No date. https://lang-team.rust-lang.org/how_to/experiment.html
38. Rust project. RFC 3764: Project Goals 2025h1. 2025. https://rust-lang.github.io/rfcs//3764-Project-Goals-2025h1.html
39. Kim, E. M. et al. Correlated Errors in Large Language Models. 2025. https://arxiv.org/abs/2506.07962
40. Panickssery, A.; Bowman, S. R.; Feng, S. LLM Evaluators Recognize and Favor Their Own Generations. 2024. https://arxiv.org/abs/2404.13076
41. Turpin, M. et al. Language Models Don't Always Say What They Think. 2023. https://arxiv.org/abs/2305.04388
42. Chain-of-Thought Can Be Faithful without Hint Verbalization. Authors not verified. 2025. https://arxiv.org/pdf/2512.23032
43. Jansen, A.; Bosch, J. Software Architecture as a Set of Architectural Design Decisions. 2005. https://research.rug.nl/en/publications/software-architecture-as-a-set-of-architectural-design-decisions/

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
