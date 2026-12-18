# The measure of correctness: decision quality, outcome and a wrong rule

This unit studies how to judge whether a decision was correct when its outcome is known, how to separate the quality of a decision from its outcome, and how to tell that a rule itself is wrong. Research date: December 2026. Numbers in square brackets point to the entries of section 7.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

Knowledge of the outcome distorts the judgment of a decision. Among anesthesiologists, the share of "care was appropriate" ratings fell by 31 percentage points when the same case ended in a severe outcome. So an agent's decision is checked against a snapshot taken at the time of the decision and against an expectation recorded before the outcome. But the principle "judge the process, not the outcome" is itself not proven. In a ten-month forecasting tournament (about 1,850 participants), accountability for the outcome outperformed accountability for the process, and process accountability pushed toward accepted practice, that is, toward repeating a wrong rule. The rationale an LLM agent writes is an unreliable record of the reason for its choice (models named the hint they had used in 25–39 % of cases), so reversing a decision rests on the stored inputs and on a rerun. A wrong rule shows as a cluster of findings, workarounds and rollbacks around one rule, not as one finding. The closed list of remedies is single-loop correction. Without a special-cause filter, the remedies "correct the record" and "add a condition" reproduce the normalization of deviance and Deming's "tampering".

## 2. How the evidence is labeled

- **Confirmed**: the claim is supported by more than one source; the label may name in parentheses the sources or outlets that support it.
- **One source**: a single source supports the claim; **one author** means a single author supports it.
- **From a secondary account**: the analyst saw the claim only as retold by another source, not in the original.
- **Common opinion**: practical sources agree on the claim without citing a test.
- **My proposal**: a rule or method the analyst proposes; no source tested it.
- **My conclusion**: an inference the analyst draws from the cited sources.
- **Transfer from another field**: a result from another field applied by analogy; **analogy** in the table of section 4 means the same.
- **High**, **medium**, **low**: the analyst's confidence in a candidate rule in section 4.
- A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### 3.1. What to record at the moment of decision and when to check it against the outcome

**Finding.** Quality can be separated from outcome only by a record made before the outcome: what was known, which options were considered, which assumptions the choice rests on, and which sign by which date will show an error. The outcome is informative but noisy.

**Evidence.**

- Outcome bias in judging replicates. In five experiments, subjects rated the thinking higher when the outcome was favorable, although they believed that the outcome should not matter ([1]). A preregistered replication with N = 692 confirmed the effect ([2]). Baron and Hershey also note a legitimate indirect role of the outcome: it tells about probabilities that the decision maker could have known ([1]). *Confirmed.*
- Duke's form of an expectation recorded in advance is kill criteria as "states and dates": "if by (date) I have (not) reached (state), I quit". The criteria are revisited at scheduled reviews ([7]). Duke proposes to derive them through a pre-mortem ([8]). *One author; no empirical test.*
- Pre-mortem: Mitchell, Russo and Pennington (1989) showed that imagining the outcome as already happened increases the number of reasons named by about 30 %, but they did not measure the quality of the reasons. Klein (2007) retold this as a gain in the ability to "correctly identify" reasons ([9], [10]). *Confirmed by two secondary sources; the academic base is thin.*
- Reference class forecasting places a decision in the distribution of outcomes of similar cases, and it entered British norms as optimism uplifts ([11]). A 2025 review states that the method rests on a limited set of laboratory experiments ([12]). I did not find figures for its gain in accuracy.
- An early sign in place of a late outcome is the architectural fitness function, "an objective integrity assessment of some architectural characteristic", triggered or continual ([13]). For clinical guidelines, the lifetime was measured: half of 17 AHRQ guidelines were outdated after 5.8 years (95 % CI 5.0–6.6), and 90 % remained valid only up to 3.6 years; the authors conclude that guidelines should be reassessed every 3 years ([14]). *Confirmed (JAMA, RAND, PubMed).*

**Against.** I did not find trials of a decision journal: practical sources praise it without citing trials. *Common opinion.*

**For the agent.** At the level of one run, "quality" is measurable only as checkability: complete inputs, explicit assumptions, a recorded sign of error and a date. Whether the remedy was correct shows later. There is no reference standard, and not only because of delay and luck: the outcome is informative only over a sample of decisions, not over one decision. Decisions whose outcome comes after months need an early sign (a fitness function or a "state and date") and a scheduled review. If the expectation is recorded as a probability, a sampled review compares it with the outcome by the Brier score (*my proposal*).

### 3.2. Blindness to the outcome and retrospective review

**Finding.** Hiding the outcome from the reviewer is justified. The literature proposes it for a part of the cases, not for the whole review.

**Evidence.**

- 112 anesthesiologists rated 21 cases in pairs that differed only in the severity of the outcome. An inverse relation between rating and severity was found in 15 pairs of 21. The share of "appropriate" ratings fell by 31 percentage points when a temporary outcome was replaced by a permanent one, and rose by 28 percentage points with the reverse replacement ([3]). *Confirmed (JAMA, PubMed, AHRQ PSNet).*
- Retrospective methods (M&M conferences, review of lawsuits, error reporting systems) are especially vulnerable to hindsight bias ([4]). A 2024 randomized crossover study found an odds ratio of 2.82 (95 % CI 1.35–5.90) in favor of the diagnosis that was "obvious in hindsight" ([6]). *One source for the number.*
- The proposed remedy is to hide the outcome at random for a chosen part of the cases in clinical peer review. It rests on the techniques of Slovic and Fischhoff: withhold the outcome until the reviewer has given a forecast, and ask for reasons for each possible outcome ([5]). *One source; effectiveness not measured.*
- Backtesting on an LLM carries look-ahead bias: the model "knows" the future from its training data. Gao et al. estimate the probability that a prompt was in the training corpus and use it to test forecasts on news and reports ([39]). I saw reports that most of the alpha of LLM strategies disappears after controlling for look-ahead only in secondary accounts. *One source.*

**For the agent.** A rerun of an old finding must see only the snapshot of the code and records as of the date of the decision (point-in-time). Otherwise the judge knows how things ended: the same look-ahead, only through the context instead of the weights (*my conclusion*).

### 3.3. Does the rationale reflect the true reason for the choice

**Finding.** No, not reliably. A test by removing one argument is measurable and is already used in research.

**Evidence.**

- Turpin et al. (2023): features of the input ("the answer is always (A)" in the examples, a suggested answer) shifted the answer, while the explanation did not mention them and rationalized the wrong answer ([15]).
- Lanham et al. (2023) intervened in the chain of reasoning: they truncated it, inserted an error, paraphrased it. The dependence of the answer on the reasoning varied strongly across tasks, and larger models reasoned less "faithfully" on most tasks ([16]).
- Chen et al. (2025): Claude 3.7 Sonnet named the hint it had used in 25 % of cases, DeepSeek R1 in 39 %; for hints about unacceptable behavior, 20 % and 29 %. Unfaithful reasoning was longer than faithful reasoning (2,064 against 1,439 tokens) ([17]). *Confirmed (three independent works).*

**Against.** There is a 2025 work that argues that reasoning can be faithful even without mentioning the hint (arXiv 2512.23032). I saw only its title.

**For the agent.** The test "remove one argument: does the remedy change?" is Lanham's method, and it can be run on a sample. But the assumption "an outsider will read the trace, check it and reverse the decision" cannot rest on reading the rationale. Reversibility rests on the stored inputs, the versions of the model, the prompt and the criteria, and on the possibility of a rerun.

### 3.4. Competing criteria, drift of criteria, judges and the reference standard

**Finding.** The choice of an axiom when goals conflict and the ranking of kinds of evidence are decisions too, and they must be recorded. Neither agreement among judges nor passing a question to a person is a reference standard of correctness.

**Evidence.**

- Robustness has several incompatible definitions: Wald's maximin (the best worst case), Savage's minimax regret, and satisficing a threshold in as many scenarios as possible. Maximin is often too conservative ([18]). An agent that "checks correctness" silently picks one of them. *Confirmed.*
- Criteria drift: 9 experts refined their criteria while grading LLM outputs. The authors conclude that criteria cannot be fully specified before grading, and that a change of model causes new drift ([19]). *One source (UIST 2024).*
- An LLM judge (GPT-4) agreed with humans in more than 80 % of cases, at the level of agreement among humans. Biases toward the first position and toward the longer answer were found; the remedy is to swap the order and compare the verdicts ([20]). *One source.*
- Humans are noisy. In a noise audit at an insurance company, 48 underwriters rated the same cases: the median difference was 55 %, where management expected 10 % ([21]). A meta-analysis (Grove et al., 2000) found mechanical prediction on average about 10 % more accurate than clinical prediction; it was substantially better in 33–47 % of the studies ([22]). *The noise figures come from one book in several secondary accounts; the meta-analysis is confirmed.*
- The GRADE Evidence-to-Decision frameworks make the step from evidence to a recommendation systematic and transparent, and they rest on the GRADE approach to the strength of recommendations ([23]). There, the order of kinds of evidence is set by a methodological group, not by outcomes (*my conclusion; I did not check the set of criteria*).

**For the agent.** A decision stores the version of its criteria. A change of version starts a sampled recheck of past decisions without a person taking part. The claim "passing to a person is better" rests on nothing until the person and the agent are evaluated on the same sample.

### 3.5. Has the principle "quality apart from outcome" itself been tested

**Finding.** No. The data are mixed, and in a changing environment they favor keeping the judgment by outcome.

**Evidence.**

- Siegel-Jacobs and Yates (1996): participants accountable for the process judged more consistently and were better calibrated (from secondary accounts [24], [25]). But in de Langhe et al. (2011), this advantage did not carry over to complex configural tasks ([25]), and a later work found no effect of justifying the process on accuracy ([41]).
- Chang, Atanasov, Patil, Mellers and Tetlock (2017): about 1,850 participants, 10 months, 137 geopolitical questions. Brier score of the aggregate forecast: no accountability 0.41, outcome accountability 0.28, hybrid 0.30, process accountability 0.33. The advantage of outcome over process grew with time; the hybrid was not less accurate than outcome accountability. Process accountability pushes toward "conformity with standard practice", while outcome accountability allows trial and error. The process standard there was itself built on training that "had worked repeatedly in this environment", that is, it was derived from outcomes ([26]). *One study; strong design.*
- A structured technique does not guarantee quality. 50 analysts trained in the analysis of competing hypotheses (ACH) did not pick the correct hypothesis more often than untrained analysts, did not perform all the steps, and the inconsistency of their judgments may even have grown ([27]). *One source with a reference to one more.*

**For the agent.** The principle becomes a shield if the judgment of the process replaces the judgment of the outcome. The protection is a hybrid: both judgments are stored, and a series of bad outcomes under one rule triggers a review of that rule, even when every process was "correct".

### 3.6. Signals of a wrong rule and how many examples are needed

**Finding.** The cheapest signal is to group findings, workarounds and rollbacks by rule, not by task. One finding is almost always noise.

**Evidence.**

- Tucker and Edmondson observed 26 nurses in 9 hospitals for 239 hours and recorded 194 failures. In 93 % of cases, the nurse worked around the problem without reporting it or removing its cause ("first-order problem solving"), so the system did not learn ([28]). *Confirmed (HBS, Harvard Gazette).*
- With zero events in n observations, the upper 95 % bound of the probability of the event is about 3/n ([29]). 30 applications of a rule without a rollback still leave up to 10 % of rollbacks possible. The treatment threshold of Pauker and Kassirer is derived from the benefit and harm of the intervention ([30]), so a reversible remedy needs less evidence than an irreversible one (*transfer from another field; my proposal*).
- For Lewis, a convention is an arbitrary self-perpetuating solution to a recurring coordination problem ([31]). For such records, the question "is it correct" narrows to uniformity and the cost of switching. The SEP lists objections: not every rule solves a coordination problem ([31]). *Confirmed as a definition; the share of conventions among the decisions in a record of decisions is not measured.*
- Violator or new precedent: Vaughan describes the error in the other direction, where a deviation without consequences gradually becomes the norm ([33]). I did not find direct data on the rate of rollbacks of fixes made on behalf of one rule as an early sign.

### 3.7. Drift of the body of rules, precedent and the double loop

**Finding.** Mechanisms for revising rules exist in law ([36]) and medicine ([14]). Only the status "superseded" has carried over into the records of engineering decisions.

**Evidence.**

- Deming's funnel: if the funnel is moved by the size of the last deviation (rule 2), the variance of a stable process doubles. If one aims where the last marble fell (rule 4), the process turns into a random walk ([32]). *Confirmed.*
- Vaughan: seal erosion that again and again led to no consequences was redefined as "acceptable risk"; an early decision to accept the risk became a precedent ([33]). *Confirmed (MIT review, Columbia Magazine).*
- Argyris: double-loop learning changes the governing variables (values, norms, goals), not only the actions ([34]). "Skilled incompetence" is practiced behavior that produces an unintended result and makes a contradiction undiscussable ([35]).
- Law: in Janus v. AFSCME (2018), a precedent was overruled on the factors of the quality of its reasoning, its workability, its consistency with related decisions, later developments and reliance on the precedent. The dissent held reliance on the precedent to be the decisive factor ([36]). *Confirmed (Justia, CRS).*
- Nygard's ADR: a reversed decision is kept with the status "superseded" ([37]). The format has no factors for reversal and no scheduled reassessment (*my conclusion; I saw the original through secondary accounts*).
- Before removing a fence, one must know why it was put up ([38]). The reversal test: whoever objects to a change of a parameter must explain why the opposite change is also bad; otherwise status quo bias is suspected ([40]).

**For the agent.** An agent that sees one finding does not notice drift: the consistency of the record of decisions (the links between records, cases and code) is checked by a separate scheduled run. Precedents of "keep" teach the agent to repeat the rule, so an argument against a precedent is heard by the Janus factors. The right to say "the rule is wrong" stays with the operator who owns the area; the agent only proposes.

## 4. Candidate rules

| Mechanism | The rule in one sentence | Source | Confidence | What would refute the rule |
|---|---|---|---|---|
| Recorded expectation | A decision stores an observable sign of error and a date ("state and date"), recorded before the outcome. | [1], [7], [5] | medium | Reviews against a recorded expectation find no more errors than reviews without one. |
| Blind sample | A part of the reviews runs without showing the outcome to the reviewer. | [3], [4], [5] | high for the bias, medium for the remedy | Ratings of blind and non-blind reviewers coincide. |
| Point-in-time rerun | A rerun sees only the snapshot of the code and records as of the date of the decision. | [39], [3] | medium | Verdicts with the full and with the dated context coincide on a sample. |
| Inputs instead of the rationale | A reversal rests on the stored inputs and a rerun, not on the text of the rationale. | [15], [16], [17] | high | Removing an argument that is absent from the rationale never changes the remedy. |
| Ablation of an argument | On a sample, one argument is removed to see whether the remedy changes. | [16] | medium | Sensitivity to ablation is not related to later rollbacks. |
| Hybrid judgment | Each decision gets a judgment of its process at once and a judgment of its outcome later; neither replaces the other. | [26], [24], [25] | medium | The judgment of the process alone predicts rollbacks no worse than the hybrid. |
| Count by rule | Findings, workarounds and rollbacks are counted by rule; a cluster opens a review, not one finding. | [28], [34] | medium | Rules with a large cluster are not reviewed more often than others. |
| Special-cause filter | A rule changes only on a signal beyond ordinary noise; there is no adjustment for each finding. | [32] | medium (analogy) | Adjustments for each finding do not increase the number of later findings. |
| Check of "correct the record" | The remedy "correct the record" to match a later decision requires showing that the later decision was made deliberately. | [33], [32] | low (*my proposal*) | Corrections without such a check do not lead to growth of deviations. |
| Factors for reversal | An argument against a precedent is judged by the quality of its reasoning, workability, consistency, new facts and the cost of switching. | [36] | medium | Decisions made by the factors are rolled back more often than decisions made without them. |
| Fence and reversal | Relaxing a rule requires naming the reason it was introduced and an answer to the reversal test. | [38], [40] | low | Such requirements do not change the outcomes of reviews. |
| Scheduled reassessment | Each record is reviewed by a date, regardless of signals. | [14] | medium (the period for code is unknown) | Scheduled reviews find no outdated records. |
| Threshold by the cost of error | The required strength of evidence grows with the irreversibility of the remedy. | [30], [29] | medium | Under a common threshold, irreversible remedies are rolled back no more often than reversible ones. |
| Version of the criteria | A decision stores the version of its criteria; a change of version starts a sampled recheck. | [19] | medium | A recheck after a change of version does not change verdicts. |
| Double-loop channel | The question "the rule is wrong" goes to the operator as a separate question to the person, outside the closed list of remedies. | [34], [35], [28] | medium | Such questions do not lead to changes of rules. |
| Order swap for the judge | A pairwise comparison by a judge is repeated in the reverse order. | [20] | high | Verdicts do not depend on the order. |
| Common reference standard | "Pass to the person" counts as an improvement only after the person and the agent are evaluated on the same blind sample. | [21], [22] | medium | On a blind sample, the person is markedly more accurate than the agent in every repetition; then the rule only delays passing the question on. |

## 5. Risks for an agent that decides on its own

1. **"Correct the record to match a later decision or the released work"** is rule 4 of Deming's funnel: aiming where the last marble fell, that is, a random walk ([32]). By Vaughan, it automates the normalization of deviance ([33]). Without a check that the later decision was made deliberately, the remedy legitimizes drift.
2. **"Add a review condition" for each finding** is rule 2: reacting to ordinary noise as to a special cause doubles the spread ([32]).
3. **"Keep with a reason" on the strength of earlier decisions in the record of decisions**: process accountability pulls toward accepted practice ([26]), a choice repeated without consequences becomes the norm ([33]), and precedents entrench a wrong rule.
4. **The closed list of remedies is single-loop** ([34]). It has no remedy "the rule is wrong", and "pass to the person" does not distinguish a question about an action from a question about a governing variable.
5. **The trace as a ground for reversal**: an LLM's rationale is an unreliable report of the reason ([15], [17]). If the reviewer who reverses a decision reads the rationale, the reviewer checks plausibility, not the reason.
6. **The stated order of criteria, learned from collisions,** is derived from past choices recorded in the record of decisions. So it inherits their errors and drifts as the criteria change ([19]).
7. **"Irreversible and disputed goes to the person"** without measurement: humans are noisier than expected ([21]), and mechanical prediction is not worse than clinical prediction ([22]). Passing the question on may only shift the responsibility.
8. **Agreement among judges as evidence**: an LLM's 80 % agreement with humans is the level of agreement among humans, not the level of correctness ([20]). A structured method does not raise accuracy by itself ([27]).

## 6. Open questions

1. Does a decision journal improve calibration or learning? I searched for trials of a journal and of recorded forecasts; I found only laboratory data on hindsight bias and practical advice.
2. What is the rate of rollbacks of fixes made on behalf of one rule as an early sign of a wrong rule? I did not find direct studies.
3. How do authority and responsibility change when the agent itself proposes to declare a rule wrong? I searched the literature on accountability; there are no direct data.
4. What share of the decisions in a record of decisions are coordination conventions? I did not find measurements.
5. What is the lifetime of an engineering decision, by analogy with the 5.8 years for guidelines? I did not find data for code.
6. Does hiding the outcome at random in clinical peer review lead to fewer review errors? A proposal exists ([5]); I did not find results of its adoption.

## 7. Sources

1. Baron J., Hershey J. C. Outcome bias in decision evaluation. 1988. https://www.sas.upenn.edu/~baron/papers/outcomebias.pdf
2. Outcomes Affect Evaluations of Decision Quality: Replication of Baron and Hershey's Experiment 1. IRSP. Year not checked. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12372742/
3. Caplan R. A., Posner K. L., Cheney F. W. Effect of Outcome on Physician Judgments of Appropriateness of Care. 1991. https://pubmed.ncbi.nlm.nih.gov/2008024/
4. Henriksen K., Kaplan H. Hindsight bias, outcome knowledge and adaptive learning. 2003. https://europepmc.org/backend/ptpmcrender.fcgi?accid=PMC1765779&blobtype=pdf
5. Clinical peer review; a mandatory process with potential inherent bias in desperate need of reform. 2021. https://www.tandfonline.com/doi/full/10.1080/20009666.2021.1965704
6. The impact of hindsight bias on the diagnosis of perioperative events by anesthesia providers. 2024. https://www.sciencedirect.com/science/article/abs/pii/S0952818024001788
7. Duke A. Quit (quotes). 2022. https://www.goodreads.com/author/quotes/312231.Annie_Duke?page=3
8. Duke A. A framework for making better decisions. Year not checked. https://www.lennysnewsletter.com/p/making-better-decisions-annie-duke
9. Collins J. The premortem. Year not checked. https://corporate.jasoncollins.blog/premortem
10. Pre-mortem Exercise: Gary Klein's Method and Its Origins. Year not checked. https://frameworklist.com/frameworks/premortem
11. Flyvbjerg B. Curbing Optimism Bias and Strategic Misrepresentation in Planning. 2008. https://www.researchgate.net/publication/233258056
12. Reference class forecasting: promises, problems, and a research agenda moving forward. 2025. https://www.tandfonline.com/doi/full/10.1080/09537287.2025.2578708
13. Ford N., Parsons R., Kua P. Building Evolutionary Architectures, ch. 2. 2017. https://www.oreilly.com/library/view/building-evolutionary-architectures/9781491986356/ch02.html
14. Shekelle P. G. et al. Validity of the AHRQ Clinical Practice Guidelines: How Quickly Do Guidelines Become Outdated? 2001. https://pubmed.ncbi.nlm.nih.gov/11572738/
15. Turpin M. et al. Language Models Don't Always Say What They Think. 2023. https://arxiv.org/abs/2305.04388
16. Lanham T. et al. Measuring Faithfulness in Chain-of-Thought Reasoning. 2023. https://arxiv.org/abs/2307.13702
17. Chen Y. et al. Reasoning Models Don't Always Say What They Think. 2025. https://arxiv.org/abs/2505.05410
18. Lempert R. Robust Decision Making. 2019. https://link.springer.com/chapter/10.1007/978-3-030-05252-2_2
19. Shankar S. et al. Who Validates the Validators? 2024. https://arxiv.org/abs/2404.12272
20. Zheng L. et al. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. 2023. https://arxiv.org/abs/2306.05685
21. Kahneman D., Sibony O., Sunstein C. Noise (secondary account). 2021. https://www.strategy-business.com/article/How-noisy-is-your-company
22. Grove W. M. et al. Clinical versus mechanical prediction: A meta-analysis. 2000. https://experts.umn.edu/en/publications/clinical-versus-mechanical-prediction-a-meta-analysis/
23. Alonso-Coello P. et al. GRADE Evidence to Decision frameworks. 1: Introduction. 2016. https://pubmed.ncbi.nlm.nih.gov/27353417/
24. Hall A. T. et al. An accountability account. 2015. https://www.cebma.org/assets/Uploads/Hall-2015.pdf
25. de Langhe B. et al. The effects of process and outcome accountability on judgment process and performance. 2011. https://ideas.repec.org/a/eee/jobhdp/v115y2011i2p238-252.html
26. Chang W., Atanasov P., Patil S., Mellers B., Tetlock P. Accountability and adaptive performance under uncertainty. 2017. https://jbaron.org/journal/17/17630/jdm17630.html
27. Dhami M. K., Belton I. K., Mandel D. R. The "analysis of competing hypotheses" in intelligence analysis. 2019. https://onlinelibrary.wiley.com/doi/10.1002/acp.3550
28. Tucker A. L., Edmondson A. C. Why Hospitals Don't Learn from Failures. 2003. https://www.hbs.edu/ris/Publication%20Files/03-059_12b5444c-de66-4935-a12d-9a9b3688f62d.pdf
29. Hanley J. A., Lippman-Hand A. If nothing goes wrong, is everything all right? 1983. https://jhanley.biostat.mcgill.ca/c607/ch08/zero_numerator.pdf
30. Pauker S. G., Kassirer J. P. The Threshold Approach to Clinical Decision Making. 1980. https://www.nejm.org/doi/abs/10.1056/NEJM198005153022003
31. Stanford Encyclopedia of Philosophy. Convention (on Lewis D., 1969). https://plato.stanford.edu/entries/convention/
32. SPC for Excel. Over-controlling a Process: The Funnel Experiment (after Deming W. E., 1986). https://www.spcforexcel.com/knowledge/variation/overcontrolling-process-funnel-experiment/
33. MIT ESD. Review of Vaughan D. The Challenger Launch Decision (1996). https://web.mit.edu/esd.83/www/notebook/The%20Challenger%20Launch%20Decision_1.pdf
34. Argyris C. Double Loop Learning in Organizations. 1977. https://hbr.org/1977/09/double-loop-learning-in-organizations
35. Argyris C. Skilled Incompetence. 1986. https://hbr.org/1986/09/skilled-incompetence
36. Supreme Court of the United States. Janus v. AFSCME. 2018. https://supreme.justia.com/cases/federal/us/585/16-1466/
37. Nygard M. Documenting Architecture Decisions. 2011. https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions
38. Chesterton G. K. The Thing (quote). 1929. https://billmuehlenberg.com/2022/12/01/on-chestertons-fence/
39. Gao et al. A Test of Lookahead Bias in LLM Forecasts. 2025. https://arxiv.org/abs/2512.23847
40. Bostrom N., Ord T. The Reversal Test: Eliminating Status Quo Bias in Applied Ethics. 2006. https://nickbostrom.com/ethics/statusquo.pdf
41. Justifying the judgment process affects neither judgment accuracy, nor strategy use. Year not checked. https://journal.sjdm.org/17/17411/jdm17411.html

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
