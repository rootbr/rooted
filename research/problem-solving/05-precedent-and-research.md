# Precedent, external research and the value of information

This unit studies when an agent may decide by its records and by precedent, when external research is worth running and how deep it should go, and what happens when a base of precedents feeds on its own outputs. Research date: December 2026. The numbers in brackets point to the entries of section 7.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

The agent's right to decide by its records and by precedent is not set by a match of module and wording. It is set by three conditions that can be checked. First: do the facts that the precedent held material match (reversibility, cost of error, scope)? Second: was the outcome of the precedent observed? Third: do its grounds still hold? External research is justified only when at least one of its outcomes changes the choice of a remedy from the closed list. An abbreviated search changes the conclusion in 8–27 % of cases and reverses it in 2–5 %, so it fits only reversible decisions. An external conclusion transfers to the team only with an argument that the team has the conditions under which the conclusion worked. Without such an argument it leads to further work or to the person. The main risk to the goal is a closed loop: agents repeat retrieved experience together with its errors, and LLM judges prefer their own conclusions and similar ones.

## 2. How the evidence is labeled

- **confirmed**: two or more independent sources or traditions agree on the finding.
- **one source**: the finding rests on a single study or author.
- **one source with independent follow-up** / **one source with an independent evaluation**: a single source whose result a later, independent work extended or assessed.
- **not found**: I searched for evidence and found none.
- **opinion**: a position that no study tests.
- **analogy**: the evidence comes from another field and bears on the agent only by likeness.
- **transfer from another field**: applying a finding from another field to the agent.
- **my conclusion**: the analyst's own inference from the cited sources.
- **my assumption**: the analyst's own hypothesis built on the cited sources.
- **my proposal**: a rule the analyst proposes; no source states it.
- **low / medium / high**: the confidence in a finding or a rule.

A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### 3.1. When a precedent binds and when an own analysis is needed

**Finding.** In law a precedent binds by default, and a court may depart from it only on a ground from a short list. The right to one's own judgment is graded by the scope of the question. An external conclusion says what worked "there"; transferring it "here" requires a separate argument.

**Evidence.**
- The US Supreme Court departs from a precedent only on a "special justification". The factors are the quality of the reasoning, workability, consistency with later decisions, changed facts and the reliance of others on the precedent ([20](https://www.congress.gov/crs_external_products/R/PDF/R45319/R45319.4.pdf)). Reliance is an argument against overruling ([21](https://constitution.congress.gov/browse/essay/artIII-S1-7-2-3/ALDE_00013238/)). Over 1851–2018 the Court overruled its own decisions 141 times ([20](https://www.congress.gov/crs_external_products/R/PDF/R45319/R45319.4.pdf)).
- According to Hallaq, the "gate of ijtihad" was never closed. Al-Ghazali described a sliding scale of the requirements on a mujtahid by the breadth of the question. By the middle of the 13th century the majority accepted a mufti who was a muqallid ([24](https://www.academia.edu/12249992/Was_the_Gate_of_Ijtihad_Closed)).
- "It worked there" does not imply "it will work here". The same causal role is needed, and so are the "support factors" here. Class-size reduction had an effect in Tennessee, but in California there were not enough rooms and teachers ([19](https://blogs.worldbank.org/impactevaluations/why-similarity-wrong-concept-external-validity)).
- Kitchenham admits that software engineering has little empirical evidence and must rely on expert opinion more than medicine does ([16](https://www.researchgate.net/publication/4083466_Evidence-based_software_engineering), [17](https://www.inf.ufsc.br/~aldo.vw/kitchenham.pdf)). The beliefs of 564 Microsoft programmers came from personal experience and do not match the data of their own project ([18](https://www.microsoft.com/en-us/research/publication/belief-evidence-in-empirical-software-engineering/)).

**Against.** Changing a decision breaks what was built on it ([21](https://constitution.congress.gov/browse/essay/artIII-S1-7-2-3/ALDE_00013238/)), so a correct external conclusion does not always win. The Devanbu data confirm the agent's premise that a team's rule may be wrong ([18](https://www.microsoft.com/en-us/research/publication/belief-evidence-in-empirical-software-engineering/)). The sources do not explain why an agent researches a question that a precedent has already answered.

**Confidence.** The procedure of overruling: confirmed (CRS, Constitution Annotated). Support factors: one author in two texts ([19](https://durham-repository.worktribe.com/OutputFile/1123897)). The scale of ijtihad: one source; its transfer to the agent: low confidence.

### 3.2. Similarity in substance, not on the surface

**Finding.** A precedent is found by surface similarity, but whether its conclusion holds depends on structural similarity. Retrieval and the check of similarity must be separated, and the material facts of a precedent must be recorded explicitly.

**Evidence.**
- People recall stories that are similar only on the surface 2–5 times more often than stories that are similar only in structure (about 60 % against 10 %), but they judge whether an inference holds by structure ([25](https://www.sciencedirect.com/science/article/abs/pii/S0010028583710133)).
- According to Goodhart, the rule of a precedent is set by the facts that the judge held material: "It is by his choice of the material facts that the judge creates law". If the material facts are not singled out, all facts count as material, and the precedent narrows ([22](http://www.horty.umiacs.io/courses/readings/goodhart-1930-ratio.pdf)). The reverse side: judges find it easier to claim that the facts differ than to challenge the logic of a precedent ([23](https://arxiv.org/pdf/2104.12133)).
- Neustadt and May sort information into "known / unclear / presumed", write out the likenesses and differences, and ask which new facts would make them change their mind ([26](https://press.armywarcollege.edu/cgi/viewcontent.cgi?article=2863&context=parameters)).
- The Einstellung effect: a familiar solution lowers chess masters to the level of players about three standard deviations weaker; their gaze stays on the features of the familiar solution ([27](https://bura.brunel.ac.uk/bitstream/2438/2276/1/Einstellung-Cognition.pdf)). A replication on 34 players confirmed the mechanism, but the experts rejected a familiar move that turned out to be a blunder ([28](https://pmc.ncbi.nlm.nih.gov/articles/PMC3790829/)). This is the closest analog of "original antigenic sin" that I checked.
- The CBR cycle: retrieve, reuse, revise, retain ([1](https://folk.idi.ntnu.no/agnar/publications/aicom-94.pdf)). Most systems store the problem and the solution "with the implicit assumption that the outcome was successful"; when outcomes are unreliable, a case must store its outcome. Beyond a critical size of the base, a new case costs more than it saves. Deleting harmful cases can lower competence for good, so Smyth and Keane protect the "pivotal" cases. The policies of Wilson and Leake count how many times a case was applied and failed, and they run a cleanup on a schedule, on a condition or by hand ([2](https://www.iiia.csic.es/~mantaras/RRRR.pdf)).
- I did not find a CBR cycle run on a register of engineering decisions. There is CBR for the reuse of architectural decisions, tested on four cases ([29](https://www.sciencedirect.com/science/article/abs/pii/S0306437915300181)), and a conclusion that empirical studies of such reuse are very few ([30](https://utheses.univie.ac.at/detail/33919)).

**Against.** The explanation "here is the closest precedent" convinces people, but McSherry considers it less informative than it seems ([2](https://www.iiia.csic.es/~mantaras/RRRR.pdf)).

**Confidence.** The gap between retrieval and judgment: confirmed (Gentner; Bilalić with an independent replication). Empirical evidence for CBR on registers: not found.

### 3.3. Is the environment of the precedent stable

**Finding.** Experience is reliable only in an environment of high validity and with an opportunity to learn: long practice and fast, unambiguous feedback ([3](https://gwern.net/doc/psychology/cognitive-bias/illusion-of-depth/2009-kahneman.pdf)). A record of decisions without an observed outcome does not give the second condition.

**Evidence.** According to Kahneman and Klein, both conditions are necessary, and a judgment can be trusted only after one studies the environment and whether the judge could learn its regularities ([3](https://gwern.net/doc/psychology/cognitive-bias/illusion-of-depth/2009-kahneman.pdf)). In law, changed facts are a ground for overruling on their own ([20](https://www.congress.gov/crs_external_products/R/PDF/R45319/R45319.4.pdf)). CBR requires storing the outcome where success is not guaranteed ([2](https://www.iiia.csic.es/~mantaras/RRRR.pdf)).

**Against.** I did not find a comparison of the lifetime of decisions with the rate of change of the stack, the people and the customer. The thesis "records are never enough" is not confirmed. Only this is confirmed: a record without an outcome and without a check of its grounds gives no right to decide without the person.

**Confidence.** The conditions of expertise: confirmed (two independent traditions). Transfer to the record of decisions: my conclusion.

### 3.4. The value of information and the moment to stop

**Finding.** Research is worth running if its expected value exceeds the cost of the research and of the delay. Its value is bounded above by the value of perfect information, and research none of whose outcomes changes the action is worth zero. The stake sets the depth of the search, not one procedure for all.

**Evidence.**
- Howard (1966): the value of information is what the decision maker would pay a "clairvoyant" to remove the uncertainty. No gathering of information is worth more, and for an optimal decision maker information is never negative ([6](https://doi.org/10.1109/TSSC.1966.300074), [7](https://en.wikipedia.org/wiki/Value_of_information)).
- Pauker and Kassirer (1980): below the "testing threshold" one does not treat, above the "test-treatment threshold" one treats without a test, and one tests only between the two. The thresholds are computed from the reliability and risk of the test and from the benefit and risk of the treatment ([4](https://doi.org/10.1056/NEJM198005153022003)). An objection: a fixed sensitivity–specificity pair narrows the testing window ([5](https://doi.org/10.1177/0272989X261471178)).
- Claxton: choose by expected net benefit, and direct uncertainty to the decision about future research ([8](https://pure.york.ac.uk/portal/en/publications/the-irrelevance-of-inference-a-decision-making-approach-to-the-st-2/)). EVPI above the cost of research is a necessary condition, not a sufficient one ([9](https://www.semanticscholar.org/paper/Interpretation-of-the-Expected-Value-of-Perfect-and-Thorn-Coast/e71d7d1f726172718465b65b17c60e8c86c48199)).
- On 60 Cochrane reviews (840 searches, 14 schemes), abbreviated searches were not inferior to full ones at a margin of 10 % changed conclusions, but all of them were inferior once the loss of certainty was counted. Decisions that require high certainty require a full search ([13](https://pubmed.ncbi.nlm.nih.gov/29864540)). From a secondary account in a later review, the conclusion changed in 8–27 % of reviews and became the opposite in 2–5 % ([13](https://pubmed.ncbi.nlm.nih.gov/29864540)). The effect estimates were identical or close in 47 reviews out of 60 ([14](https://www.sciencedirect.com/science/article/pii/S0895435620305230)). Rapid reviews in software engineering are tied to a practical problem and its context ([15](https://arxiv.org/pdf/2003.10006)).
- Bezos (letter for 2016): "never use a one-size-fits-all decision-making process"; reversible decisions get a light process. Most decisions are made with "around 70% of the information you wish you had", and waiting for 90 % is slow; it matters more to correct bad decisions quickly ([10](https://bpb-us-e1.wpmucdn.com/sites.uw.edu/dist/e/1511/files/2024/08/Bezos-2016-Letter-to-Amazon-Shareholders.pdf)). The letter does not say how to measure the 70 %.
- Reinertsen: "If you only quantify one thing, quantify the cost of delay" ([11](http://lpd2.com/sample-page/the-principles-of-flow/)). Simon: search ends at the first option that reaches the aspiration level; the level rises when options are easy to find and falls when they are hard to find ([12](https://plato.stanford.edu/entries/bounded-rationality/)).
- A sign of saturation from the log is the "knee method": stop when the slope of the gain curve after the bend is less than 1/6 of the slope before it. On TREC 2016 the recall was 0.950 at 3,019 documents, but in one topic the method missed a whole campaign of emails ([32](https://trec.nist.gov/pubs/trec25/papers/WaterlooCormack-TR.pdf), [33](https://arxiv.org/pdf/2106.09871)).
- Search as a way to put off a choice: people wait for information that would not change their choice, and once they get it, they use it and choose differently ([31](https://pubmed.ncbi.nlm.nih.gov/9686449)).
- Agents call tools where their own knowledge is enough; SMART cuts the calls by 24 % ([34](https://arxiv.org/pdf/2502.11435)). On the search for hard-to-find facts, accuracy grows with the amount browsed, but calibration gets worse: the calibration error of GPT-4o is 69 % without a browser and 82 % with one, and that of Deep Research is 91 % ([35](https://cdn.openai.com/pdf/5e10f4ab-d6f7-442e-9508-59515c65e35d/browsecomp.pdf)). People recheck AI when the check is cheaper than trust; explanations reduce overreliance if they reduce the effort of the check (N=340 and N=286) ([36](https://arxiv.org/pdf/2212.06823)). I did not find the position "the main cost of information is the person's time" as an accepted one.

**Confidence.** The theory of the value of information and the thresholds: confirmed (Howard, Pauker–Kassirer, Claxton). The figures for abbreviated searches: one source. The knee method: one source with an independent evaluation ([33](https://arxiv.org/pdf/2106.09871)). The shift of the cost onto the person: opinion.

### 3.5. Act now or wait; deadlines and defaults

**Finding.** A reversible temporary measure resolves the conflict between speed and soundness only if the review is mandatory and requires an explicit decision. In practice temporary measures live longer than intended.

**Evidence.**
- Poppendieck: make irreversible decisions at the "last responsible moment", but first make most decisions reversible ([37](https://ptgmedia.pearsoncmg.com/images/9780321437389/samplepages/0321437381.pdf)); putting a decision off is not the same thing ([38](http://skaug.com/notes/2016/poppendieck-lean-software-development-an-agile-toolkit/)).
- Empirical antibiotic therapy is reviewed after 48–72 hours by the cultures ([39](https://www.ncas-australia.org/point-of-care-interventions)). But of 124,577 patients with suspected sepsis, the therapy was narrowed or stopped in 29.5 % ([40](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11776815/)), and an electronic reminder at the 72nd hour did not change the share of reviews: 54.5 % against 57.5 %, p=0.433 ([41](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10678550/)).
- EU Directive 2006/123, Art. 13(4): if there is no answer within the deadline, the authorization is deemed granted; the deadline is set by the time the examination needs ([42](https://fve.org/cms/wp-content/uploads/handbook-on-the-impl-of-the-Services-Directive_en.pdf)); in EU countries it runs from one to four months ([43](https://www.europarl.europa.eu/document/activities/cont/201009/20100930ATT84040/20100930ATT84040EN.pdf)). Bezos: without escalation a dispute is settled by "exhaustion", and the one with the most stamina wins ([10](https://bpb-us-e1.wpmucdn.com/sites.uw.edu/dist/e/1511/files/2024/08/Bezos-2016-Letter-to-Amazon-Shareholders.pdf)).
- Whoever pays influences the rate of handoffs: under capitation, referrals to specialists rose by up to 20 %, in Norway by 42 % ([44](https://www.jpmsonline.com/article/jpms-volume-3-issue-1-pages54-60-ra/)); fundholding reduced referrals for elective surgery ([45](https://pmc.ncbi.nlm.nih.gov/articles/PMC7519000/)); the number of referrals says nothing about whether they were appropriate ([46](https://www.researchgate.net/publication/10833353_Primary_care_gatekeeping_and_referrals_effective_filter_or_failed_experiment)).

**Against.** De-escalation is associated with better outcomes ([40](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11776815/)): a measure with a review works when the review is done. The data on incentives are contradictory, and they bear on a budget for models only by analogy.

**Confidence.** Temporary measures live longer than intended: confirmed by two studies. A default on a deadline: a norm of EU law; its transfer: my conclusion. The influence of the budget: analogy, low.

### 3.6. The closing of the precedent base on itself

**Finding.** When models write, check and retrieve precedents, errors spread and become fixed. What helps is strict selection on entry, deletion by a history of failure, an independent checker, and accumulating the decisions of people instead of replacing them. There is no numeric threshold for the share of external evidence.

**Evidence.**
- In agents with episodic memory, the output repeats the output of a close retrieved record ("experience-following"), and errors spread. Strict selection narrows the gap to an error-free base. Deletion by history on AgentDriver beat even a base with reference outputs, and on EHRAgent it lost to the combined approach ([47](https://arxiv.org/pdf/2505.16067)). Deleting the original record does not remove an error already copied into new ones ([48](https://arxiv.org/pdf/2610.27406)).
- LLM judges prefer their own texts, and the strength of the preference is linearly related to their ability to recognize them ([49](https://arxiv.org/pdf/2404.13076)). Over 130+ models, capability correlates with the similarity of errors, and judges inflate the scores of similar models ([50](https://arxiv.org/pdf/2502.04313)). Of nine judges, about 2.0–2.4 are effectively independent ([51](https://arxiv.org/pdf/2605.29800)).
- A cascade starts from little information and is fragile before new public information ([52](https://snap.stanford.edu/class/cs224w-readings/bikhchandani92fads.pdf)), but wrong judicial cascades are stable, because the shocks that would break them are rare (Daughety and Reinganum, in the review [53](https://www.nber.org/system/files/working_papers/w28887/w28887.pdf)).
- Training on model outputs irreversibly erases the "tails" of the distribution, and data about real people become more valuable ([54](https://arxiv.org/abs/2305.17493)); replacing real data with synthetic data leads to collapse, while accumulating synthetic data next to real data does not ([55](https://arxiv.org/html/2410.12954v2)).

**Against.** Collapse is described for training, not for the retrieval of precedents; this is an analogy. The sign "length of the chain of precedents" does not appear in the sources.

**Confidence.** The spread of errors in agent memory: one source with independent follow-up ([47](https://arxiv.org/pdf/2505.16067), [48](https://arxiv.org/pdf/2610.27406)). The bias of judges: confirmed ([49](https://arxiv.org/pdf/2404.13076), [50](https://arxiv.org/pdf/2502.04313)). A threshold for the share: not found.

## 4. Candidate rules

| Mechanism | Rule | Source | Confidence | What would refute it |
|---|---|---|---|---|
| Material facts | A record lists its material facts (reversibility, cost of error, scope, constraint); a precedent applies only if all of them match. | [22], [25] | medium | The person reverses decisions equally often at a full and at a partial match of facts. |
| Retrieval apart from the check | A candidate is found by its text and applied after a check of the same causal role and conditions. | [25], [27], [28] | high | The check of structure does not lower the share of reversed applications. |
| Weight by outcome | A precedent without an observed outcome gives no right to decide without the person. | [3], [2] | medium | Decisions by precedents without an outcome are reversed no more often than those with an outcome. |
| A list of grounds for departure | A departure is allowed only on a named ground: unworkability, changed facts, displacement by a later decision, weak reasoning; the reliance of others on the record is an argument against. | [20], [21] | medium | Departures on the list are reversed as often as departures without it. |
| The outcome does not change the choice | Before research the agent writes the possible outcomes and the remedy for each; if one remedy fits all of them, the research is not run. | [6], [8], [31] | high | A sample run of such research changes the choice noticeably often. |
| Two thresholds | Below the lower threshold of the probability "the ground has shifted", keep the decision with a reason; above the upper one, apply a remedy without research; between them, research. | [4], [5] | medium | The thresholds give more reversals than a decision without them. |
| Depth by stake | A reversible decision gets an abbreviated search; an irreversible one or one with a costly error gets a full search or goes to the person. | [13], [14], [10] | high | On irreversible decisions an abbreviated search is reversed no more often than a full one. |
| Stop at the knee (my proposal) | The log counts new independent arguments per query; stop when the slope after the bend is less than 1/6 of the earlier one. | [32], [33] | low | Search after the knee changes the choice of a remedy noticeably often. |
| Transfer of an external conclusion | An external conclusion corrects the record on its own only when it refutes the record's factual premise; otherwise an argument about support factors is needed, and without it the case goes to further work or to the person. | [19], [18] | medium | Corrections without an argument for transfer are reversed no more often than the others. |
| A temporary measure with a review | A temporary remedy carries a review date with an explicit decision; an extension by default is a violation. | [39], [40], [41], [37] | medium | Measures without a hard review are closed on time no less often. |
| Deadline and default (my proposal) | Research gets a deadline set by the time it needs; when the deadline passes, a default announced in advance applies, together with escalation, not "in progress". | [42], [43], [10] | low | Defaults on a deadline are reversed more often than decisions that waited for the research. |
| Strict entry, deletion by history | Only what passed a strict check enters the base; a record with reversed applications is deleted together with its copies. | [47], [48], [2] | medium | A base without deletion accumulates errors no faster. |
| Independent checker | A decision of the agent is checked by a model of another family or by the person; the similarity of errors is measured. | [49], [50], [51] | medium | A judge of the same family reverses no less often than a judge of another. |
| Accumulation instead of replacement | The decisions of people are not displaced by the decisions of the agent; the share of precedents with no person in their chain is tracked. | [54], [55], [52], [53] | low | Growth in the share of the agent's decisions is not linked to growth in reversals. |
| Budget apart from the threshold | The rate of research and of handoffs to the person is checked against the budget; whoever pays for the model does not set the handoff threshold. | [44], [45], [46] | low | The rate of handoffs does not change when the budget changes. |

## 5. Risks for an agent that decides on its own

1. **A precedent without an outcome.** A resolution of the agent becomes a precedent at once, although its outcome was not observed. CBR stores cases "with the implicit assumption of success" ([2](https://www.iiia.csic.es/~mantaras/RRRR.pdf)), and without feedback there is no skill ([3](https://gwern.net/doc/psychology/cognitive-bias/illusion-of-depth/2009-kahneman.pdf)).
2. **Retrieval by the surface.** A search for a rule by module and wording brings precedents that are similar on the surface ([25](https://www.sciencedirect.com/science/article/abs/pii/S0010028583710133)), and the first solution found draws attention away from contradicting features ([27](https://bura.brunel.ac.uk/bitstream/2438/2276/1/Einstellung-Cognition.pdf)).
3. **An LLM checks an LLM.** When scripts check the form and LLM judges check the substance, the judges prefer their own conclusions and similar ones ([49](https://arxiv.org/pdf/2404.13076), [50](https://arxiv.org/pdf/2502.04313)); of nine votes about two are independent ([51](https://arxiv.org/pdf/2605.29800)).
4. **The trace of a reversal does not see copies.** Deleting the original record does not remove an error copied into later decisions ([48](https://arxiv.org/pdf/2610.27406)); the trace must also lead to the decisions that relied on what was reversed.
5. **One research procedure for all.** Agents tend to search too much ([34](https://arxiv.org/pdf/2502.11435)), an abbreviated search still changes the conclusion ([13](https://pubmed.ncbi.nlm.nih.gov/29864540)), and with search, confidence is calibrated worse ([35](https://cdn.openai.com/pdf/5e10f4ab-d6f7-442e-9508-59515c65e35d/browsecomp.pdf)). So the stated confidence cannot be put straight into the thresholds.
6. **A handoff to the person is not a check.** The person rechecks only when it is cheap ([36](https://arxiv.org/pdf/2212.06823)); a question to the person that is costly to check turns "the disputed case goes to the person" into approval. Keeping a decision by inertia becomes the default, like prescriptions that are not reviewed ([40](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11776815/)).
7. **The stated order of criteria learns from itself** (my assumption, from [47](https://arxiv.org/pdf/2505.16067), [52](https://snap.stanford.edu/class/cs224w-readings/bikhchandani92fads.pdf)). If the agent resolves conflicts between criteria and the order is derived from these resolutions, the model of decisions learns from its own outputs; conflicts resolved by people must be counted separately.
8. **Budget.** By analogy with physician payment ([44](https://www.jpmsonline.com/article/jpms-volume-3-issue-1-pages54-60-ra/), [45](https://pmc.ncbi.nlm.nih.gov/articles/PMC7519000/)), a handoff threshold set by the owner of the budget will shift the rate of handoffs without anyone noticing.

## 6. Open questions

1. The share of precedents without a person, or the length of a chain, at which the base closes on itself. I searched the works on model collapse, cascades and agent memory; there is no number that transfers.
2. Empirical evidence for the CBR cycle on registers of engineering decisions (ADR). I searched for CBR together with architectural decisions and found only reuse tools ([29](https://www.sciencedirect.com/science/article/abs/pii/S0306437915300181), [30](https://utheses.univie.ac.at/detail/33919)).
3. How a machine can measure "70 % of the information". There is no operational definition; the Pauker–Kassirer thresholds require a calibrated probability, and the calibration of agents with search is poor ([35](https://cdn.openai.com/pdf/5e10f4ab-d6f7-442e-9508-59515c65e35d/browsecomp.pdf)).
4. The error of the choice "research or decide" itself. The value of information is an expectation before the research ([6](https://doi.org/10.1109/TSSC.1966.300074)); I did not find a practical estimate of this error for agents.
5. The lifetime of decisions against the rate of change of the stack, the people and the customer: not found.
6. "Original antigenic sin" as a mechanism: I did not study it and used the Einstellung effect instead.
7. The influence of a budget for models on the rate of handoffs to the person: there are no direct data.
8. Whether the position "the main cost of information is the time the person spends on the check" is accepted: not found; there are only parts of it ([34](https://arxiv.org/pdf/2502.11435), [36](https://arxiv.org/pdf/2212.06823)).

## 7. Sources

1. Aamodt A., Plaza E. Case-Based Reasoning: Foundational Issues. 1994. https://folk.idi.ntnu.no/agnar/publications/aicom-94.pdf
2. López de Mántaras R. et al. Retrieval, reuse, revision and retention in CBR. 2005. https://www.iiia.csic.es/~mantaras/RRRR.pdf
3. Kahneman D., Klein G. Conditions for Intuitive Expertise. 2009. https://gwern.net/doc/psychology/cognitive-bias/illusion-of-depth/2009-kahneman.pdf
4. Pauker S.G., Kassirer J.P. The Threshold Approach to Clinical Decision Making. 1980. https://doi.org/10.1056/NEJM198005153022003
5. Mungan M.C. The Undertesting Bias in Clinical Decision Making. 2026. https://doi.org/10.1177/0272989X261471178
6. Howard R.A. Information Value Theory. 1966. https://doi.org/10.1109/TSSC.1966.300074
7. Wikipedia. Value of information. Year not stated. https://en.wikipedia.org/wiki/Value_of_information
8. Claxton K. The irrelevance of inference. 1999. https://pure.york.ac.uk/portal/en/publications/the-irrelevance-of-inference-a-decision-making-approach-to-the-st-2/
9. Thorn J., Coast J. et al. Interpretation of the EVPI and Research Recommendations. Year not verified. https://www.semanticscholar.org/paper/Interpretation-of-the-Expected-Value-of-Perfect-and-Thorn-Coast/e71d7d1f726172718465b65b17c60e8c86c48199
10. Bezos J. 2016 Letter to Amazon Shareholders. 2017. https://bpb-us-e1.wpmucdn.com/sites.uw.edu/dist/e/1511/files/2024/08/Bezos-2016-Letter-to-Amazon-Shareholders.pdf
11. Reinertsen D. The Principles of Product Development Flow. 2009. http://lpd2.com/sample-page/the-principles-of-flow/ (the page did not open; seen in search results)
12. Stanford Encyclopedia of Philosophy. Bounded Rationality (on Simon 1955). Year not stated. https://plato.stanford.edu/entries/bounded-rationality/
13. Nussbaumer-Streit B. et al. Abbreviated literature searches were viable alternatives. 2018. https://pubmed.ncbi.nlm.nih.gov/29864540
14. Nussbaumer-Streit B. et al. Abbreviated and comprehensive searches led to identical or very similar effect estimates. 2020. https://www.sciencedirect.com/science/article/pii/S0895435620305230
15. Cartaxo B., Pinto G., Soares S. Rapid Reviews in Software Engineering. 2020. https://arxiv.org/pdf/2003.10006
16. Kitchenham B., Dybå T., Jørgensen M. Evidence-based software engineering. 2004. https://www.researchgate.net/publication/4083466_Evidence-based_software_engineering
17. Kitchenham B. Procedures for Performing Systematic Reviews. 2004. https://www.inf.ufsc.br/~aldo.vw/kitchenham.pdf
18. Devanbu P., Zimmermann T., Bird C. Belief & Evidence in Empirical Software Engineering. 2016. https://www.microsoft.com/en-us/research/publication/belief-evidence-in-empirical-software-engineering/
19. Cartwright N., Hardie J. Evidence-Based Policy (McKenzie's review; Cartwright's article). 2012. https://blogs.worldbank.org/impactevaluations/why-similarity-wrong-concept-external-validity; https://durham-repository.worktribe.com/OutputFile/1123897
20. Congressional Research Service. The Supreme Court's Overruling of Constitutional Precedent. 2018. https://www.congress.gov/crs_external_products/R/PDF/R45319/R45319.4.pdf
21. Constitution Annotated. Stare Decisis Factors. Year not stated. https://constitution.congress.gov/browse/essay/artIII-S1-7-2-3/ALDE_00013238/
22. Goodhart A.L. Determining the Ratio Decidendi of a Case. 1930. http://www.horty.umiacs.io/courses/readings/goodhart-1930-ratio.pdf
23. What About the Precedent: An Information-Theoretic Analysis of Common Law. 2021. https://arxiv.org/pdf/2104.12133
24. Hallaq W.B. Was the Gate of Ijtihad Closed? 1984. https://www.academia.edu/12249992/Was_the_Gate_of_Ijtihad_Closed
25. Gentner D., Rattermann M.J., Forbus K.D. The Roles of Similarity in Transfer. 1993. https://www.sciencedirect.com/science/article/abs/pii/S0010028583710133
26. Neustadt R., May E. Thinking in Time (from an article in Parameters). 1986. https://press.armywarcollege.edu/cgi/viewcontent.cgi?article=2863&context=parameters
27. Bilalić M., McLeod P., Gobet F. Why good thoughts block better ones. 2008. https://bura.brunel.ac.uk/bitstream/2438/2276/1/Einstellung-Cognition.pdf
28. Sheridan H., Reingold E. Einstellung Effect in Chess: Evidence from Eye Movements. 2013. https://pmc.ncbi.nlm.nih.gov/articles/PMC3790829/
29. A CBR approach to reuse quality-driven designs in service-oriented architectures. About 2015. https://www.sciencedirect.com/science/article/abs/pii/S0306437915300181
30. Supporting reusable architectural design decisions (dissertation, University of Vienna). Year not verified. https://utheses.univie.ac.at/detail/33919
31. Bastardi A., Shafir E. On the pursuit and misuse of useless information. 1998. https://pubmed.ncbi.nlm.nih.gov/9686449
32. Cormack G., Grossman M. "When to Stop": TREC 2016 Total Recall. 2016. https://trec.nist.gov/pubs/trec25/papers/WaterlooCormack-TR.pdf
33. Yang E. et al. Heuristic Stopping Rules for Technology-Assisted Review. 2021. https://arxiv.org/pdf/2106.09871
34. Qian C. et al. SMART: Self-Aware Agent for Tool Overuse Mitigation. 2025. https://arxiv.org/pdf/2502.11435
35. Wei J. et al. (OpenAI). BrowseComp. 2025. https://cdn.openai.com/pdf/5e10f4ab-d6f7-442e-9508-59515c65e35d/browsecomp.pdf
36. Vasconcelos H. et al. Explanations Can Reduce Overreliance on AI Systems. 2023. https://arxiv.org/pdf/2212.06823
37. Poppendieck M., Poppendieck T. Implementing Lean Software Development. 2006. https://ptgmedia.pearsoncmg.com/images/9780321437389/samplepages/0321437381.pdf
38. Notes on the Poppendieck book "Lean Software Development" (2003). 2016. http://skaug.com/notes/2016/poppendieck-lean-software-development-an-agile-toolkit/
39. National Centre for Antimicrobial Stewardship. Point of care interventions. Year not stated. https://www.ncas-australia.org/point-of-care-interventions
40. Broad-Spectrum Antibiotic De-escalation in Suspected Sepsis in US Hospitals. 2025. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11776815/
41. Impact of an Electronic Antibiotic Time-out Best Practice Alert. 2023. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10678550/
42. European Commission. Handbook on the implementation of the Services Directive. Year not verified. https://fve.org/cms/wp-content/uploads/handbook-on-the-impl-of-the-Services-Directive_en.pdf
43. European Parliament. Implementation of the Services Directive. 2010. https://www.europarl.europa.eu/document/activities/cont/201009/20100930ATT84040/20100930ATT84040EN.pdf
44. Effect of Payment Mechanisms on Family Physicians Referral Rate (systematic review). Year not verified. https://www.jpmsonline.com/article/jpms-volume-3-issue-1-pages54-60-ra/
45. Effects of Monetary Incentives in Physician Groups: A Systematic Review of Reviews. 2020. https://pmc.ncbi.nlm.nih.gov/articles/PMC7519000/
46. Forrest C.B. Primary care gatekeeping and referrals. About 2003. https://www.researchgate.net/publication/10833353_Primary_care_gatekeeping_and_referrals_effective_filter_or_failed_experiment
47. Xiong Z. et al. How Memory Management Impacts LLM Agents. 2025. https://arxiv.org/pdf/2505.16067
48. More Memory, Worse Agents: Error Reproduction and Anti-Persistence in LLM Agents. 2026. https://arxiv.org/pdf/2610.27406
49. Panickssery A., Bowman S., Feng S. LLM Evaluators Recognize and Favor Their Own Generations. 2024. https://arxiv.org/pdf/2404.13076
50. Goel S. et al. Great Models Think Alike and this Undermines AI Oversight. 2025. https://arxiv.org/pdf/2502.04313
51. Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels. 2026. https://arxiv.org/pdf/2605.29800
52. Bikhchandani S., Hirshleifer D., Welch I. A Theory of Fads … as Informational Cascades. 1992. https://snap.stanford.edu/class/cs224w-readings/bikhchandani92fads.pdf
53. Bikhchandani S., Hirshleifer D., Tamuz O., Welch I. Information Cascades and Social Learning. 2021. https://www.nber.org/system/files/working_papers/w28887/w28887.pdf
54. Shumailov I. et al. AI models collapse when trained on recursively generated data (Nature 2024; preprint). 2023. https://arxiv.org/abs/2305.17493
55. Gerstgrasser M. et al. Is Model Collapse Inevitable? 2024. I did not open the text; the finding rests on the note at https://arxiv.org/html/2410.12954v2 and on search results.

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
