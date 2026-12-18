# Criteria of a correct decision

This unit studies operational criteria of a correct decision when feedback is slow: what can be checked at the moment of a decision, what can be judged later by its outcome, and how a wrong rule differs from a wrong decision. It builds on the first-round report of the study and on the appraisal of that report. Neither is carried into this directory, so section 5 restates each point it answers. Research date: December 2026; numbers in brackets point to the list of sources in section 7.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

1. A structured process is associated with better outcomes in field data and in forecasting tasks. Causation is not proven, and where the protocol was made mandatory, the effect on the outcome disappeared. So the completeness of a record's fields is not a measure of decision quality (*confirmed* for the association; *one source* for the failure of the mandatory protocol).
2. I did not find data on inter-rater agreement for the elements of decision quality: frame, alternatives, information, values, reasoning, commitment. On neighboring scales, kappa and ICC are about 0.6–0.7 (*confirmed* for the neighboring scales; *not found* for the elements themselves).
3. A rubric and binary questions raise agreement between model judges. In a preregistered experiment this gain did not bring the judges closer to experts, so agreement between runs does not prove that an assessment is correct (*confirmed* for the rise in agreement; *one source* for the gap from experts).
4. The override rate signals "the rule is wrong" only together with the outcome of the overrides themselves. The rate itself depends on the reviewer, and the outcome is observed selectively (*confirmed*).
5. On a record of 150 decisions with one operator, the outcome can be checked by decision class (classes of 75 and 13 decisions) and by rule with a pool of ~33 applications or more, but not by the pair "remedy × area". A scheduled annual review of rules is more reliable than a threshold on the override rate (*analyst's proposal*, based on an analyst's calculation and SR 11-7).

## 2. How the evidence is labeled

- *confirmed*: two or more independent sources support the statement.
- *one source*: one source supports the statement.
- *common opinion*: a view widely held in the field without a specific test behind it.
- *analyst's proposal*: the analyst's own proposal or supposition, built on the sources but not tested.
- *my proposal*: the same, stated in the first person.
- *from an excerpt*: the source is known to me only from a search excerpt; such a source does not carry the label *confirmed*.
- *not found*: a search for the evidence returned nothing.
- *analyst's calculation*: a number the analyst computed from the stated inputs.
- *transfer from another field*: a result carried over from a field other than the one the statement is about.
- *high*, *medium*, *low* (section 4): the confidence in a candidate rule.
- In section 5: *confirmed*, *confirmed with a correction*, *partly confirmed*, *corrected* and *supported* (*supported by transfer from another field*) state how a first-round claim fared against the new evidence.

A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### 3.1. Process and outcome: what links them and where it does not transfer

**Finding.** The association is correlational. Only checklists have a causal test, and the pilot diverges from the mandatory rollout.

**Confidence.** *Confirmed* for the association; *one source* for each field.

**Evidence.**
- 1,048 major decisions, 17 practices, 8 of them about analysis: process explained six times more of the variation in outcomes than analysis did. The top quarter by process against the bottom quarter gave +6.9 pp of ROI; by analysis, +5.3 pp (ROI is known for 673 decisions). The outcome is the respondents' self-assessment; the authors themselves name a "halo effect". The publisher is a consulting firm, and one author is its director [1].
- 52 strategic decisions in 24 companies, longitudinal [2]. I know the association of procedural rationality with effectiveness only from an excerpt: the abstract is truncated.
- Mechanical combination of data is on average 10 % more accurate than clinical judgment. It is notably better in 33–47 % of studies; human judgment is notably better in only 6–16 % [8]. The structured interview is the most valid selection method even after a correction that lowered the estimates by 0.10–0.20 [9].
- A high score in decision-making competence (A-DMC) is associated with fewer bad life outcomes, adjusted for ability [10], age and income [11]. The outcome is self-reported.
- The WHO surgical checklist of 19 items, in a pilot in 8 hospitals (before and after, 3,733 and 3,955 patients): mortality 1.5 % → 0.8 %, complications 11.0 % → 7.0 % [5]. In the mandatory rollout in 101 Ontario hospitals (109,341 and 106,370 operations): mortality 0.71 % → 0.65 % (OR 0.91; 95 % CI 0.80–1.03), complications 3.86 % → 3.82 % [6].
- A premortem in 178 students lowered confidence in a plan more than the other techniques did (25 points against 14 for a pros-and-cons list). Calibration and plan quality were not measured [7] (*from an excerpt*).

**Against.** There are no randomized comparisons except for the checklist. In [1], [10] and [11] the outcome is self-reported, and a halo can create the association. Transfer requires that checking an element change the decision maker's behavior, and in Ontario [6] a mandatory checklist went with no significant change in mortality or complications; the abstract does not say how the checklist was completed.

**For the agent.** The presence of a field is not an assessment of quality. An assessment of process is a hypothesis that the outcome tests on the agent's own record of decisions.

### 3.2. Elements of quality at the moment of decision and inter-rater agreement

**Finding.** The six links of Decision Quality map onto the fields of a decision record, but there is no method to check them and no data on inter-rater agreement.

**Confidence.** *One source* for the framework; *not found* for agreement.

**Evidence.**
- Decision Quality: frame, alternatives, reliable information, clear values and trade-offs, sound reasoning, commitment to act. A decision is no better than its weakest link. "100 % on a link" means that further effort, in the decision makers' own judgment, will not pay off [3]. This is a self-assessment, not an external criterion; the publisher sells consulting on the method.
- The mediating assessments protocol (MAP): the attributes are set in advance, each is assessed independently and in percentiles, and the overall conclusion comes last [4] (*from an excerpt*). I did not find trials of MAP on strategic decisions. Its support is the data on the structured interview [9].
- The engineering analog is the fields of an ADR: context, drivers, options, consequences. In ~4,300 ADRs from ~550 open repositories, alternatives and drivers are described worst (a model classified the texts) [15]. Explicit reasoning about options improved the designs of 20 designers, more so for inexperienced ones [14] (*from an excerpt*).
- Inter-rater agreement is known only on neighboring scales. The OPTION scale (patient involvement in a decision), on 186 recordings of 21 physicians: ICC 0.62, kappa 0.71 [12]. OPTION5: ICC 0.67 [13]. A multi-agent assessment of architecture reports matched humans at κ = 0.582 on 10 reports; the data are preliminary [16].

**For the agent.** The links translate into the checks C1–C5 (3.6), but agreement on them has to be measured on one's own records (section 6).

### 3.3. Outcome under slow and censored feedback

**Finding.** Reversal, revert and a finding raised again are biased measures: selective observability, external causes and the reviewer's attitude distort them. A warning does not remove the bias. Random assignment of part of the cases and labeling of the cause help.

**Confidence.** *Confirmed*.

**Evidence.**
- *Selective labels.* The outcome is visible for only some decisions: a defendant's failure to appear is visible only if the defendant was released. A comparison of decision makers through their different strictness requires several decision makers [19].
- *Surrogate.* An intermediate measure is usable only if the effect on it reliably predicts the effect on the true outcome; in practice this "often does not hold". A surrogate is for screening, not for a final conclusion [20].
- *Reversal.* In federal civil appeals, a defendant's loss is reversed in 33 % of cases and a plaintiff's loss in 12 %. Case selection does not explain this; the authors see the cause in the attitude of appellate judges [21]. At the same time, a high reversal rate lowers a judge's chance of promotion (36,000 judge-years) [22].
- *Reverts.* In six projects, 1–5 % of commits are reverted, and the median life of a commit before its revert is 1–35 days. Of 13 causes, some are external (a change of requirements) and cannot be prevented from inside [23]. The coauthors are from the company studied. DORA warns that a metric used as a target invites gaming [24].
- *Hindsight bias.* 95 studies, 252 effects, mean effect 0.39 (95 % CI 0.36–0.42). Manipulations against the bias did not reduce the effect [18]. Replacing a temporary harm with a permanent one lowered the share of "appropriate" ratings by 31 pp; the reverse raised it by 28 pp (112 anesthesiologists) [17].

**For the agent.** The outcome of "keep" is the finding being raised again before a 180-day term. "Reopen" has no observable outcome: the decision is replaced. The agent and the operator can be compared by findings raised again only on a randomly assigned share of the findings. A finding raised again counts against the decision only if its ground had already shifted in the snapshot as of the decision date.

### 3.4. The model as rater

**Finding.** Rubric-based assessment by a model matches experts on some tasks and diverges from them on others. Structure raises consistency but not validity. One run on a borderline case is unreliable.

**Confidence.** *Confirmed* for the spread and the instability; *one source* for the gap between consistency and validity.

**Evidence.**
- The HealthBench rubrics were written by 262 physicians. The judge matched the physicians at macro-F1 0.709; physicians among themselves, by theme, at 0.569–0.730; the judge is in the upper half of physicians in 6 themes of 7. The deviation of the final score over 16 runs is ~0.002, but this is an aggregate over 5,000 dialogues [27]. The publisher builds the models being assessed. 81.8 % of the physicians' disagreement falls on the cases themselves: they diverge on borderline answers [28].
- The best of 13 judges lag behind human agreement and diverge from humans by up to 5 points; percentage agreement hides this [25]. On 20 datasets, 11 models showed "substantial variability" [26].
- Binary questions raised the mean agreement of 12 judges by 0.45 [29]. In a preregistered experiment, revising the disputed items of a rubric raised α between five judges from three vendors by 0.069 (95 % CI 0.046–0.092), while agreement with experts did not move (Δτ = −0.007; −0.037 to 0.021). An attempt to turn subcriteria into deterministic checks never succeeded [30].
- In 50 identical runs, a pairwise verdict changed in 13.6 % of cases; two judges agreed on 76 % (κ = 0.51). For a majority to match the reference with a probability of 95 %, 11 runs are needed, and 15 on hard questions. This is the work of one author, with judges from one vendor [31]. At temperature 0, the scores of five models also fluctuated [32]. One sample from the distribution can mislead [33].
- On 3,400 problems, process reward models find the first erroneous reasoning step worse than model critics do [34].

**For the agent.** A judge's validity is its agreement with the operator on a blind sample, not agreement between runs. Repeated runs are needed on borderline decisions: 11 runs on 150 decisions are 1,650 calls. Agents of one model family do not give an independent check [30][31].

### 3.5. A wrong rule versus a wrong decision

**Finding.** Frequent overrides are a reason to review a rule, but not an argument against it. The argument is the outcome of the overrides: whether they are regularly right. Numerical thresholds exist in practice, but they are designed for thousands of applications.

**Confidence.** *Confirmed* for the principle; *one source* for the thresholds.

**Evidence.**
- SR 11-7: an override of a model's output is a sign that the model does not work as intended. The causes of overrides are analyzed, and their results are tracked. If overrides are many or they consistently improve the result, the model "as a rule" has to be reworked. The review is at least once a year [35].
- Analyzers in code review tolerate up to 10 % "effective false positives", where the developer did nothing. From 10 %, an analyzer goes on probation; above 25 %, it may be disabled at once [36]. In the 2018 version, an analyzer above 10 % is disabled until it is fixed [37]. This is the company's self-description.
- Drug alerts are overridden in 49–96 % of cases, and the override is often justified [38]. Four health systems know no target for the override rate and doubt its validity. They select noisy alerts by the number of firings (more than 100,000 a month). A review of 17 such alerts removed 15 % of the firings, but the override rate barely changed: 94.6 % → 92.9 % [39]. Another program, in two three-month rounds, reviewed 84 of 419 alerts and reduced the firings by 15.43 % [40].
- In five hospitals, 15 types of workaround of a barcode system and 31 causes are described; alerts were overridden for 4.2 % of patients and 10.3 % of medications [41]. Clusters of workarounds point to a flaw of the system, not of the person.
- I did not find a comparison of two rule sets by random assignment of cases (section 6).

**For the agent.** When findings arrive slowly and spread over many areas, a rule accumulates applications slowly. An observed 10 % can be told from 25 % only from ~33 applications (*analyst's calculation*, exact binomial interval). A trigger on the override rate will not fire on most rules; a scheduled review is needed.

### 3.6. A small set of criteria — *my proposal*

It is assembled from the supports in 3.1–3.5; its validity has not been checked.

**At the moment of decision** (a script checks presence, and the agent answers "yes" or "no" [29]):
- C1, information: every anchor resolves in the snapshot as of the decision date (script).
- C2, alternatives: two remedies from the closed list of remedies are named, with the reason for rejecting the second; the agent checks that the reason rests on an anchor [14][15].
- C3, values and reasoning: the team's rule or the source is named with its identifier and version (script).
- C4, commitment: an observable sign of error and a term or an event (script); the agent checks that the sign can be verified without a person [20].
- C5, frame: the agent answers whether the decision itself is affected or only its record.

**Later, by outcome:**
- O1: an internal raising of the finding again within 180 days, where the ground had already shifted in the snapshot. An external one does not count [23].
- O2: an override by the operator on a random sample, with a class of cause: fact, interpretation of the rule, choice of remedy.
- O3: for a rule, the override rate and the share of overrides that were confirmed, on a pool of ~33 applications or more, plus an annual review [35][36].

**Check of the set.** Whether C1–C5 predict the outcomes O1 and O2 better than the completeness of fields is the "process against outcome" experiment of the first-round report.

## 4. Candidate rules

| Mechanism | The rule in one sentence, with numbers | Source | Confidence | What would refute the rule on one's own records |
|--|--|--|--|--|
| The presence of a field is not quality | A script checks C1–C4, but passing is not counted as quality; quality is the agent's binary questions, calibrated on the operator's blind labels. | [5][6][15] | medium | Passing the field check predicts the absence of overrides no worse than the agent's questions |
| Binary questions instead of a scale | The judge answers "yes" or "no" on C2, C4 and C5 instead of giving a score. | [29][30] | medium for consistency, low for validity | Agreement with the operator on binary questions is no higher than on a scale |
| Validity by the operator | A rubric revision is accepted only if, on a blind sample (my number: 30–40 of 150 decisions), agreement with the operator rises, and not only agreement between runs. | [25][26][30] | medium | On every revision, agreement with the operator rises together with agreement between runs |
| Repeats on borderline decisions | A decision on which the judge's runs diverge is run up to 11 times and the majority is taken; for all 150 decisions this is 1,650 calls. | [31][32][33][28] | medium (one author, one vendor) | The verdict on borderline decisions changes no more often than on clear ones |
| Internal and external raising again | A finding raised again within 180 days after "keep" counts against the decision only if the ground had already shifted in the snapshot as of the decision date. | [23][17][18] | medium | External raisings predict an override by the operator as well as internal ones do |
| Selective outcome | The agent and the operator are compared by findings raised again only on a randomly assigned part of the decisions. | [19] | medium for the problem; low for the remedy, *my proposal* | On the random part, the difference is the same as on the whole flow |
| An override depends on the reviewer | The override rate of a single operator is not counted as the agent's error rate without a second rating of part of the decisions. | [21][22] | medium | A second rater on a sample overrides the same decisions with κ ≥ 0.7 |
| A rule is judged by the outcome of overrides | A rule goes to its owner for review when, on a pool of ~33 applications or more, the override rate is ≥ 10 % and most overrides were confirmed. | [35][36][37][39] | medium for the principle, low for the thresholds | Flagged rules turn out right on review as often as unflagged ones |
| Scheduled review of rules | The owner reviews every rule of the agent at least once a year, because on the pair "remedy × area" (1–15 decisions) the threshold will not fire. | [35][39] | medium | Over two annual cycles, the review changed no rule, and the trigger on overrides fired earlier |
| Classes instead of pairs | The outcome is assessed by class: 0 internal raisings again on 75 proposals that were not accepted bound the error rate from above at 4.8 %; on 13 accepted architectural decisions, only at 24.7 % (95 %, exact interval). | analyst's calculation | high (mathematics) | Only an error in the count |
| A proxy does not replace the outcome | The rubric score and agreement with the operator are surrogates; they become gates of autonomy only after they have predicted O1 and O2 on the agent's own record of decisions. | [20] | medium | The rubric score predicts O1 and O2 from the first term without corrections |

## 5. Corrections to the first-round units

Each item names a conclusion of the first-round report or a point of its appraisal, and then says what this unit found.

- **Outcome bias, Caplan 1991.** *Confirmed* [17]. Addition: manipulations against hindsight bias do not reduce it [18], so the outcome is hidden rather than warned about.
- **"Quality apart from the outcome is not proven".** *Confirmed with a correction*. A meta-analysis outside Tetlock's group (9 experiments, 1,080 participants) found no difference between the modes (−0.09; −0.21 to 0.03). Outcome accountability is better on complex tasks (−0.48), and process accountability on simple ones (0.96) [42]. The sign matches Chang, which softens BEN8. A direct replication of the accountability effect on loss aversion failed [43]. This is still a mode of accountability, not a method of assessment: LOG9 stands.
- **"Process at once, outcome later".** *Partly confirmed*: field data link process to outcome [1][2], and the mandatory protocol did not change the outcome [6]. Correction: the assessment of process is a hypothesis, and O1 and O2 test it.
- **"GPT-4 matched humans in more than 80 % of cases, at the human level".** *Corrected*: this happens only on some tasks [27]; in a "clean" setting the best judges lag behind humans [25], and the spread across datasets is large [26].
- **"A wrong rule is visible by a cluster of findings".** *Corrected*: a cluster and the override rate are a reason for review; the outcome of the overrides decides [35], the rate depends on the reviewer [21], and there is no valid target for it [39].
- **"Pre-mortem: the quality of the reasons was not measured".** *Confirmed*, from an excerpt and by one source: the drop in confidence was measured, not calibration [7].
- **"An override on a repeated run".** *Confirmed*: 13.6 % of verdicts change, and temperature 0 gives no stability [31][32].
- **The appraisal's point that the list of remedies was called single-loop although two of its remedies change the norm.** *Supported*: SR 11-7 and the review of analyzers give a "the rule is wrong" channel with the outcome of overrides and a term [35][36].
- **The appraisal's point that "past choices, not values" does not tell a learned order of criteria from a stated one.** *Supported by transfer from another field*: mechanical combination of data is usually no worse than human judgment [8]; a learned order of criteria can become the best candidate.
- **The appraisal's point that the gate "no outcome changes the remedy" sees neither options outside the list nor the value of research for many decisions.** *Supported*: a flaw of a rule is visible only on a pool of applications (3.5), and the value of research is counted over a group of decisions.

## 6. Open questions

1. **Inter-rater agreement on C1–C5.** *Not found*, either for the links of Decision Quality or for the fields of an ADR; I searched by scales of decision quality and by the assessment of ADRs. *Resolved by:* the operator and a second rater (a human or a model of another family) label 30 decisions blind; κ per criterion.
2. **Whether process predicts the outcome on one's own record of decisions.** *Resolved by:* after the first 180-day term, on a class of 75 decisions, a comparison of C1–C5 and the completeness of fields as predictors of O1 and O2.
3. **Experiments between rule sets.** *Not found* within the search budget. *Resolved by:* random assignment of a share of the findings between "the agent decides" and "the operator decides", with a comparison of O1 and O2.
4. **A threshold for a rule at small n.** The thresholds of 10 % and 25 % were taken from thousands of applications [36][37]. *Resolved by:* after a year, a count of how many rules reached ~33 applications and whether the flags matched the owner's conclusion.
5. **MAP and premortem on the outcome.** I did not find randomized trials on strategic decisions [4][7]. *Resolved by:* a review of trials of these techniques that measure the outcome, not confidence.
6. **The instability of one's own judge.** [31] covers one vendor; [32] shows differences between vendors. *Resolved by:* 11 runs of one's own judge on 20 decisions; the share of changed verdicts.

## 7. Sources

1. Lovallo, Sibony. The case for behavioral strategy. McKinsey Quarterly, 2010. https://cdn.docs.univr.it/documenti/OccorrenzaIns/matdid/matdid405226.pdf — opened.
2. Dean, Sharfman. Does decision process matter? AMJ, 1996. https://doi.org/10.2307/256784 — truncated abstract; conclusions from an excerpt.
3. Spetzler, Winter, Meyer. Closing the Decision Quality Gap (after the 2016 book). https://sdg.com/wp-content/uploads/2024/03/Closing-the-Decision-Quality-Gap_gn3.pdf — opened.
4. Kahneman, Lovallo, Sibony. A structured approach to strategic decisions. MIT SMR, 2019. https://ses.library.usyd.edu.au/handle/2123/28501 — from an excerpt.
5. Haynes et al. A surgical safety checklist… NEJM, 2009. https://doi.org/10.1056/NEJMsa0810119 — abstract.
6. Urbach et al. Surgical safety checklists in Ontario. NEJM, 2014. https://doi.org/10.1056/NEJMsa1308261 — abstract.
7. Veinott, Klein, Wiggins. PreMortem technique and plan confidence. ISCRAM, 2010. https://idl.iscram.org/files/veinott/2010/1049_Veinott_etal2010.pdf — from an excerpt.
8. Grove et al. Clinical versus mechanical prediction. Psychol Assess, 2000. https://pubmed.ncbi.nlm.nih.gov/10752360/ — abstract.
9. Sackett et al. Revisiting meta-analytic estimates of validity… JAP, 2022. https://doi.org/10.1037/apl0000994 — abstract.
10. Bruine de Bruin, Parker, Fischhoff. Adult decision-making competence. JPSP, 2007. https://doi.org/10.1037/0022-3514.92.5.938 — abstract.
11. Parker, Bruine de Bruin, Fischhoff. Negative decision outcomes… Front Psychol, 2015. https://doi.org/10.3389/fpsyg.2015.00363 — abstract.
12. Elwyn et al. Developing the OPTION scale. Qual Saf Health Care, 2003. https://doi.org/10.1136/qhc.12.2.93 — abstract.
13. Barr et al. Psychometric properties of Observer OPTION5. Patient Educ Couns, 2015. https://doi.org/10.1016/j.pec.2015.04.010 — abstract.
14. Tang, Tran, Han, van Vliet. Design reasoning improves software design quality. QoSA, 2008. https://doi.org/10.1007/978-3-540-87879-7_2 — from an excerpt.
15. Miccio Palermo, Tommasel, Diaz-Pace. Analyzing architecture decision records. arXiv, 2026. https://arxiv.org/abs/2609.07375 — abstract.
16. Becattini et al. CAPRA. arXiv, 2026. https://arxiv.org/abs/2606.18976 — abstract.
17. Caplan, Posner, Cheney. Effect of outcome on physician judgments… JAMA, 1991. https://pubmed.ncbi.nlm.nih.gov/2008024/ — abstract.
18. Guilbault et al. A meta-analysis of research on hindsight bias. BASP, 2004. https://doi.org/10.1080/01973533.2004.9646399 — abstract.
19. Lakkaraju, Kleinberg, Leskovec, Ludwig. The selective labels problem. KDD, 2017. https://doi.org/10.1145/3097983.3098066 — abstract.
20. Fleming, DeMets. Surrogate end points in clinical trials. Ann Intern Med, 1996. https://doi.org/10.7326/0003-4819-125-7-199610010-00011 — abstract.
21. Clermont, Eisenberg. Plaintiphobia in the appellate courts. U Ill Law Rev, 2002. https://illinoislawreview.org/wp-content/ilr-content/articles/2002/4/Clermont.pdf — opened.
22. Davidson, Lera, Mahari. The determinants of judicial promotion. arXiv, 2026. https://arxiv.org/abs/2604.13473 — abstract.
23. Shimagaki et al. Why are commits being reverted? ICSME, 2016. https://rebels.cs.uwaterloo.ca/papers/icsme2016_shimagaki.pdf — opened.
24. DORA. Software delivery metrics guide, rev. 2026. https://dora.dev/guides/dora-metrics/ — opened.
25. Thakur et al. Judging the judges. arXiv, 2024. https://arxiv.org/abs/2406.12624 — abstract.
26. Bavaresco et al. LLMs instead of human judges? arXiv, 2024. https://arxiv.org/abs/2406.18403 — abstract.
27. Arora et al. HealthBench. arXiv, 2025. https://arxiv.org/abs/2505.08775 — full text.
28. Borgohain, Mariathas. Decomposing physician disagreement… arXiv, 2026. https://arxiv.org/abs/2602.22758 — abstract.
29. Lee et al. CheckEval. arXiv, 2024. https://arxiv.org/abs/2403.18771 — abstract.
30. Han, Kim. Agreement without alignment. arXiv, 2026. https://arxiv.org/abs/2610.13303 — abstract.
31. Yagubyan. The coin flip judge? arXiv, 2026. https://arxiv.org/abs/2606.13685 — abstract.
32. Lau. Same input, different scores. arXiv, 2026. https://arxiv.org/abs/2603.04417 — abstract.
33. Schroeder, Wood-Doughty. Can you trust LLM judgments? arXiv, 2024. https://arxiv.org/abs/2412.12509 — abstract.
34. Zheng et al. ProcessBench. arXiv, 2024. https://arxiv.org/abs/2412.06559 — abstract.
35. US Federal Reserve, OCC. SR 11-7: Supervisory guidance on model risk management, 2011. https://sperorisk.com/files/training/managing_ai_risk/files/sr1107a1.pdf — opened (copy).
36. Sadowski et al. Tricorder. ICSE, 2015. https://research.google.com/pubs/archive/43322.pdf — opened.
37. Sadowski et al. Lessons from building static analysis tools… CACM, 2018. https://cseweb.ucsd.edu/~dstefan/cse227-spring20/papers/sadowski:lessons.pdf — opened (copy).
38. van der Sijs et al. Overriding of drug safety alerts in CPOE. JAMIA, 2006. https://doi.org/10.1197/jamia.M1809 — abstract.
39. McGreevey et al. Reducing alert burden in EHR. Appl Clin Inform, 2020. https://pmc.ncbi.nlm.nih.gov/articles/PMC6938713/ — full text.
40. McCoy et al. The Clickbusters initiative. JAMIA, 2022. https://doi.org/10.1093/jamia/ocac027 — abstract.
41. Koppel et al. Workarounds to barcode medication administration… JAMIA, 2008. https://doi.org/10.1197/jamia.M2616 — abstract.
42. Sharon, Drach-Zahavy, Srulovici. Outcome vs. process accountability-focus… Front Psychol, 2022. https://doi.org/10.3389/fpsyg.2022.795117 — abstract.
43. Rollwage, Häusser, Schulz-Hardt. Does holding decision-makers accountable… QJEP, 2025. https://doi.org/10.1177/17470218251369493 — abstract.

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
