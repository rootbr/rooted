# Human review that catches errors: error share, seeded errors, selection and sampling

This unit studies when human review catches errors. It covers how the share of errors among the reviewed items changes what a reviewer misses, how seeded errors measure a reviewer's sensitivity, which cases a machine should pass to a person, how to select items for review, and what to do when there are more escalations than the person can handle. Research date: December 2026. A number in brackets, such as [3], points to the numbered source in section 7; that section also says which sources I opened and which I saw only in search excerpts.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

1. A person misses an error more often the rarer errors are among the reviewed items. At a target share of 1 %, misses are 2–4 times more frequent than at 50 %: in the laboratory, among baggage screeners and among radiologists in the clinical stream. Therefore the operator is a weak check on a random sample of cards the agent closed on its own, where errors are few, and a tolerable check on a set enriched with errors (*confirmed*).
2. Two remedies against the criterion shift have measured effects: seeded "bursts" with feedback after the verdict, and a second independent reader. A reviewer's sensitivity is measured with seeded cases whose answer is known. But a reliable estimate for one reviewer needs about 100 seeded events (*one source*, baggage screening). On a backlog of about 150 cards, 10–20 seeded cards catch only a gross failure: if all are caught, the lower 95 % bound of sensitivity is 0.74 and 0.86 (*analyst's calculation*).
3. In two retrospective mammography studies, the pair of machine and human outperformed each of them alone (*confirmed*; both studies were funded by the developers). In both, the handoff rule was learned on labeled data where the human's accuracy was known. Language models do not recognize an underspecified question on their own (*one source*, 20 models). So "pass on what the person knows better" can be carried out only as a rule over the fields of the record, checked against the operator's labeled answers (*analyst's proposal*).
4. Selection by suspicion finds more errors than random selection when the selection signal does not depend on the decider: an outcome, a clinician's referral (*confirmed* for radiology). A sample drawn by a model's score is unbiased only when the inclusion probabilities are known. With a poor uncertainty estimate, such a sample is worse than a uniform one (*confirmed* for unbiasedness, *one source* for the risk). The errors of language models coincide, and the suspicion of a judge from the same family is blind to their shared errors (*one source*).
5. When there are more signals than a person can handle, ranking by severity helps, while simply switching off weak signals helps little (*one source*, one hospital network). Industrial norms keep the top priority at about 5 % of the stream (*common opinion*). I did not find a measurement of what a trigger order written before launch gives.

## 2. How the evidence is labeled

- *confirmed* — two or more independent sources support the statement.
- *one source* — the statement rests on one source (or on one group or one institution).
- *common opinion* — a view repeated in the field; I did not open its primary source.
- *analyst's proposal* — the analyst's own conclusion drawn from the sources.
- *analyst's calculation* — the analyst's own arithmetic.
- *transfer from another field* — a result obtained in another field and applied here.
- *from a secondary account* — taken from a retelling of the source, not from the source itself.
- *preprint* — a paper not yet peer reviewed.
- *corrected*, *refuted*, *not confirmed* — verdicts in section 5 on the claims of the first-round units.

A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### 3.1. Error share, vigilance and showing the machine's verdict

**Finding.** The rarer an error is among the reviewed items, the more readily the reviewer answers "clean": the criterion shifts. Attention declines over time, and more strongly at a high pace. A shown machine verdict pulls even experienced reviewers along. The effects of seeded "bursts" with feedback, of a second reader, of short breaks and of accountability for accuracy have been measured.

**Evidence.**
- *Prevalence effect.* In simulated baggage screening, misses were 16 % at a target share of 10 % and 30 % at 1 % (2005) [1]. In an independent laboratory replication with mammograms, misses were 7, 16 and 30 % at 50, 10 and 1 % (2020) [4]. On the second day, misses at 1 % did not decrease: 0.52 and 0.56. This is a criterion shift, not a loss of sensitivity, and requests to hold the criterion did not help (2007) [2].
- *Clinic.* Mammograms with cancer were mixed into the screening stream at a share of about 1 %: radiologists missed 30 %. At a share of 50 %, on the same images, they missed 12 % (2013) [3]. 125 newly trained screeners also missed more often with rare targets (2013) [5]. *Confirmed*; [2][3][5] are one laboratory school, [4] is another.
- *What helped.* Short "bursts" of high prevalence with full feedback held the criterion in the following rare phase without feedback; the authors call this the most successful remedy (2007) [2]. Among screeners, the block after a burst gave fewer misses (2013) [5]. Double reading reduced misses noticeably (2020) [4]. The meta-analysis on the role of feedback [17] could not be opened.
- *Vigilance.* The decrement is stable after the first 30 minutes. Breaks of 30 seconds every 5 minutes reduced it noticeably; appeals for attention did not (review, 2025) [8]. In a meta-analysis of 138 conditions, the decrement grows with the event rate: from almost zero to an effect size of 0.5–1.0 (1995) [8][9]. Screeners kept their hit rate for up to 60 minutes at low and medium load and lost hits at high load (2023) [7]. A decrement over a long shift at a high pace had been seen earlier too (2016) [6]. The EU norm is a break after 20 minutes [7]. *Confirmed*: the decrement depends on load, not only on time.
- *Volume per session.* Across 2.9 million studies, major discrepancies occurred more often at the end of a shift (peak at the 10th–12th hour). Shifts with a discrepancy had 119 studies on average, against 68 (2018) [12]. In code review, a pace above 200 lines per hour finds fewer defects (617 programs, student data, 2009) [10]. A tool vendor, drawing on 2,500 reviews, advises 200–400 lines, no more than 60–90 minutes and a pace below about 450 lines per hour (2006) [11]. Manual reviewers of legal documents found 25 to 80 % of the relevant ones (2011) [42]. I did not find norms for reviewing records of decisions.
- *Showing the machine's verdict.* Among 27 radiologists, a false "AI" hint lowered the accuracy of experienced readers from 82 % to 45.5 %, and of inexperienced ones from almost 80 % to under 20 % (2023) [28]. When the person was told only that the model abstained, without being shown its prediction, the person's accuracy was highest (2022) [23]. *Confirmed*.
- *Accountability and training.* Accountability for accuracy reduced both omission errors and errors of following the automation (2000) [29]. Training reduced only the errors of following (2000) [30]. I did not find a measurement of "forced justification".

**Against.** The prevalence measurements come from visual search; their transfer to reading a card is an *analyst's proposal*. [10] is student data, and [11] comes from the vendor.

**Implication for the agent.** If 2–5 % of the cards the agent closed on its own are errors, a random sample of 20 cards will hold 0–1 real errors, and the operator is in the rare-target mode. Five seeded cards in 20 raise the error share to 20 % and higher. At a sensitivity of 0.7 and an error share of 5 %, a sample of 20 passes without a finding with probability 0.49; without the correction for sensitivity, the probability is 0.36 (*analyst's calculation*).

### 3.2. Seeded errors: measuring sensitivity and keeping the record clean

**Finding.** Seeded cases measure sensitivity only if they resemble real ones and are not recognized. A reliable estimate for one person needs on the order of a hundred events; a small number catches only a gross failure. The records of seeded cases are kept apart.

**Evidence.**
- *Threat image projection (TIP).* The system itself inserts fictional threats into bag images, and the outcome is logged in separate categories: hit, miss, alarm without TIP, correct rejection [20]. Across 728 screeners and 1.2 million events, about 100 events give a reliability of at least 0.7 if TIP is hard, that is, the hit rate is below 0.9 (2025) [18]. An early study obtained a reliability of no more than 0.58 even over seven months (2005) [19]. Unrealistic insertions are easier to notice, so TIP overstates the detection of real threats (2022) [20]. *Confirmed* for "many events are needed, and hard ones"; the number 100 rests on *one source*.
- *Error seeding in software.* Mills's estimate (1972): N ≈ n·S/s, where S is the number of seeded errors, s the number of seeded errors found and n the number of real errors found. It holds only if the seeded errors are as hard as the real ones; if they are easier, the remainder is underestimated [14]. *Common opinion*; the primary report was not opened.
- *Capture–recapture.* In inspections, the models usually underestimated the number of defects, and their accuracy depended strongly on the number of inspectors; the Mh model with the jackknife estimator is recommended (2000) [13]. The models assume independent inspectors. A judge from the same family as the agent would break this assumption (*analyst's proposal*).
- *Control questions in crowdsourcing.* They must look like ordinary tasks and must not repeat: a question seen again spoils the estimate. New control questions are built from real ones, changed so that the answer flips in a known way (2011) [15]. In theory, the optimal number of control questions grows as √ℓ for the "control first" estimate and as ℓ/√(nt) for the joint estimate (2013) [16]. I saw the notation only in an excerpt; *one source*.

**Against.** A hundred events against about 150 real cards make 40 % extra work; a full estimate on the TIP pattern cannot be carried out (*analyst's calculation*).

**Implication for the agent.** By Liu et al., at ℓ ≈ 150 about 12 seeded cards are needed (*transfer from another field*). If all are caught, the one-sided 95 % lower bound of sensitivity is 0.74 at 10 seeded cards and 0.86 at 20 (*analyst's calculation*). Both paths give 10–20 seeded cards for the backlog as a check for a gross failure, not as a measure of the operator.

### 3.3. The machine decides the confident cases, the person the rest

**Finding.** The pair wins when the handoff rule is learned on data where the accuracy of both the machine and the person was measured. Then the person receives the cases where the person is stronger. A language model's self-assessment does not provide such a selection.

**Evidence.**
- *CoDoC (2023).* The system learns to choose between the AI and the clinical workflow. On British mammograms it gave 25 % fewer false positives at the same false-negative rate than double reading with arbitration, and 66 % less clinician work; these are retrospective simulations [21]. A commentary on the study says that if the AI is better than the readers, handoff by confidence does not improve the result [43].
- *Decision referral (2022).* Almost 1.2 million studies: the AI decided the confidently normal and the confidently suspicious cases, and radiologists read the rest. Sensitivity rose by 2.6 and specificity by 1.0 percentage points against the radiologists, and the AI closed 63 %. A radiologist alone was stronger than the AI alone, and the pair was stronger than both. The study is retrospective and was commissioned by the developer [22]. *Confirmed* with a reservation: both studies are retrospective and come from interested parties.
- *The human's error per case.* Automation wins when the error of both the algorithm and the human is estimated for each case (2019, *preprint*) [24].
- *Abstention of language models.* 20 models, more than 35,000 questions without an answer, including underspecified ones: abstention is not solved, and scale does not help. Reasoning training lowers it by 24 % on average, and a system prompt helps partly (2025) [25].
- *Rules instead of confidence.* Regions of the data learned from labels and described in words "sometimes" raise the accuracy of the pair; where the AI was much stronger than people, its own uncertainty was enough (2023) [26]. I did not find a comparison of "a rule over fields against abstention" for language models.
- *Coinciding errors.* Across more than 350 models, when two models both erred, they gave the same wrong answer in 60 % of cases on one dataset. A judge overrates the accuracy of models weaker than itself (2025) [27].

**Against.** Both studies are visual classification with thousands of labeled cases, while the agent has almost no labels.

**Implication for the agent.** The class "to the person" is set by fields: an unaccepted proposal; an accepted architectural decision with four or more dependents; a ground about intent, the client or the price. The threshold is checked against the operator's blind answers, and the agent's self-assessment is not made a gate (*analyst's proposal* based on [21][22][25]).

### 3.4. Which sample finds genuine errors

**Finding.** Non-random selection in radiology found an order of magnitude more significant errors, but its signal came from people and outcomes, not from a score of the same model. An unbiased estimate of the error share requires that every card have a known nonzero probability of entering the sample.

**Evidence.**
- *Radiology.* In one department, 1,690 cases of random review gave no significant discrepancy at all. 190 cases submitted by radiologists from consultations and conferences gave 94 significant and 36 major ones (2018) [35]. By the AHRQ review, random selection gives 0.8–3.8 % discrepancies and non-random selection 1.6–13.2 % [36]. In a random program with 42,891 reviews, the useful yield was 0.5 %, and over 14 quarters it fell from 1.1 % to 0.3 % (2018) [37]. A tool with better randomness and partial blinding raised the share of significant discrepancies fivefold against the earlier 0.19 % [38]. *Confirmed*.
- *Audit.* By ISA 530, sampling is the examination of less than 100 % of the items, where each item has a chance to be selected. Selecting key items by judgment is not counted as sampling and carries a risk outside the sample. Monetary-unit sampling is weak for understatement: an item with a zero amount has almost no chance of entering the sample. Key items are examined in full, and the sample is drawn from the remainder [34] (the last point is *from a secondary account*: secondary guides).
- *Active testing.* Points to label are chosen by a surrogate model, and the bias is removed by inverse-probability weights (2021) [31]. Active statistical inference labels where the model is uncertain and gives valid confidence intervals (2024) [32]. With inaccurate uncertainty, such a sample can be "potentially worse than naive uniform"; a robust variant guarantees a result no worse than uniform (2025) [33]. *Confirmed* for unbiasedness, *one source* (one group) for the risk.

**Against.** In radiology, non-random selection came from outcomes and colleagues' referrals, while random review suffered from incomplete submission and a lack of blinding [37][38]. I did not find a comparison of "suspicion from a model of the same nature against a random sample" for genuine errors.

**Implication for the agent.** Decisions with four or more dependents are key items and are reviewed in full. The remainder (unaccepted proposals and the rest) is sampled by strata with known inclusion probabilities, and suspicion comes from signals outside the family of the deciding model (*analyst's proposal* based on [27][33][34][35]; details in section 4).

### 3.5. More escalations than capacity

**Finding.** Ranking signals by severity, where the top tier is small and interrupts work, raises the share of accepted signals. Switching off weak signals gives little.

**Evidence.**
- *Ranking.* Two hospitals used one drug-interaction checking service (2004–2005). With tiering by severity, alerts were accepted in 29 % of cases, and without it in 10 %. The highest tier (0.2 % of alerts) was a hard stop; without tiering, the same severe alerts were accepted in 34 % of cases (2009) [39]. After the move from the same tiered system to a commercial one, acceptance of severe alerts fell from 100 % to 8.4 %, and of medium ones from 29.3 % to 7.5 %. Switching off the weakest alerts cut the stream by 50.5 %, but acceptance of severe alerts rose only from 9.1 % to 12.7 % [40]. In substance this is *one source*: one hospital network.
- *Industrial alarms.* By ISA-18.2 and EEMUA 191, about one alarm per operator per 10 minutes is acceptable, and more than 10 is a flood. The target distribution of priorities is about 80 % low, 15 % medium and 5 % high. Priority is a function of the severity of consequences and the time to respond. An alarm that needs no operator action does not count as an alarm [41]. *Common opinion*: I saw only secondary accounts.

**Against.** [39][40] compare institutions and systems, not an order written before launch; I did not find a measurement of the benefit of such a written order.

**Implication for the agent.** When the review triggers send the person more cards than the person can handle, a top tier on the 5 % pattern is 7–8 cards of a backlog of about 150 (*analyst's calculation*). Disagreement among k runs and a change under reordering are one symptom of an unstable judge. It is reasonable to send such a card to a rerun or to a stronger judge, not to the person (*analyst's proposal*).

## 4. Candidate rules

| Mechanism | The rule in one sentence | Source | Confidence | What would refute the rule |
|--|--|--|--|--|
| Seeded cards in the audit sample | Every session of random review of the cards the agent closed on its own gets seeded cards with a known error mixed in, so that the share of erroneous cards among those reviewed is not below about 20 % (for example, 5 in 20). | [1][2][3][4] | medium: transfer from visual search | The share of seeded cards caught does not depend on their share in the session |
| Burst with feedback | A session starts with 3–5 seeded cards, and the correct answer is shown right after the operator's verdict. | [2][5] | low: one laboratory school, visual search | Errors caught after the burst are no more frequent than before it |
| Count of seeded cards and the bound | Sensitivity is the share of seeded cards caught, with a one-sided 95 % lower bound (10 of 10 → ≥0.74, 20 of 20 → ≥0.86); 10–20 seeded cards in the backlog catch a gross failure, while a measure of the person needs about 100. | [16][18][14] | medium for the calculation, low for the transfer | Seeded cards are caught noticeably more often than real errors found later by outcome |
| Seeded cards outside the record | A seeded card is built by replacing the ground in a real card with a known correct answer, is kept in a separate hidden list and is not repeated; the verdict on it is not written into the record of decisions and is revealed as a check after the answer. | [15][20] | medium; the design is an *analyst's proposal* | The operator guesses seeded cards more often than chance, or an answer on a seeded card got into the record of decisions |
| Verdict before the score is shown | On a sampled or handed-over card, the operator gives a verdict seeing the facts and anchors but not the agent's score or argument; the card says only "handed over". | [23][28] | high for the direction | Blind and open verdicts disagree with the outcome equally often |
| Accountability for accuracy | The operator knows in advance that the verdicts are checked against seeded cards and against the outcome, and that accuracy is checked, not speed. | [29][30] | low: one laboratory experiment | The share of seeded cards caught does not change after the check is announced |
| Handoff by a rule over fields | The class "to the person" is set by the fields of the record (an unaccepted proposal, four or more dependents, a ground about intent, the client or the price); the threshold is checked against the operator's blind answers, and the agent's self-assessment is not made a gate. | [21][22][25][26] | medium | On labeled cards, the agent's abstention finds the cards where the person is stronger with recall no lower than the rule's |
| Key items and known probabilities | Decisions with four or more dependents are reviewed in full; the remainder is sampled by strata, each card has a known inclusion probability π no lower than the uniform level, suspicion only raises π, and the error share is computed with the weight 1/π. | [31][32][33][34] | high for unbiasedness, medium for the budget share | The weighted estimate differs from a full blind review of a stratum by more than its interval |
| Independent suspicion signal | Suspicion is built from signals outside the family of the deciding model (a failed script, a shifted anchor, a source from chats and meetings, an outcome); the score of a judge from the same family is only a secondary multiplier. | [27][35][36][33] | medium | Ranking by a judge from the same family finds as many errors in the top share, including those where the judge agreed with the agent |
| Session length | A session lasts no more than 60 minutes with short pauses, and it holds 60 divided by the measured minutes of one blind verdict cards (at 6 minutes, 10 cards, that is, 15 sessions for a backlog of 150). | [7][8][10][11][12] | low: transfer, time per card not measured | The share of seeded cards caught in the last third of the session is not lower than in the first |
| Trigger order before launch | Before launch, priority is written down as a function of irreversibility, contestedness and response deadline; the top tier is no more than about 5 % of the stream (7–8 of 150), and the rest go to a rerun, to a stronger judge or to the sample. | [39][40][41] | medium for ranking, low for the numbers | On a run of 30–50 cards, more cards go to the person than the measured capacity, or the operator overturns the top tier no more often than the lower ones |
| Merging equivalent triggers | Disagreement among k runs and a change under reordering are one trigger, "the judge is unstable"; a trigger that never changed the outcome on a run is switched off, but this does not replace ranking. | [40]; the merging is an *analyst's proposal* | low | After merging, the share of errors among the cards not handed over grows |

## 5. Corrections to the first-round units

- **Radiology: 1,690 random cases without significant errors against 190 cases with 130 significant and major ones.** The numbers are *confirmed* [35][36]. The interpretation is *corrected*: the non-random cases were submitted by radiologists on the basis of outcomes and referrals, while random review suffered from incomplete submission and a lack of blinding [37][38]. These data give no argument for ranking by a model's suspicion.
- **"The rest of the budget goes to the most suspicious cards".** As a standalone rule for suspicion from a model of the same family, it is *refuted*: the errors of models coincide [27], and a sample drawn by inaccurate uncertainty can be worse than a uniform one [33]. *Corrected*: suspicion raises the inclusion probability above the uniform level, and the estimate uses the weights 1/π [31][32][33].
- **"Automation bias is not removed by training".** *Corrected*: training reduced the errors of following the automation, but not the omission errors [30]; accountability for accuracy reduced both kinds [29].
- **The verdict before the AI's answer is shown.** *Confirmed* by two new independent studies [23][28].
- **"Pass on what the person knows better".** *Corrected*: the gain of the pair was measured where the handoff rule was learned on data with a known human accuracy [21][22], and models do not recognize underspecification on their own [25]. The form that can be carried out is a rule over fields, checked against the operator's blind answers.
- **"Handoff is not a safety valve".** *Corrected* toward the estimate: the lever is the share of errors among the reviewed items [1][3][4]. The vendor's figure of 13.6 % was obtained with one dangerous command per session, in the rare-target mode; it is a property of the mode, not a constant sensitivity of the operator.
- **"A set with known answers".** *Confirmed* and refined: a reliable estimate of a person needs about 100 hard seeded cases [18], they must look like ordinary work and must not repeat [15], and easy ones lead to an underestimate of the remainder [14][20].
- **A handoff budget on the SRE norm.** *Corrected*: data on vigilance and session length replace the analogy with incidents [7][8][12]; the time per card is not measured.
- **More triggers than budget.** The risk is *confirmed* as a class [39][40]; the remedy is ranking with a small top tier [39][41].
- **"A batch instead of a stream".** *Not confirmed*: the yield of review falls with the volume of one viewing [10][11], so only a small batch is useful.
- **A sample size of 59 at 5 % and 95 %.** The arithmetic is right, but it lacks the correction for the reviewer's sensitivity: at 0.7, a sample of 20 misses everything with probability 0.49, not 0.36 (*analyst's calculation*).

## 6. Open questions

1. How many minutes does a blind verdict on one card take? Session length, the number of seeded cards and the feasibility of the audit depend on it. A measurement on 10–20 cards would settle it.
2. Are seeded cards built from real cards caught as often as real errors? Easy TIP insertions overstate detection [20]. A comparison with errors found later by outcome or by a full review would settle it.
3. Which selects the cards where the person is stronger better: a rule over fields or the agent's abstention? I searched for learning to defer, selective prediction and abstention, and found no direct comparison for language models. A labeled sample with the accuracy of the agent, of the person and of the pair would settle it.
4. Does the suspicion of a judge from the same family rank genuine errors better than a random sample does? I did not find this. A comparison on labeled cards, with the share of errors where the judge agreed with the agent, would settle it.
5. How many judgments of this kind does a person give per session without a loss of quality? I found code review, radiology and screening; legal review gave no numbers per hour, and I did not search peer review of papers. The share of seeded cards caught in each third of the session would settle it.
6. What does a trigger order written before launch give? I searched tiering of alerts and alarm norms, and there is no measurement. A dry run of 30–50 cards with a written order and a comparison of the stream with capacity would settle it.
7. The prevalence effect in proofreading, and the effect of a forced justification of the verdict: I did not search for these within the budget. A search on proofreading and on justification under automation bias would settle it.

## 7. Sources

1. Wolfe J. M., Horowitz T. S., Kenner N. M. Rare items often missed in visual searches. Nature, 2005. https://search.bwh.harvard.edu/new/pubs/WolfePrevalenceNature05.pdf — seen through a search excerpt, not opened.
2. Wolfe J. M. et al. Low target prevalence is a stubborn source of errors in visual search tasks. J Exp Psychol Gen, 2007. https://pmc.ncbi.nlm.nih.gov/articles/PMC2662480/ — excerpt, not opened.
3. Evans K. K., Birdwell R. L., Wolfe J. M. If you don't find it often, you often don't find it. PLoS ONE, 2013. https://doi.org/10.1371/journal.pone.0064366 — excerpt, not opened.
4. Kunar M. A., Watson D. G., Taylor-Phillips S. Double reading reduces miss errors in low prevalence search. Accepted manuscript, 2020. https://wrap.warwick.ac.uk/id/eprint/141719/ — I opened the abstract; the numbers 7/16/30 % are from an excerpt.
5. Wolfe J. M., Brunelli D. N., Rubinstein J., Horowitz T. S. Prevalence effects in newly trained airport checkpoint screeners. J Vision, 2013. https://jov.arvojournals.org/article.aspx?articleID=2194118 — excerpt, not opened.
6. Meuter R. F. I., Lacherez P. F. When and why threats go undetected. Human Factors, 2016. https://journals.sagepub.com/doi/10.1177/0018720815616306 — excerpt, not opened; accounts disagree on the size of the effect.
7. Buser D., Schwaninger A., Sauer J., Sterchi Y. Time on task and task load in visual inspection. Applied Ergonomics, 2023. https://pubmed.ncbi.nlm.nih.gov/37207523/ — excerpt, not opened.
8. Klein R. M., Feltmate B. B. The vigilance decrement: its first 75 years. Frontiers in Cognition, 2025. https://www.frontiersin.org/journals/cognition/articles/10.3389/fcogn.2025.1632885/full — opened (the first 100,000 characters).
9. See J. E., Howe S. R., Warm J. S., Dember W. N. Meta-analysis of the sensitivity decrement in vigilance. Psychol Bull, 1995. — through [8] and an excerpt, not opened.
10. Kemerer C. F., Paulk M. C. The impact of design and code reviews on software quality. IEEE TSE, 2009. https://sites.pitt.edu/~ckemerer/PSP_Data.pdf — excerpt, not opened.
11. SmartBear (Cohen J.). Code review at Cisco Systems. 2006, a tool vendor. https://static0.smartbear.co/support/media/resources/cc/book/code-review-cisco-case-study.pdf — excerpt, not opened.
12. Hanna T. N. et al. Effect of shift, schedule, and volume on interpretive accuracy. Radiology, 2018. https://pubs.rsna.org/doi/10.1148/radiol.2017170555 — excerpt, not opened.
13. Briand L. C., El Emam K., Freimut B. G., Laitenberger O. A comprehensive evaluation of capture-recapture models for estimating software defect content. IEEE TSE, 2000. https://dl.acm.org/doi/10.1109/32.852741 — excerpt, not opened.
14. Mills H. On the statistical validation of computer programs. IBM FSC-72-6015, 1972; account: Dr. Dobb's, "Software Quality", https://www.drdobbs.com/software-quality/184410506 — excerpt; the primary report was not opened.
15. Oleson D. et al. Programmatic gold. AAAI HCOMP Workshop, 2011. https://cdn.aaai.org/ocs/ws/ws0800/3995-16701-1-PB.pdf — excerpt, not opened.
16. Liu Q., Ihler A., Steyvers M. Scoring workers in crowdsourcing: how many control questions are enough? NeurIPS, 2013. https://proceedings.neurips.cc/paper/2013/file/cc1aa436277138f61cda703991069eaf-Paper.pdf — excerpt, not opened.
17. The role of feedback in the low-prevalence effect: a meta-analysis of criterion shifts in visual search. PMC; year and authors not seen. https://pmc.ncbi.nlm.nih.gov/articles/PMC13710735 — I saw only the title in the search results; it could not be opened (browser check).
18. Authors not seen. Reliability and validity of threat image projection data as a measure of performance in X-ray baggage screening. ScienceDirect, 2025. https://www.sciencedirect.com/science/article/pii/S096585642500268X — excerpt; it could not be opened (403).
19. The Schwaninger group (from an account). Using threat image projection data for assessing individual screener performance. WIT Press, SAFE 2005. https://www.witpress.com/Secure/elibrary/papers/SAFE05/SAFE05041FU.pdf — excerpt, not opened.
20. How realistic is threat image projection for X-ray baggage screening? Sensors, 2022. https://doi.org/10.3390/s22062220; NPSA guidance on TIP (year not seen): https://www.npsa.gov.uk/system/files/documents/cc/6c/Threat-image-projection-TIP-guidance.pdf — excerpts, not opened.
21. Dvijotham K. et al. Enhancing the reliability and accuracy of AI-enabled diagnosis via complementarity-driven deferral to clinicians. Nature Medicine, 2023. https://www.nature.com/articles/s41591-023-02437-x — excerpt, not opened; the authors are from Google.
22. Leibig C. et al. Combining the strengths of radiologists and AI for breast cancer screening. Lancet Digital Health, 2022. https://www.vara.ai/publications/decision-referral — excerpt, not opened; the study was commissioned by the developer.
23. Bondi E. et al. Role of human-AI interaction in selective prediction. AAAI, 2022. https://ojs.aaai.org/index.php/AAAI/article/view/20465 — excerpt, not opened.
24. Raghu M. et al. The algorithmic automation problem: prediction, triage, and human effort. arXiv:1903.12220, 2019. — excerpt, not opened.
25. Kirichenko P., Ibrahim M., Chaudhuri K., Bell S. J. AbstentionBench: reasoning LLMs fail on unanswerable questions. arXiv:2506.09038, 2025. https://arxiv.org/abs/2506.09038 — excerpt, not opened.
26. Mozannar H. et al. Effective human-AI teams via learned natural language rules and onboarding. NeurIPS, 2023. https://proceedings.neurips.cc/paper_files/paper/2023/file/61355b9c218505505d1bedede9da56b2-Paper-Conference.pdf — excerpt, not opened.
27. Kim E., Garg A., Garg N. Correlated errors in large language models. ICML, 2025. https://arxiv.org/abs/2506.07962 — excerpt, not opened.
28. Dratsch T. et al. Automation bias in mammography. Radiology, 2023. https://pubs.rsna.org/doi/10.1148/radiol.222176; RSNA press release, 2023: https://www.rsna.org/news/2023/may/ai-bias-may-impair-accuracy — I opened the press release.
29. Skitka L. J., Mosier K. L., Burdick M. Accountability and automation bias. Int J Human-Computer Studies, 2000. https://www.researchgate.net/publication/222529002_Accountability_and_automation_bias — excerpt, not opened.
30. Skitka L. J., Mosier K. L., Burdick M., Rosenblatt B. Automation bias and errors: are crews better than individuals? Int J Aviation Psychology, 2000. https://www.researchgate.net/publication/11803750 — excerpt, not opened.
31. Kossen J., Farquhar S., Gal Y., Rainforth T. Active testing: sample-efficient model evaluation. ICML, 2021. https://proceedings.mlr.press/v139/kossen21a.html — excerpt, not opened.
32. Zrnic T., Candès E. Active statistical inference. ICML, 2024. https://proceedings.mlr.press/v235/zrnic24a.html — excerpt, not opened.
33. Li P., Zrnic T., Candès E. Robust sampling for active statistical inference. arXiv:2511.08991, 2025. https://arxiv.org/abs/2511.08991 — I opened the abstract.
34. IAASB. ISA 530 Audit sampling; I did not check the year of the edition (the search results also hold an early edition). https://www.ibr-ire.be/docs/default-source/fr/documents/reglementation-et-publications/normes-et-recommandations/isa/isa-english-version/isa-530_en.pdf — excerpt, not opened; the point on monetary units is from secondary guides.
35. Itri J. N. et al. Random versus nonrandom peer review: a case for more meaningful peer review. JACR, 2018. https://www.sciencedirect.com/science/article/abs/pii/S1546144018303995 — excerpt, not opened.
36. AHRQ. Making Healthcare Safer III: Diagnostic errors. Year not checked. https://www.ncbi.nlm.nih.gov/books/NBK555525/ — excerpt, not opened.
37. Yield of learning opportunities from a radiology random peer review program. AJR, 2018. https://doi.org/10.2214/AJR.17.19373 — excerpt, not opened.
38. Integration of peer review in PACS results in a marked increase in the discrepancies reported. AJR (year not checked). https://ajronline.org/doi/pdf/10.2214/AJR.19.21952 — excerpt, not opened.
39. Paterno M. D. et al. Tiering drug-drug interaction alerts by severity increases compliance rates. JAMIA, 2009. https://doi.org/10.1197/jamia.M2808 — excerpt, not opened.
40. Reduced effectiveness of interruptive drug-drug interaction alerts after conversion to a commercial electronic health record. Year not checked. https://ncbi.nlm.nih.gov/pmc/articles/PMC6206354 — excerpt, not opened.
41. ISA-18.2 / IEC 62682 and EEMUA 191 (1999, 4th ed.) — from secondary accounts: https://reynoldsbauhm.co.uk/alarm-standards-isa182, https://github.com/DanShinde/alarmkpi — excerpts; I did not open the norms themselves; these are consultants' pages.
42. Grossman M. R., Cormack G. V. Technology-assisted review in e-discovery can be more effective and more efficient than exhaustive manual review. Richmond J. Law & Technology, 2011. https://scholarship.richmond.edu/jolt/vol17/iss3/5/ — excerpt, not opened; the range 25–80 % is from an account.
43. Gilbert F. Balancing human and AI roles in clinical imaging. A commentary in Nature Medicine on [21]; year not seen. https://www.repository.cam.ac.uk/bitstreams/90089cef-9445-4be1-a386-4659182d6251/download — excerpt, not opened.

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
