# Methods of choice: normative, descriptive and multi-criteria

This unit studies methods of choice: mechanical rules against expert judgment, decision analysis and MCDA, lexicographic rules and take-the-best, how an order of criteria is elicited and learned, and how organizations run their decision processes. Research date: December 2026. The numbers in square brackets point to the entries of section 7.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

No method of choice wins everywhere: the accuracy of a rule depends on whether its design matches the structure of the environment; the school of ecological rationality and its opponents came to this independently [1][4][12]. A strict order of criteria ("the first criterion that differs decides") is a lexicographic rule. It coincides exactly with a weighted model when the weights are noncompensatory; in 51 data sets it gave a median of 96–100 % of the accuracy of the linear rule, but in some data sets about half [2][3]. An order can be learned from collisions between criteria, but under noise the task is NP-complete, a bet on a single order with few observations gives a bad worst case, and choice looks more lexicographic than the values behind it [23][25][26]. In organizations the data support features of the process (a search for alternatives, the participation of those affected, an answer to every objection) rather than specific structures such as the advice process, consent or disagree and commit [36][37][39][42]. Frameworks of "which method for which task" (Cynefin, one-way and two-way doors) are practical heuristics without validation studies [31][32].

## 2. How the evidence is labeled

- **confirmed**: several independent sources, or a meta-analysis or a theorem, support the statement.
- **one source**: a single source supports the statement; "one primary source" means one original study, and "one source, with a correction" means one source whose figures a later reanalysis corrected.
- **common opinion**: a widely held practitioner view without validation studies behind it.
- **not established**: the sources found do not settle the effect either way.
- **mathematics**: the statement follows from a formula, not from data.
- **analyst's calculation**: a figure the analyst computed from a formula in a source.
- **synthetic data**: the result comes from generated data, not from observed decisions.
- **high / medium / low**: the confidence the analyst gives a candidate rule in section 4.

A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### 3.1. Mechanical rules, decision analysis, MCDA and expert intuition

**Finding.** A mechanical rule, even with crude weights, is almost never worse than an expert's holistic judgment. Decision analysis and MCDA make a choice transparent, but their contribution to the outcome is barely measured and depends on how the weights are elicited. Recognition-primed decision making (RPD) can be trusted only in an environment with regularities and fast feedback.

**Evidence.**
- A meta-analysis of 136 studies: mechanical prediction is on average about 10 % more accurate than clinical prediction. It is substantially better in 33–47 % of the studies, clinical prediction is clearly better in 8 studies (6 %), and the rest show parity [6]. Even "improper" linear models with intuitive or equal weights outperform intuition when they predict a numerical criterion [5].
- In 20 environments of Czerlinski, Gigerenzer and Goldstein (1999), regression fitted the data better, while take-the-best and tallying predicted better under cross-validation. Take-the-best looked at 2.4 cues on average, regression at 7.7 [1]. The cause is variance: a model with many parameters is sensitive to the particular sample [1][9].
- Five weighting methods (AHP, direct, SMART, swing, tradeoff) gave the same people different weights. Each method pushes toward a limited set of numbers, and the spread depends on the number of attributes [14]. Adding an alternative, even a copy of an existing one, changes the ranks in AHP (Belton and Gear, 1983); such a reversal is confirmed for ELECTRE, TOPSIS and PROMETHEE as well [15].
- The contribution of decision analysis at Kodak over 1990–1999 was estimated at about 1 billion dollars [17]. A reanalysis of the same data showed the "optimizer's curse": the value of the alternative rated best is overstated, in one project 38.8 million instead of 46.2 [18]. Clemen (2008) separates strong effectiveness (the outcome is traced) from weak effectiveness and calls for measuring it [16]. A review of MCDA in healthcare found only one-off exercises [19]. In a review of 71 studies of MCDA in emergencies, 47 % of the studies reported a benefit, and these are self-reports [20].
- Satisficing (Simon, 1955) is a search up to the first good-enough option [51]. I did not find measurements of the outcome of "good enough" against "the best".
- RPD: among 26 fireground commanders at 156 decision points (32 incidents), more than 80 % of the decisions were recognition of the situation as typical and action by a prototype; a simultaneous comparison of options was about 12 % [10]. Kahneman and Klein (2009): intuition can be trusted only if the environment is valid enough and can be learned through long practice with fast, clear feedback. Subjective confidence is an unreliable sign of accuracy [11]. Hammond et al. (1987), 21 engineers and 40 highways: accuracy depended on the match between the type of task and the type of cognition, and intuitive judgment was often more accurate than analytical judgment [12].
- Noise: two underwriters on the same case differed by a median of 55 %, while executives expected about 10 % [13].
- Frameworks. Cynefin appeared in HBR (2007) as a practitioner article. In two searches I did not find either a test of its validity or a measure of how far people agree when they assign a task to a domain; a clinical paper of 2021 warns that the domains are not "watertight" [31]. The split into irreversible decisions (Type 1: slowly, with consultation) and reversible ones (Type 2: quickly, by single people or small groups) comes from Bezos's letter for 2015. The same letter warns that large organizations apply the heavy process to almost everything [32]. The Vroom–Yetton–Jago model chooses the degree of participation by features of the task. Decisions that agree with it succeed about twice as often: 62 % against 37 % [34], a median of 67 % against 33 % over four studies [35]. In the laboratory study of Field (1982), 51 of 105 against 31 of 87 [34].

**Against.** The conclusion of Dawes applies to the prediction of a numerical criterion [5]. The validity of Vroom–Jago rests mainly on the subordinates' acceptance of the decision; its link with quality is weaker; the data are mainly the managers' own recollections [35].

**Confidence.** Mechanical rule against holistic judgment, and the match of a rule with its environment: confirmed [1][4][5][6][12]. The value of decision analysis: one source, with a correction [17][18]. Cynefin and Type 1/Type 2: common opinion. Vroom–Jago: confirmed, but mainly by the authors of the model.

**For the agent.** This supports the rule "formal checks go to scripts". It also speaks against trusting the confidence of an LLM judge: the outcome of the grounds under check becomes visible late, so the Kahneman–Klein conditions are not met. A check of the outcome in the record of decisions is the only feedback channel, and a noise audit measures the judge's agreement with itself [13].

### 3.2. Lexicographic rules and take-the-best

**Finding.** A strict order equals a weighted model when each weight is greater than the sum of all the weights after it, and is close to it when dominance is frequent in the data. It loses where a small advantage on the main criterion should yield to a large advantage on the secondary ones.

**Evidence.**
- The theorem of Martignon and Hoffrage (2002): if binary cues have weights w_j > Σ_{k>j} w_k, take-the-best decides the same way as a linear model. In compensatory environments the advantage is with linear models [2].
- Şimşek (2013), 51 data sets. Strictly noncompensatory weights held in 17 % of the models on average (binary data). But in a median of 96 % of pairs in the binary data sets, and 85 % in the numerical ones, the first discriminating cue decided the same way as the linear rule. The median accuracy of the lexicographic rule was 100 % and 96 % of the linear rule's, the minimum 78.9 % and 51.4 % [3]. The order of the cues was taken from the linear rule, so this is an upper bound for a heuristic with an order of its own [3].
- Take-the-best wins on small samples: against CART, C4.5 and nearest neighbor it was more accurate with a training share of up to 40 %. A variant with an order that depends on the context (conditional validity) fell to the level of the complex algorithms [1].
- People do not always apply take-the-best. In Bröder (210 participants), up to 28 % and 53 % of the participants in different experiments were classed as its users, and the cost of information was what made them switch to it [7]. In Newell et al., with a criterion of 10 % errors, about 30 % [8].
- A lexicographic semiorder counts a difference only if it exceeds a threshold, and so it predicts cycles [28]. In a replication only 3 % of the participants were intransitive [29].

**Against.** Hogarth and Karelaia showed analytically and by meta-analysis that the gain of a heuristic depends on the environment; Karelaia's hedging rule worked no worse than take-the-best in several environments [4].

**Confidence.** The theorem: confirmed. How common noncompensation is: one primary source [3]. The advantage on small samples: confirmed [1][9], though mainly by one group.

**For the agent.** This supports a strict order by default where collisions are noncompensatory, with hard constraints as the first tier. But without a threshold a tiny advantage on the main criterion beats any harm on the rest, and a threshold opens the way to cycles. An order for each stage and domain is conditional validity, which cost accuracy on small samples [1].

### 3.3. Eliciting the order, the number of observations, reversals

**Finding.** Stated weights, weights inferred from choices and the weights of different methods differ systematically. An order can be learned from pairs, but a single consistent order learned from a small sample gives a bad worst case. I did not find a field-specific number of collisions after which a pair is reliable; general statistics give the bound 3/n.

**Evidence.**
- Stated weights reproduce judgments worse than statistical ones. People name more cues than regression finds and give a flatter distribution of weights [21][22].
- The prominence effect: in choice the main attribute weighs more than in matching; "choice is more lexicographic than matching" [23]. With four attributes instead of two the effect reverses [24].
- Finding the best order of cues is an NP-complete problem. A greedy algorithm finds an order consistent with all observations if one exists; under noise, finding an order with a bounded number of violations is NP-complete as well [25][26].
- Yaman et al. (2008): a greedy single order after 2 observations guessed about 30 % of pairs in the worst case. A vote of all consistent orders is clearly better and reaches about 0.9 by 12–14 observations with 15 variables. Splitting 9 variables into three tiers cuts the number of orders from 905,970 to 646 [26]. According to Dombi et al., if pairs differ in exactly two variables, O(n²) observations are enough [26].
- Conditional importance is learnable greedily for several classes of models; for some classes the task is NP-complete [27].
- The rule of three: after n observations without an event, the 95 % upper bound of its probability is 1−0.05^(1/n) ≈ 3/n; the approximation holds from n≈30 [30]. My calculation by the formula (analyst's calculation): with no reversal after 5 consistent collisions the bound is 45 %, after 10 it is 26 %, after 30 it is 9.5 %.

**Against.** Part of the "poor self-insight" is an artifact of low power: a simulated judge with a known policy showed the same "deficit" [21].

**Confidence.** The gap between stated and observed weights, and the difficulty of learning: confirmed [21]–[27]. The curves of Yaman: one source, synthetic data. The bound 3/n: mathematics.

**For the agent.** This supports storing the order as a partial one, with voting and with tiers made of hard constraints. Against it: an order learned from collisions describes the operator's choices, and the prominence effect makes it more lexicographic than the actual readiness to trade off. When the order is split by stage and domain, a pair of criteria in one cell gets only a few collisions.

### 3.4. The decision process in organizations and engineering practices

**Finding.** Success is linked with features of the process: a goal instead of a ready solution, several alternatives, participation of those affected, explicit work with objections. The advice process, consent, disagree and commit, and ADRs as structures are barely measured.

**Evidence.**
- Nutt (1999), 356 decisions. An imposed ready idea (37 % of cases): 56 % were applied in a sustained way, 42 % in full. Goal setting: 70 % and 58 %; showing a gap from a norm: 96 % and 92 %. With one ready option (63 % of cases), 41 % were used in full; with multiple search (3 %), 100 %. With implementation by edict, 35 % of the decisions were used in full; with participation, 73 % [36].
- Lovallo and Sibony (2010), 1,048 decisions: the process explained 6 times more of the variance of outcomes than analysis did. Moving from the bottom quartile of process to the top one gave +6.9 percentage points of ROI over 673 decisions [37]. These are self-reports.
- Bain, 760+ companies: decision effectiveness correlates with financial results at a confidence level of 95 % and higher in every country, industry and company size [38]. This is a correlation on a consultant's data.
- Korsgaard et al. (1995), an experiment on working management teams: taking a member's view into account raised fairness, and through it commitment to the decision and trust in the leader [39].
- Schwenk (1990), meta-analysis: devil's advocacy is better than the expert approach, and dialectical inquiry is no better than devil's advocacy [40]. In 1993 he also showed that devil's advocacy strengthens criticism but lowers the wish to work together [41].
- RFC 7282: the absence of disagreement matters more than agreement. Consensus is reached when every objection has been addressed, but not necessarily accommodated; humming is not voting, and the one who disagrees gets an explanation and the right to appeal [42].
- The advice process: anyone may decide, but must ask for advice from those affected and from experts. The advice is not binding, but it is recorded in an ADR together with the options considered; the results are described only as the author's experience [43]. For sociocracy the evidence is anecdotal; in Romme's modeling, unanimity is the more likely to break down the larger the group [44]. For disagree and commit [33] I did not find measurements.
- ADRs: about half of the GitHub repositories with ADRs hold one to five records [45]. Of 5,800 ADRs in 921 repositories, about 63 % were created already "accepted", with no trace of discussion; correlations with code quality are small [46]. Decision drivers and the options considered are often missing [47]. In an action research study, ADRs improved collaboration between teams [48].
- Python PEPs, 466 proposals: the project leader is involved more than others even under delegation, and in 18 PEPs he stepped in and rejected them [49].
- A premortem increases the number of reasons named by about 30 %. The wording "accuracy +30 %" is a citation error [50].

**Against.** Schwenk (1993): groups with high consensus performed better on the whole [41]. Nutt's data are observational, from one author [36].

**Confidence.** The link of process with success: confirmed [36][37][38], but observational. The effect of taking views into account: confirmed [35][39]. The advice process, consent, disagree and commit: common opinion. The effect of ADRs on outcomes: not established.

**For the agent.** This supports a trace with an answer to every objection, and a skeptic on every verdict without counting votes. There is also a risk: entries in the record of decisions, like open-source ADRs, may hold no alternatives. Then "keep, with a reason" repeats Nutt's imposed idea.

## 4. Candidate rules

| Mechanism | The rule in one sentence | Source | Confidence | What would refute the rule |
|--|--|--|--|--|
| A script instead of a judge | Everything that can be stated as a rule over the fields of a record is checked by a script | [5][6] | high | The judge is more accurate than the script on formal features |
| A check of noncompensation | The order of criteria for a domain gives the agent the right to decide only if, on held-out collisions, it predicts the outcome better than equal-weight tallying | [1][2][3][5] | medium | The order does not beat tallying, yet the decisions made by it are not overturned |
| The reversal bound of a pair | With n consistent collisions the bound on reversals is ≈3/n; the right to decide starts at a threshold n set by the operator (≈30 for 10 %) | [30] | high (mathematics) | Pairs above the threshold reverse more often than the bound |
| A partial order with voting | A pair without collisions is not ordered and goes to the person; the prediction is the vote of all consistent orders | [26] | medium | A single greedy order is no worse than voting |
| Tiers as prior knowledge | Hard constraints and the tiers of the stated order of criteria set a partition inside which the order is learned | [26] | medium | Collisions regularly violate the tiers |
| A reversal is a condition, not an overwrite | A reversal is first checked as a dependence on stage, domain or context; an unexplained one removes the ordering of the pair | [27][28] | low | Reversals do not group by any feature |
| Do not split the order without data | An order of its own for a stage and domain only when the cell holds enough collisions | [1] | medium | Conditional orders on small cells predict better than the general one |
| Stated apart from observed | The stated order of criteria and the order learned from collisions are stored separately; a discrepancy becomes a question to the person | [21][22][23] | medium | They coincide on all pairs with enough data |
| Keeping a decision requires alternatives | The agent keeps a decision on a finding of the kind "a new alternative" only if the decision's trace names the options considered | [36][46][47] | medium | Decisions without alternatives are reviewed no more often than others |
| A trace of advice and objections | The agent's resolution of a finding stores the rules consulted, the objections and the answer to each | [39][42][43] | medium | Resolutions with a trace are overturned as often as those without one |
| A skeptic instead of votes | An objection from one skeptic requires an answer; the number of agreeing judges is not a criterion | [40][42] | medium | Verdicts that passed a skeptic are refuted just as often |
| The irreversible goes to the person | What cannot be rolled back and is disputed goes to the person; the agent decides a reversible case and records a way to roll it back | [32][34][35] | low | Reversible resolutions are rolled back more often than a set level |
| A noise audit of the judge | A sample of findings is run through the judge again; the share of disagreements limits the agent's autonomy | [11][13] | medium | Repeated runs agree almost fully |
| An outcome check as feedback | A decision the agent closed gets a date for checking its outcome | [11] | medium | The judge's accuracy does not grow as outcomes accumulate |

## 5. Risks for an agent that decides on its own

- **"The first criterion that differs decides."** In compensatory domains the rule lost up to half of the linear rule's accuracy [3][4]. Without a threshold a small advantage beats a large harm; with a threshold cycles are possible [28]; the rule as stated does not define "differs".
- **An order learned from collisions is not values.** Choice is more lexicographic than the stated tradeoffs [23], and stated weights differ from observed ones [21][22]. The model will describe the operator's past choices, so a check of the rules for correctness must cover the learned order as well.
- **Little data per cell.** A conditional order on small samples lost accuracy [1]. A single order after 2 observations guessed about 30 % [26], and the bound on reversals at n = 5 is 45 % [30].
- **The coding of collisions shapes the result.** Different elicitation methods give different weights [14]. The way the agent records "which criterion won" is itself an elicitation method, with a bias of its own.
- **An LLM judge is an expert without feedback.** The Kahneman–Klein conditions are not met [11], and the noise between raters can be five times larger than expected [13]. A study that picks the "best" remedy is subject to the optimizer's curse [18].
- **Records without alternatives.** Most open-source ADRs record the result without discussion [46][47]. Keeping a decision on such a record repeats Nutt's case "one option, 41 % full use" [36].
- **Routing by task type is untested.** "The irreversible goes to the person" is common opinion [32]; the judgment of irreversibility is itself a judgment that needs a check. Cynefin has no validation [31].
- **The goal is supported.** A binary choice between keeping a decision and reviewing it in full is a heavy process for reversible decisions, the source of slowness according to Bezos [32]. A closed list of remedies agrees with Nutt's findings on the search for alternatives [36].

## 6. Open questions

1. How many collisions make a pair of criteria reliable in real team decisions? There are only the 3/n statistic [30] and synthetic curves [26]. Tried: a search on the sample complexity of lexicographic preference models.
2. Has the validity of Cynefin, or the agreement of people when they assign a task to a domain, been tested? Two searches gave nothing [31].
3. Are there measured effects of the advice process, consent, and disagree and commit? Only cases and anecdotal reviews were found [43][44].
4. Do ADRs improve the outcomes of decisions? Only small correlations and one action research study were found [46][48].
5. Do LLM judges themselves show the prominence effect and lexicographic choice? Outside the budget of this unit.
6. The threshold of a "difference" on a criterion and the threshold n for the right to decide are chosen by the operator: the sources give the form of the rule, not the numbers.

## 7. Sources

1. Gigerenzer G., Brighton H. Homo Heuristicus. Topics in Cognitive Science, 2009. https://pmc.ncbi.nlm.nih.gov/articles/PMC3629675/
2. Martignon L., Hoffrage U. Fast, frugal, and fit. Theory and Decision 52, 2002. https://www.researchgate.net/publication/5158741_Fast_frugal_and_fit_Simple_heuristics_for_paired_comparison ; secondary account: Gigerenzer et al., One-reason decision making, 2008, https://pure.mpg.de/rest/items/item_2100203/component/file_2100202/content
3. Şimşek Ö. Linear decision rule as aspiration for simple decision heuristics. NeurIPS, 2013. https://proceedings.neurips.cc/paper_files/paper/2013/file/e48e13207341b6bffb7fb1622282247b-Paper.pdf
4. Hogarth R. M., Karelaia N. Heuristic and linear models of judgment. Psychological Review 114(3), 2007. https://pubmed.ncbi.nlm.nih.gov/17638504/
5. Dawes R. M. The robust beauty of improper linear models. American Psychologist 34(7), 1979. https://www.cmu.edu/dietrich/sds/docs/dawes/the-robust-beauty-of-improper-linear-models-in-decision-making.pdf
6. Grove W. M. et al. Clinical versus mechanical prediction. Psychological Assessment 12(1), 2000. http://zaldlab.psy.vanderbilt.edu/resources/wmg00pa.pdf
7. Bröder A. Assessing the empirical validity of the take-the-best heuristic. JEP: LMC 26(5), 2000. https://pubmed.ncbi.nlm.nih.gov/11009261/
8. Newell B. R., Weston N. J., Shanks D. R. Not everyone "takes-the-best". OBHDP, 2003. https://www.sciencedirect.com/science/article/abs/pii/S0749597802005253
9. Brighton H., Gigerenzer G. The bias bias. Journal of Business Research 68, 2015. https://pure.mpg.de/rest/items/item_2174710_7/component/file_2174709/content
10. Klein G., Calderwood R., Clinton-Cirocco A. Rapid Decision Making on the Fire Ground. ARI TR 796, 1988. https://apps.dtic.mil/sti/tr/pdf/ADA199492.pdf
11. Kahneman D., Klein G. Conditions for intuitive expertise. American Psychologist 64(6), 2009. https://pubmed.ncbi.nlm.nih.gov/19739881/
12. Hammond K. R. et al. Direct comparison of intuitive and analytical cognition in expert judgment. IEEE Trans. SMC, 1987. https://www.researchgate.net/publication/258847992_Direct_comparison_of_the_efficacy_of_intuitive_and_analytical_cognition_in_expert_judgment
13. Kahneman D. et al. Noise. HBR, 2016. https://hbr.org/2016/10/noise
14. Pöyhönen M., Hämäläinen R. P. On the convergence of multiattribute weighting methods. EJOR 129(3), 2001. https://ideas.repec.org/a/eee/ejores/v129y2001i3p569-585.html
15. Aires R. F. F., Ferreira L. The rank reversal problem in MCDM: a literature review. Pesquisa Operacional 38(2), 2018. http://www.scielo.br/j/pope/a/BPwgsywPZqgctBDcfPXxczg/?lang=en
16. Clemen R. T. Improving and measuring the effectiveness of decision analysis. Springer, 2008. https://link.springer.com/chapter/10.1007/978-0-387-77131-1_1
17. Clemen R. T., Kwit R. C. The value of decision analysis at Eastman Kodak. Interfaces 31(5), 2001. https://people.duke.edu/~clemen/bio/Published%20Papers/34.Kodak-Clemen&Kwit-IF-01.pdf
18. Smith J. E., Winkler R. L. The optimizer's curse. Management Science 52(3), 2006. http://www.johncbutler.com/Curses/SmithWinkler.pdf
19. MCDA in Healthcare: an Updated Systematic Literature Review, ≈2022. https://www.researchgate.net/publication/365757838
20. Gaievskyi et al. MCDA during health emergencies: a scoping review. Frontiers in Public Health, 2025. https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2025.1584026/full
21. A note on determining the number of cues used in judgment analysis studies. Judgment and Decision Making, 2007. https://www.sas.upenn.edu/~baron/journal/7711/jdm7711.htm
22. Implicit and Explicit Processes in Multiple Cue Judgement, dissertation, University of Plymouth (year not stated). https://pearl.plymouth.ac.uk/cgi/viewcontent.cgi?article=1287&context=fose-theses-other
23. Tversky A., Sattath S., Slovic P. Contingent weighting in judgment and choice. Psychological Review 95(3), 1988. https://www.researchgate.net/publication/232552784_Contingent_Weighting_in_Judgment_and_Choice
24. Boundary Conditions of the Prominence Effect. OBHDP, 1995. https://www.sciencedirect.com/science/article/pii/S0749597885710278
25. Schmitt M., Martignon L. On the complexity of learning lexicographic strategies. JMLR 7, 2006. http://jmlr.org/papers/v7/schmitt06a.html
26. Yaman F. et al. Democratic approximation of lexicographic preference models. ICML, 2008. https://icml.cc/Conferences/2008/papers/489.pdf
27. Booth R. et al. Learning conditionally lexicographic preference relations. ECAI, 2010. https://www.lamsade.dauphine.fr/~lang/papers/bclms10.pdf
28. Tversky A. Intransitivity of preferences. Psychological Review 76(1), 1969. https://pages.ucsd.edu/~mckenzie/Tversky1969PsychReview.pdf
29. Birnbaum et al. Testing for intransitivity of preferences predicted by a lexicographic semi-order (year not established). https://www.academia.edu/58661285/Testing_for_intransitivity_of_preferences_predicted_by_a_lexicographic_semi_order
30. Hanley J. A., Lippman-Hand A. If nothing goes wrong, is everything all right? JAMA 249, 1983; summary: https://strathprints.strath.ac.uk/46413/1/Estimating_Risk_when_Zero_Events_have_been_Observed_Final_non_Mark_Strathprints.pdf
31. Snowden D. J., Boone M. E. A Leader's Framework for Decision Making. HBR, 2007. https://www.researchgate.net/publication/5689229_A_Leader's_Framework_for_Decision_Making ; https://en.wikipedia.org/wiki/Cynefin_framework ; https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8100038/
32. Bezos J. 2015 Letter to Shareholders. Amazon/SEC, 2016. https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm
33. Bezos J. 2016 Letter to Shareholders. Amazon, 2017. https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders
34. Field R. H. G., Andrews J. P. Testing the incremental validity of the Vroom–Jago model. https://studylib.net/doc/8343550/testing-the-incremental-validity-of-the-vroom%C2%B1jago ; Field R. H. G. A test of the Vroom–Yetton normative model of leadership, 1982. https://www.researchgate.net/publication/232581116_A_test_of_the_Vroom-Yetton_normative_model_of_leadership
35. The Social Scientific Study of Leadership. Journal of Management 23(3), 1997. https://www.sciencedirect.com/science/article/pii/S0149206397900374 ; Vroom V. H., Jago A. G., 1978, https://www.semanticscholar.org/paper/On-the-validity-of-the-Vroom-Yetton-model.-Vroom-Jago/cf9731122ba7f4b3f8f9315b641c93d7fff16acd
36. Nutt P. C. Surprising but true: Half the decisions in organizations fail. AME 13(4), 1999. https://cebma.org/assets/Uploads/Nutt-1999-gecomprimeerd.pdf
37. Lovallo D., Sibony O. The case for behavioral strategy. McKinsey Quarterly, 2010. https://www.mckinsey.com/~/media/McKinsey/Business%20Functions/Strategy%20and%20Corporate%20Finance/Our%20Insights/The%20case%20for%20behavioral%20strategy/The%20case%20for%20behavioral%20strategy.pdf
38. Bain & Company. Decision Insights: Networked organizations, 2010s. https://media.bain.com/Images/DECISIONS_INSIGHTS_12_Networked%20organizations.pdf
39. Korsgaard M. A., Schweiger D. M., Sapienza H. J. Building commitment, attachment, and trust. AMJ 38(1), 1995. https://www.semanticscholar.org/paper/Building-Commitment,-Attachment,-and-Trust-in-The-Korsgaard-Schweiger/9b56ca6f932e8adfb97f9b2f3a6b590343d85429
40. Schwenk C. R. Effects of devil's advocacy and dialectical inquiry: A meta-analysis. OBHDP 47(1), 1990. https://econpapers.repec.org/RePEc:eee:jobhdp:v:47:y:1990:i:1:p:161-176 ; secondary account: https://compass.onlinelibrary.wiley.com/doi/10.1111/spc3.70188
41. Schwenk C. R. Effects of consensus and devil's advocacy. J. Applied Social Psychology, 1993. https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1559-1816.1993.tb01056.x
42. IETF. RFC 7282: On Consensus and Humming in the IETF, 2014. https://www.rfc-editor.org/rfc/rfc7282.html
43. Harmel-Law A. Scaling the Practice of Architecture, Conversationally. martinfowler.com, 2021. https://martinfowler.com/articles/scaling-architecture-conversationally.html
44. Romme A. G. L. The sociocratic model of organizing. Strategic Change 4(4), 1995. https://onlinelibrary.wiley.com/doi/abs/10.1002/jsc.4240040404 ; review ≈2024: https://www.researchgate.net/publication/381328606
45. Buchgeher G. et al. Using ADRs in Open Source Projects — An MSR Study on GitHub. IEEE Access 11, 2023. https://ieeexplore.ieee.org/abstract/document/10155430/
46. de Santana Junior E. G. et al. ADRs: Adoption, Impact, and Developer Engagement in OSS. ICSA, 2026. https://conf.researchr.org/details/icsa-2026/icsa-2026-papers/34/Architecture-Decision-Records-Adoption-Impact-and-Developer-Engagement-in-Open-Sou
47. A Text Mining and Classification Approach for Analyzing ADRs. arXiv, 2026. https://arxiv.org/html/2609.07375
48. Architecture Decision Records in Practice: An Action Research Study. Chalmers, ≈2024. https://research.chalmers.se/en/publication/542849
49. Sharma N. et al. Influence of Roles in Decision-Making during OSS Development. EASE, 2021. https://arxiv.org/pdf/2106.02209
50. Collins J. The premortem (an analysis of Mitchell, Russo, Pennington 1989 and Klein 2007). https://corporate.jasoncollins.blog/premortem
51. Schwartz B. et al. Maximizing versus satisficing, 2002 (a summary of Simon 1955). https://bschwartz.domains.swarthmore.edu/maximizing.pdf

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
