# Finding and working out a solution

This unit studies how a solution is found and worked out: how a problem is framed and alternatives are generated, when an experiment, an analysis or external evidence is used, how the skill of finding solutions grows, where a search should stop, and what an agent can do and check within a small budget. Research date: December 2026. Numbers in brackets point to the list of sources in section 7.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

A decision fails more often when it is imposed at once and not compared with others. In Nutt's 356 decisions, several options were considered in fewer than 20 % of cases, and then the share of successes rose from 56 to 70 %. People miss about half of their objectives and more than half of the options, although what they miss is no worse than what they find. A binary choice "keep / revise" reproduces the worst of the described methods. A closed list of remedies helps only if the agent states a goal for each finding and compares at least two remedies.

External research within a small budget is acceptable, but it is paid for with confidence. In medicine, an abbreviated search over two sources reversed the conclusion in about 2 % of reviews, and it lowered confidence in every variant tested. Agents with web access back only 39–80 % of their citations with the source. So the check of a ground must be scripted and external, not the model's self-check.

Learning from experience is reliable only where feedback is fast and unambiguous. An order of criteria learned from rare collisions, and the confidence an agent states, are weak grounds for autonomy.

## 2. How the evidence is labeled

- **confirmed**: independent groups or several sources support the finding.
- **confirmed with conditions**: the finding held in some populations and not in others.
- **confirmed by two secondary accounts of one study**: two retellings of a single study agree.
- **one source**: one study, one author, one group or one school supports the finding.
- **from a secondary account**: the detail comes from a retelling, not from the original.
- **common opinion**: a view widely held in the field, with few data behind it.
- **not verified**: the analyst did not open the material the statement rests on.
- **transfer from another field**: a result measured in one field (here, clinical medicine) applied to another.
- **my assumption, my hypothesis**: the analyst's own premise, not tested.
- **my proposal, analyst's proposal**: a rule or step the analyst proposes; no source tested it.
- **not found**: the analyst searched and found no study.
- **opinion, not data**: the source states a view and gives no measurement.

A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### 3.1. Problem framing and generation of alternatives

**Finding.** How a problem is framed is strongly linked to the outcome of the decision. A goal in the framing works better than a ready idea or a list of problems. People systematically generate few alternatives. The number of "sufficient" alternatives is not established: the data distinguish only "one" and "more than one".

**Evidence.**
- Nutt studied 356 decisions in medium and large organizations in the USA and Canada. He measured success by whether the decision was in use after two years and whether it was used in full ([1](https://cebma.org/assets/Uploads/Nutt-1999-gecomprimeerd.pdf)).
  - The direction was most often set by a ready idea: 37 % of cases, 56 % lasted two years, 42 % were used in full. Analysis of the problem gave 26 % of cases and 55/44 %. Setting a goal gave 30 % and 70/58 %. An "intervention" through a new norm gave 7 % and 96/92 % ([1](https://cebma.org/assets/Uploads/Nutt-1999-gecomprimeerd.pdf)).
  - Options were limited to one ready solution in 63 % of cases, and this gave 55/41 %. Generalized benchmarking across several organizations gave 71/78 %. Repeated search occurred in 9 cases and gave 100/100 %. Options were considered in fewer than 20 % of decisions, and then the share of successes rose from 56 to 70 % ([1](https://cebma.org/assets/Uploads/Nutt-1999-gecomprimeerd.pdf)).
  - This is an observation, not an experiment. *Label: one source (one author, a series of studies).*
- Bond, Carlson and Keeney ran three studies. Participants missed almost half of the objectives that they later recognized as significant themselves, and they rated the missed ones almost as high as the ones they named. The result repeated on a strategic decision in a technology company ([2](https://pubsonline.informs.org/doi/10.1287/mnsc.1070.0754)).
- Siebert and Keeney ran five studies. People found fewer than half of the options, and the missed ones were on average of the same quality. Using objectives as a prompt increased the number and the quality of options ([3](https://pubsonline.informs.org/doi/10.1287/opre.2015.1411); [3a](https://johannessiebert.com/en/creating-more-and-better-alternatives-for-decisions-using-objectives-2/)).
  - Together with [1], independent groups confirm this: *label "confirmed"*.
- Getzels and Csikszentmihalyi observed about three dozen art students. Critics, rating blind, judged the works of those who searched longer for the framing as more original. After 18 years these students were more successful than their peers ([4](https://thereader.mitpress.mit.edu/the-1960s-art-school-experiment-that-redefined-creativity/); [4a](https://files.eric.ed.gov/fulltext/ED292249.pdf)).
  - The sample is small, and the data are correlational. *Label: confirmed by two secondary accounts of one study.*
- **Fixation.** Engineers who were shown an example solution copied its features, even the wrong ones ([5](https://dalyresearch.engin.umich.edu/wp-content/uploads/sites/237/2020/12/Leahy_Daly_McKilligan_Seifert-Design-Fixation-From-Initial-Examples-Provided-Versus-Self-Generated-Ideas.pdf)).
  - The effect did not repeat on students of architecture and industrial design. It repeated on advanced mechanical engineering students ([5](https://dalyresearch.engin.umich.edu/wp-content/uploads/sites/237/2020/12/Leahy_Daly_McKilligan_Seifert-Design-Fixation-From-Initial-Examples-Provided-Versus-Self-Generated-Ideas.pdf)). *Label: confirmed with conditions.*
- **Parallel prototypes.** 33 participants each made five advertising banners. The group that got feedback on several variants at once outperformed the sequential group in clicks and in expert ratings. Its variants were more diverse ([6](https://hci.stanford.edu/publications/2010/parallel-prototyping/ParallelPrototyping2010-submitted.pdf)). *Label: one source, small sample.*
- **Analogies.** "Near" and "far" are relative. An analogy that is too far harms ([7](https://core.ac.uk/outputs/103753097/)). A later study found a negative link between the distance of the analogy and the quality of ideas, and it calls the influence of distance disputed ([7a](https://re.public.polimi.it/bitstream/11311/1121826/1/anon_doc_for_review_3rd_sub.pdf)). *Label: confirmed.*
- **TRIZ.** In an experiment on students of two universities, TRIZ raised the novelty and the variety of ideas but slightly lowered their number compared with free generation ([8](https://www.researchgate.net/publication/264234727_Systematic_Ideation_Effectiveness_Study_of_TRIZ)). I did not find a meta-analysis of TRIZ. *Label: one source.*
- **Set-based concurrent engineering.** Toyota keeps a set of solutions open and narrows it gradually ([9](https://shop.sloanreview.mit.edu/store/toyotas-principles-of-set-based-concurrent-engineering)).
  - A 2020 review found mainly case descriptions. The link between set-based practices and the overlap of product and process design proved weak, and the authors ask for metrics ([10](https://www.cambridge.org/core/journals/design-science/article/setbased-design-a-review-and-new-directions/DD708BAB57193C6635CA85C7508FE82E)). *Label: common opinion, few data.*

**Against.** Design thinking is criticized. Kimbell criticizes it for separating thinking from practice ([11](https://doi.org/10.2752/175470811X13071166525216)). Iskander criticizes it for conservatism: the process preserves the status quo ([12](https://hbr.org/2018/09/design-thinking-is-fundamentally-conservative-and-preserves-the-status-quo)). I did not find a systematic test of design thinking. In Nutt's data, "design" from scratch gave 63/53 %, worse than generalized benchmarking ([1](https://cebma.org/assets/Uploads/Nutt-1999-gecomprimeerd.pdf)): novelty does not guarantee the outcome.

### 3.2. Experiment, analysis and external evidence

**Finding.** An experiment is needed where intuition about value is unreliable and a test is cheap. Reading the literature is needed where a test is impossible. An abbreviated review is acceptable if lower confidence is acceptable, but not where high confidence is needed. Each way of gathering external evidence has known failures.

**Evidence.**
- **Experiments.** At Microsoft, only about a third of the ideas tested in a controlled experiment improved the metric they were made for ([13](https://ai.stanford.edu/~ronnyk/ExPThinkWeek2009Public.pdf); [14](https://experimentguide.com/wp-content/uploads/TrustworthyOnlineControlledExperiments_PracticalGuideToABTesting_Chapter1.pdf)). *Label: one source (one group, repeated in several works).*
- **Abbreviated search.** 60 Cochrane reviews were repeated with 14 abbreviated methods, 840 searches in all, with a tolerance of no more than 10 % changed conclusions ([15](https://pubmed.ncbi.nlm.nih.gov/29864540)).
  - All abbreviated searches failed the test of non-inferior confidence in the conclusion. Against a false opposite conclusion, a combination of two databases, or of a database with reference checking, was not inferior to the full search: 2 %, CI 0–9 % ([15](https://pubmed.ncbi.nlm.nih.gov/29864540)).
  - The authors conclude: "decisions that require high confidence require a full search" ([15](https://pubmed.ncbi.nlm.nih.gov/29864540)).
  - In 16 pairs of a rapid and a systematic review, the conclusions agreed except in two cases ([16](https://www.sciencedirect.com/science/article/abs/pii/S0895435617305474)). Simulation of rapid methods shifted the pooled effect to different degrees; false significance was rare: 0.6–3.0 % ([17](https://www.jclinepi.com/article/S0895-4356(18)30893-X/fulltext)).
  - *Label: confirmed, but only for clinical medicine.*
- **Evidence-based software engineering.** Rapid reviews in software engineering are lightweight secondary studies that give practitioners evidence in time. The result is a one-page "evidence briefing" ([18](https://arxiv.org/abs/2003.10006)). The authors consider the link between systematic reviews and practitioners not established ([18](https://arxiv.org/abs/2003.10006)). *Label: one source.*
- **Gray literature.** A multivocal literature review is a systematic review that includes blogs, videos and white papers ([19](https://core.ac.uk/outputs/344912072/)). I did not open the quality checklist for gray sources from these guidelines. *Not verified.*
- **Delphi.** Accuracy usually grows from round to round and is higher than in statistically averaged groups and in freely discussing groups. There is no clear advantage over other structured procedures. The results diverge because expertise and the kind of feedback were not controlled ([20](https://www.sciencedirect.com/science/article/abs/pii/S0169207099000187)). *Label: one source (a review).*
- **Structured expert judgment, Cooke's classical model.** Experts get weights by their accuracy on questions with a known answer. Such weights outperformed equal weights out of sample in 26 of 33 studies from 2006–2015 ([21](https://strathprints.strath.ac.uk/60136/)). *Label: one source (one school).*

**Against.** A rapid review loses confidence ([15](https://pubmed.ncbi.nlm.nih.gov/29864540)). Delphi is sensitive to the composition of the panel ([20](https://www.sciencedirect.com/science/article/abs/pii/S0169207099000187)). Cooke's weights require questions with a known answer ([21](https://strathprints.strath.ac.uk/60136/)). I did not find evaluated technology radars.

### 3.3. How to learn to find a solution more often

**Finding.** Skill grows in a regular environment with fast and unambiguous feedback. Repetition in the professions explains almost nothing. Calibration training and structured debriefing give a measurable effect. Feedback harms in a third of cases.

**Evidence.**
- Kahneman and Klein name two necessary conditions of intuitive skill: an environment of high validity and an adequate opportunity to learn it, that is, long practice with fast and unambiguous feedback. Subjective confidence is an unreliable sign that a judgment is correct ([22](https://gwern.net/doc/psychology/cognitive-bias/illusion-of-depth/2009-kahneman.pdf)).
- A meta-analysis of 157 effects (n > 11,000): deliberate practice explains 12 % of the variance in performance overall. By domain: 26 % in games, 21 % in music, 18 % in sports, 4 % in education, less than 1 % in professions (not significant) ([23](https://gwern.net/doc/psychology/2014-macnamara.pdf)). *Label: one meta-analysis, consistent with [22].*
- Training in probabilistic reasoning shorter than an hour improved forecast accuracy (Brier) by 6–11 % against the control in all four years of the tournament ([24](http://journal.sjdm.org/16/16511/jdm16511.html)). Training, teaming and tracking were drivers of accuracy ([25](https://journals.sagepub.com/doi/10.1177/0956797614524255)). *Label: one research group.*
- Feedback across 607 effects and 23,663 observations: on average d = 0.41, but more than a third of the interventions made performance worse ([26](https://cris.huji.ac.il/en/publications/the-effects-of-feedback-interventions-on-performance-a-historical/)).
- After-action debriefs across 46 samples (N = 2,136) improved performance by about 25 % (d = 0.67). Alignment, facilitation and structure helped ([27](https://journals.sagepub.com/doi/abs/10.1177/0018720812448394)). *Label: one source opened.*
- **Decision journal.** I did not find direct controlled data.
  - The ground is the hindsight bias: knowing the outcome raises the estimate of its probability, and people do not notice this ([28](https://www.semanticscholar.org/paper/Hindsight-is-not-equal-to-foresight:-The-effect-of-Fischhoff/2c431d9abe7306f4b3cc1df70dce441367927c6e)).
  - "Prospective hindsight", on which the pre-mortem rests, produced about 30 % more reasons. Their quality was not measured ([29](https://corporate.jasoncollins.blog/premortem)).

**Against.** The original study does not support the popular formula "the pre-mortem is 30 % more accurate" ([29](https://corporate.jasoncollins.blog/premortem)).

### 3.4. Limits of search

**Finding.** More information raises confidence faster than accuracy. The normative limit is the value of information: a search is worth paying for while it can change the choice.

**Evidence.**
- Participants got first 6, then more and more statistics about football matches. The accuracy of forecasts did not grow, but confidence grew ([31](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1297347)). *Label: one source.*
- The expected value of perfect information is the upper limit of the value of any imperfect information. The net value equals this value minus the cost of getting it ([32](https://en.wikipedia.org/wiki/Expected_value_of_perfect_information)). *Label: common opinion of decision theory; I saw the primary source, Howard 1966, only in citations.*
- 54 practicing systems analysts gathered requirements. Experienced analysts stopped by a "mental list" and a "magnitude threshold". Less experienced analysts stopped by a "difference threshold" and "representational stability" ([30](https://ideas.repec.org/a/eee/jobhdp/v95y2004i2p208-224.html)). *Label: one source, details from a secondary account.*
- **Time.** Nutt: those who did not impose a solution and justified the need for action cut the duration of the process "by 300 %" ([1](https://cebma.org/assets/Uploads/Nutt-1999-gecomprimeerd.pdf)). Imposing a solution quickly does not save time.

**Against.** I did not find a quantitative rule of "how long to search" for an engineering decision.

### 3.5. What an agent can do and how to check what it finds

**Finding.** Within a small budget, an agent can frame a problem through goals, generate two or more remedies, search for near analogies in its own record of decisions, check a ground against the code, and run an abbreviated search over two independent sources. A systematic review and a real expert panel are out of its reach. The main threat is unsupported citations and the model's inability to correct itself without an external signal.

**Evidence.**
- **An audit of deep research systems (DeepTRACE, 2025).** Citation accuracy is 40–80 %. The best system gave 12.5 % unsupported statements. On contested questions the answers are one-sided ([33](https://arxiv.org/abs/2509.04499)).
- **14 models as deep research agents (2026).** Links work in >94 % of cases and are on topic in >80 %, but they actually support the statement in only 39–77 %. Accuracy falls with the depth of research, and more search does not make it more accurate ([34](https://arxiv.org/abs/2605.06635)).
  - Together with [33]: *label "confirmed", 2025–2026, the field changes fast.*
- **Self-correction.** Without external feedback, models correct their reasoning poorly and sometimes make it worse ([35](https://arxiv.org/abs/2310.01798)). *Label: one source; there are works that dispute it.*
- **LLM judge.** A strong judge agrees with humans in more than 80 % of cases, at the level of agreement between humans. At the same time it has position bias and verbosity bias. The authors could not establish self-preference ([36](https://arxiv.org/abs/2306.05685)). *Label: one source.*
- **The model's confidence.** The confidence a model expresses in words is inflated. Consistency across several answers partly corrects this ([37](https://arxiv.org/abs/2306.13063)). *Label: one source; consistent with [22] and [31] for humans.*

## 4. Candidate rules

| Mechanism | The rule in one sentence | Source | Confidence | What would refute the rule |
|--|--|--|--|--|
| Framing through a goal | Before choosing a remedy, the agent writes down which decision criterion the finding touched and what result must be achieved; a finding does not turn straight into "keep" | [1], [2], [3] | medium | Decisions with a written goal are overturned by the operator no less often than decisions without one |
| Two or more alternatives | Each proposal compares at least two remedies from the closed list of remedies, with an argument against the rejected one | [1], [6] | medium | The share of reversals does not differ between one remedy considered and two or more |
| Goals as a prompt | The list of decision criteria is given to the agent as a stimulus for generating remedies | [3] | medium | With the prompt, the number and the quality of remedies do not grow |
| Near analogy first | The agent first searches for later decisions and shipped work in its own record of decisions; far analogies serve only as an argument, not as a ground | [1], [7], [7a] | low | Alignments with the agent's own record are overturned more often than alignments with external sources |
| Check before literature | A ground that the code can check (a symbol search, a test, a config) is checked by a script before any web search | [13], [35] | medium | Scripted checks give a wrong verdict more often than reading the literature |
| Abbreviated external search | External research rests on at least two independent sources; if a finding needs high confidence, it goes to the person | [15], [16], [17] | medium (the transfer from medicine is my assumption) | A full re-review of a sample shows that the conclusion of the abbreviated search is reversed in more than ~10 % of cases |
| Scripted citation check | Each citation passes a script check (the address answers, the cited fragment is on the page) and a separate judge of whether it supports the statement | [33], [34] | high | The share of unsupported citations without the check is below 5 % on a sample |
| No self-check without an external signal | Another "think again" by the same model does not count as a check; a check is an external fact or an independent judge | [35] | medium | Self-checking without external data lowers the share of wrong resolutions on a labeled sample |
| Judge protocol | The judge sees the options in shuffled order and gets no reward for length | [36] | medium | Verdicts do not change when the options are reordered or lengthened |
| Autonomy threshold by history | The agent's right to decide in a domain is set by the share of its resolutions that the operator confirmed, not by its stated confidence | [22], [31], [37] | medium | The agent's stated confidence predicts reversal no worse than the historical share |
| Autonomy by validity of the environment | "The agent decides" where the outcome is checked fast and unambiguously (a test, CI, code); where feedback is slow, "the agent recommends" | [22], [23] | medium | Reversals in domains with slow feedback are no more frequent than in domains with fast feedback |
| Forecast in the trace | Each resolution records which observable outcome is expected and by what date, before the outcome is known; the check is made at that date | [28] (ground); no direct data | low | Recorded forecasts do not change the share of reversals and do not improve calibration |
| Batched review of reversals | The operator's reversals are reviewed in batches by the structure "what we expected — what happened — which rule we fix" | [27], [26] | medium | The share of reversals does not fall after the reviews |
| Stopping rule | The search stops when a new source does not change the choice of remedy, or when the budget runs out; research is paid for only if it can change the choice | [30], [31], [32], [34] | low | Continuing the search past this point changes the choice in more than ~10 % of cases |
| Weighting by accuracy | If there are several judgments (agents, sources), their weight is set by verified accuracy on cases with a known outcome, not by an equal vote | [21] | medium (the transfer to agents is my proposal) | Equal weights give no lower accuracy on a held-out sample |

## 5. Risks for an agent that decides on its own

1. **A binary choice "keep / revise".** This is a "do it or not" framing over a single option. Nutt shows that such decisions fare worse: 56 against 70 % ([1](https://cebma.org/assets/Uploads/Nutt-1999-gecomprimeerd.pdf)). A closed list of remedies aimed at a goal is better, but it can itself become a fixation: the agent will put in the first remedy that fits ([5](https://dalyresearch.engin.umich.edu/wp-content/uploads/sites/237/2020/12/Leahy_Daly_McKilligan_Seifert-Design-Fixation-From-Initial-Examples-Provided-Versus-Self-Generated-Ideas.pdf)). An argument against the rejected remedies is needed.
2. **"Keep with a reason" as a sink.** A model that checks itself does not correct its reasoning ([35](https://arxiv.org/abs/2310.01798)). The hindsight bias makes any outcome "obvious" after the fact ([28](https://www.semanticscholar.org/paper/Hindsight-is-not-equal-to-foresight:-The-effect-of-Fischhoff/2c431d9abe7306f4b3cc1df70dce441367927c6e)). My proposal: do not accept "keep" without a new condition for revision or without a forecast of the outcome.
3. **A stated order of criteria learned from collisions.** Learning is possible only with fast and unambiguous feedback ([22](https://gwern.net/doc/psychology/cognitive-bias/illusion-of-depth/2009-kahneman.pdf)). Collisions are rare, their outcome becomes visible late, and feedback makes performance worse in a third of cases ([26](https://cris.huji.ac.il/en/publications/the-effects-of-feedback-interventions-on-performance-a-historical/)). Repetition in the professions explains less than 1 % of the variance ([23](https://gwern.net/doc/psychology/2014-macnamara.pdf)). An order learned from a few collisions is probably noise. My proposal: require a minimum number of collisions before the order is derived.
4. **The operator's reversals as the only signal.** The operator sees only part of the resolutions; a resolution that was not reversed is not thereby correct (*my hypothesis*).
5. **LLM judges over the research of an LLM agent.** From 20 to 60 % of citations do not support the statement ([33](https://arxiv.org/abs/2509.04499); [34](https://arxiv.org/abs/2605.06635)). Judges have position and length biases ([36](https://arxiv.org/abs/2306.05685)). If the citation check is not done by a script, "limited external research" will become a source of confident but unsupported resolutions.
6. **Limited research and confidence.** An abbreviated search always lowers confidence ([15](https://pubmed.ncbi.nlm.nih.gov/29864540)). A resolution based on external research must carry a mark of lowered confidence. What is irreversible or contested goes to the person.
7. **The agent's confidence as a gate.** A model's confidence expressed in words is inflated ([37](https://arxiv.org/abs/2306.13063)), and in humans more information raises confidence without accuracy ([31](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1297347)). An autonomy threshold set by confidence is unreliable.
8. **The team's own rules as the yardstick.** A process that runs by its own rules tends to preserve the status quo ([12](https://hbr.org/2018/09/design-thinking-is-fundamentally-conservative-and-preserves-the-status-quo)); *this is opinion, not data*. Checking the rules against criteria of correctness reduces this risk.

## 6. Open questions

1. **How many alternatives are enough.** There is no number. The data distinguish only "one" and "more than one" ([1], [3], [6]). I tried Nutt, Siebert and Keeney, and Dow.
2. **Morphological analysis (Zwicky) and pattern languages.** I did not see controlled evaluations; I did not search for them separately within the budget.
3. **Technology radars.** I did not find evaluations of their accuracy; there was no separate search.
4. **Decision journal.** I did not find a direct controlled study of the effect; there is only the ground in the hindsight bias ([28]).
5. **Transfer of the error rates of rapid reviews from medicine to engineering decisions.** I did not find data ([15]–[18]).
6. **A spike and an experiment against analysis in software engineering.** I did not search for and did not see an empirical comparison. The argument from [13] is indirect.
7. **Do panels of LLM agents gain what Delphi or Cooke's weights gain.** I did not search; this is an analyst's proposal.
8. **What share of an agent's automatic resolutions the operator would overturn.** The literature will not tell. It needs a measurement on a sample of the agent's own pending resolutions.

## 7. Sources

1. Nutt, P. C. Surprising but true: Half the decisions in organizations fail. Academy of Management Executive, 1999. https://cebma.org/assets/Uploads/Nutt-1999-gecomprimeerd.pdf
2. Bond, S. D.; Carlson, K. A.; Keeney, R. L. Generating Objectives: Can Decision Makers Articulate What They Want? Management Science, 2008. https://pubsonline.informs.org/doi/10.1287/mnsc.1070.0754
3. Siebert, J.; Keeney, R. L. Creating More and Better Alternatives for Decisions Using Objectives. Operations Research, 2015. https://pubsonline.informs.org/doi/10.1287/opre.2015.1411 ; 3a — author's page: https://johannessiebert.com/en/creating-more-and-better-alternatives-for-decisions-using-objectives-2/
4. Sawyer, K. The 1960s Art School Experiment That Redefined Creativity (on Getzels, Csikszentmihalyi, The Creative Vision, 1976). MIT Press Reader, 2026. https://thereader.mitpress.mit.edu/the-1960s-art-school-experiment-that-redefined-creativity/ ; 4a — Wakefield, J. F., ERIC ED292249, 1988. https://files.eric.ed.gov/fulltext/ED292249.pdf
5. Leahy, K.; Daly, S.; McKilligan, S.; Seifert, C. Design Fixation From Initial Examples (on Jansson, Smith, 1991). Journal of Mechanical Design, 2020. https://dalyresearch.engin.umich.edu/wp-content/uploads/sites/237/2020/12/Leahy_Daly_McKilligan_Seifert-Design-Fixation-From-Initial-Examples-Provided-Versus-Self-Generated-Ideas.pdf
6. Dow, S. P. et al. Parallel Prototyping Leads to Better Design Results, More Divergence, and Increased Self-Efficacy. ACM TOCHI, 2010. https://hci.stanford.edu/publications/2010/parallel-prototyping/ParallelPrototyping2010-submitted.pdf
7. Fu, K. et al. The Meaning of "Near" and "Far". Journal of Mechanical Design, 2013. https://core.ac.uk/outputs/103753097/ ; 7a — Politecnico di Milano, Testing ideation performance on a large set of designers. https://re.public.polimi.it/bitstream/11311/1121826/1/anon_doc_for_review_3rd_sub.pdf
8. Hernandez, N. V. et al. Systematic Ideation Effectiveness Study of TRIZ. 2013. https://www.researchgate.net/publication/264234727_Systematic_Ideation_Effectiveness_Study_of_TRIZ
9. Sobek, D. K.; Ward, A. C.; Liker, J. K. Toyota's Principles of Set-Based Concurrent Engineering. Sloan Management Review, 1999. https://shop.sloanreview.mit.edu/store/toyotas-principles-of-set-based-concurrent-engineering
10. Toche, B.; Pellerin, R.; Fortin, C. Set-based design: a review and new directions. Design Science, 2020. https://www.cambridge.org/core/journals/design-science/article/setbased-design-a-review-and-new-directions/DD708BAB57193C6635CA85C7508FE82E
11. Kimbell, L. Rethinking Design Thinking: Part I. Design and Culture, 2011. https://doi.org/10.2752/175470811X13071166525216
12. Iskander, N. Design Thinking Is Fundamentally Conservative and Preserves the Status Quo. Harvard Business Review, 2018. https://hbr.org/2018/09/design-thinking-is-fundamentally-conservative-and-preserves-the-status-quo
13. Kohavi, R.; Crook, T.; Longbotham, R. Online Experimentation at Microsoft. 2009. https://ai.stanford.edu/~ronnyk/ExPThinkWeek2009Public.pdf
14. Kohavi, R.; Tang, D.; Xu, Y. Trustworthy Online Controlled Experiments, chapter 1. 2020. https://experimentguide.com/wp-content/uploads/TrustworthyOnlineControlledExperiments_PracticalGuideToABTesting_Chapter1.pdf
15. Nussbaumer-Streit, B. et al. Abbreviated literature searches were viable alternatives to comprehensive searches. Journal of Clinical Epidemiology, 2018. https://pubmed.ncbi.nlm.nih.gov/29864540
16. Reynen, E. et al. A retrospective comparison of systematic reviews with same-topic rapid reviews. Journal of Clinical Epidemiology, 2018. https://www.sciencedirect.com/science/article/abs/pii/S0895435617305474
17. Marshall, I. J. et al. Rapid reviews may produce different results to systematic reviews. Journal of Clinical Epidemiology, 2019. https://www.jclinepi.com/article/S0895-4356(18)30893-X/fulltext
18. Cartaxo, B.; Pinto, G.; Soares, S. Rapid Reviews in Software Engineering. 2020. https://arxiv.org/abs/2003.10006
19. Garousi, V.; Felderer, M.; Mäntylä, M. V. "Guidelines for including grey literature and conducting multivocal literature reviews in software engineering." Information and Software Technology, 2019. https://core.ac.uk/outputs/344912072/
20. Rowe, G.; Wright, G. The Delphi technique as a forecasting tool: issues and analysis. International Journal of Forecasting, 1999. https://www.sciencedirect.com/science/article/abs/pii/S0169207099000187
21. Colson, A. R.; Cooke, R. M. Cross validation for the classical model of structured expert judgment. Reliability Engineering and System Safety, 2017. https://strathprints.strath.ac.uk/60136/
22. Kahneman, D.; Klein, G. Conditions for Intuitive Expertise: A Failure to Disagree. American Psychologist, 2009. https://gwern.net/doc/psychology/cognitive-bias/illusion-of-depth/2009-kahneman.pdf
23. Macnamara, B. N.; Hambrick, D. Z.; Oswald, F. L. Deliberate Practice and Performance in Music, Games, Sports, Education, and Professions: A Meta-Analysis. Psychological Science, 2014. https://gwern.net/doc/psychology/2014-macnamara.pdf
24. Chang, W.; Chen, E.; Mellers, B.; Tetlock, P. Developing expert political judgment. Judgment and Decision Making, 2016. http://journal.sjdm.org/16/16511/jdm16511.html
25. Mellers, B. et al. Psychological Strategies for Winning a Geopolitical Forecasting Tournament. Psychological Science, 2014. https://journals.sagepub.com/doi/10.1177/0956797614524255
26. Kluger, A. N.; DeNisi, A. The effects of feedback interventions on performance. Psychological Bulletin, 1996. https://cris.huji.ac.il/en/publications/the-effects-of-feedback-interventions-on-performance-a-historical/
27. Tannenbaum, S. I.; Cerasoli, C. P. Do Team and Individual Debriefs Enhance Performance? A Meta-Analysis. Human Factors, 2013. https://journals.sagepub.com/doi/abs/10.1177/0018720812448394
28. Fischhoff, B. Hindsight ≠ foresight: The effect of outcome knowledge on judgment under uncertainty. 1975. https://www.semanticscholar.org/paper/Hindsight-is-not-equal-to-foresight:-The-effect-of-Fischhoff/2c431d9abe7306f4b3cc1df70dce441367927c6e
29. Collins, J. The premortem (on Mitchell, Russo, Pennington, 1989). https://corporate.jasoncollins.blog/premortem
30. Browne, G. J.; Pitts, M. G. Stopping rule use during information search in design problems. Organizational Behavior and Human Decision Processes, 2004. https://ideas.repec.org/a/eee/jobhdp/v95y2004i2p208-224.html
31. Tsai, C. I.; Klayman, J.; Hastie, R. Effects of amount of information on judgment accuracy and confidence. Organizational Behavior and Human Decision Processes, 2008. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1297347
32. Wikipedia. Expected value of perfect information (on Howard, Information value theory, 1966). https://en.wikipedia.org/wiki/Expected_value_of_perfect_information
33. Venkit, P. N. et al. DeepTRACE: Auditing Deep Research AI Systems. 2025. https://arxiv.org/abs/2509.04499
34. Onweller, H. et al. Cited but Not Verified: Parsing and Evaluating Source Attribution in LLM Deep Research Agents. 2026. https://arxiv.org/abs/2605.06635
35. Huang, J. et al. Large Language Models Cannot Self-Correct Reasoning Yet. ICLR, 2024. https://arxiv.org/abs/2310.01798
36. Zheng, L. et al. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. NeurIPS, 2023. https://arxiv.org/abs/2306.05685
37. Xiong, M. et al. Can LLMs Express Their Uncertainty? ICLR, 2024. https://arxiv.org/abs/2306.13063

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
