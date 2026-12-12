# Strength of the evidence base for idea-generation techniques (cluster questions 1–10)

## 1. Scope and method

- **Cluster:** "Strength of the evidence base", questions 1–10 of the question map at `research/idea-generation/idea-generation-methods-questions.md`. Questions 11–19 belong to a separate report.
- **Purpose:** to support a report on which techniques of idea generation, invention and curiosity to teach an AI agent. Tests on people are the primary layer. Tests on language models are included where they exist, each marked **[LLM]**.
- **Sources:** primary meta-analyses and experiments, read in full text where it could be fetched: Sio & Lortie-Forgues 2024, Haase et al. 2023, Scott et al. 2004, Mullen et al. 1991, Nusbaum et al. 2014, the KU Leuven meta-analyses of testing conditions, Ritter et al. 2020, Hernandez et al. 2012, Shah et al. 2003, Koivisto & Grassini 2023, Girotra et al. 2023, Goes et al. 2023, Si et al. 2024 and 2025, and IDEAFix 2026. Where a figure comes from a secondary report or from a search-result excerpt only, the text says so.
- **Date:** 2026-12-12. Findings about language models are tied to the models named in each study, and a newer model may behave differently.

## 2. Consolidated finding

The often-quoted human figure of about half a standard deviation for creativity training is an upper bound, not a reliable estimate. Most of it comes from small, unregistered studies that test students on divergent-thinking tasks resembling the training exercises. The largest meta-analysis (169 studies) reports g = 0.53. After four corrections for publication bias it falls to 0.29–0.32, which is 39–45 % lower. Among the 19 studies that meet three of four quality criteria it is g = 0.28, and correcting those for bias leaves 0.09–0.13. No study meets all four criteria, and only one was preregistered ([Sio & Lortie-Forgues 2024](https://eprints.whiterose.ac.uk/id/eprint/209749/)).

A competing meta-analysis of adults finds the same g = 0.53 with no detectable bias. Its prediction interval, however, runs from −0.84 to 1.90, so a future study could find a technique harmful ([Haase et al. 2023](https://repository.essex.ac.uk/34344/1/CreativityEnhancementMethods_accepted.pdf)).

Three results matter most for an agent:

1. **A plain instruction does much of the work.** Telling people to be creative, with a definition of what counts as creative, raises originality. Across 38 studies the overall effect is 0.26 and the effect on originality is 0.83, though the originality estimate shows funnel asymmetry. Fluency does not rise. Any technique therefore has to beat this instruction, not a no-treatment control.
2. **A technique's specific content is often not what helps.** Inventive principles picked at random worked as well as principles picked with the TRIZ contradiction matrix ([Du et al. 2015](https://www.cambridge.org/core/journals/design-science/article/review-of-supporting-and-refuting-evidence-for-innovation-engineering-practices/213FA29D4BD75506887B7433655BBF5B)). [LLM] Prompts built from complex methods such as C-K theory or SCAMPER did not necessarily raise novelty beyond simpler prompts ([IDEAFix 2026](https://arxiv.org/abs/2606.00875)).
3. **Rated novelty is the wrong final outcome.** [LLM] LLM research ideas were rated more novel than experts' ideas. After about 100 hours of execution each, they lost significantly more on every shared metric, and the ranking flipped, though the flipped differences were not significant ([Si et al. 2024](https://arxiv.org/abs/2409.04109); [Si et al. 2025](https://arxiv.org/abs/2506.20803)).

On people, the components with the strongest support are cognitive strategies, above all problem identification, together with realistic and ample practice. These are associations across studies, not tests of single techniques. Interactive group brainstorming is contradicted by its own literature: interacting groups produce less than the same number of people working alone. Durability and transfer are barely measured. Only 14 % of training studies ran a delayed post-test. Divergent-thinking scores correlate with real-life achievement at r = .17–.22, and organisational training shows no significant effect on job behaviour (g = 0.34).

## 3. Q1 What counts as evidence, and how to grade a technique

**Finding.** In practice the field takes divergent-thinking (DT) test scores as its evidence. Products, patents and adopted designs are rare as outcomes, and the effect a study reports depends heavily on which outcome it uses. A single scale across designs therefore misleads. Each row of the table should carry its own population, task, outcome and effect size.

- **Dominance of DT tests.** In the 169-study meta-analysis:
  - 137 studies used DT tests, 30 creative problem solving and 29 creative products.
  - 143 of 169 studies (85 %) used a single instrument, and 111 of those 143 (78 %) used a DT test alone ([Sio & Lortie-Forgues 2024](https://eprints.whiterose.ac.uk/id/eprint/209749/), Tables 2–3).
  - Haase et al. likewise report that "the vast majority of studies assessed divergent thinking", and that quality was rarely assessed and "showed almost no enhancement effect" ([Haase et al. 2023](https://repository.essex.ac.uk/34344/1/CreativityEnhancementMethods_accepted.pdf)).
  - None of the meta-analyses read here codes patents or adopted products as outcomes. *No test found* that grades a technique by patents or adoption.
- **The effect depends on the outcome.**
  - In Scott et al., training produced Δ = .84 on problem solving and .75 on DT (90 % CI .56–.93, 37 effect sizes), but only .35 on performance or product criteria (90 % CI .16–.54, n = 16) and .24 on attitudes and behaviour (90 % CI .01–.47, n = 16) ([Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf), Table 1).
  - In organisational training, learning outcomes reach g = 0.73 while on-the-job behaviour reaches g = 0.34, which is not significant ([McKay et al. 2024](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1111/caim.12605?fields=title,abstract,year,authors,venue)).
  - [LLM] For research ideas, rated novelty and executed outcome rank LLM and human ideas in opposite orders (see Q6).
- **Novelty is often scored against the study's own pool.** In the engineering-design tradition, novelty is computed from how rare an idea is within the ideas the participants collected, not against prior art. Hernandez et al. used this formula ([Hernandez et al. 2012](https://peer.asee.org/experimental-assessment-of-triz-effectiveness-in-idea-generation.pdf), §5.3). It is a cheap, internal measure.
- **Cheapest to collect.** The sources document that DT tests dominate but do not measure why. The causes (cost, tradition, the interests of test publishers) are question 11 of the map, which the other dispatch covers.
- **Grading.** Heterogeneity supports grading row by row: I² = 87 % in Sio & Lortie-Forgues and a 95 % prediction interval of −0.58 to 1.63. A test can be graded by four properties: population (students or practitioners), task (toy or real), outcome (DT score, rated product, executed result) and effect size with its interval. A controlled classroom comparison and a practitioner case collection answer different questions. Shah et al. note that lab experiments and whole-method experiments "have opposite ecological and internal validity, but both types are needed" ([Shah et al. 2003](https://web.mit.edu/sloan2/dese/readings/week02/shahHernandezSmith03.pdf), p. 113).

## 4. Q2 Meta-analytic effect sizes and the components that carry them

**Finding.** Three meta-analyses agree on an unadjusted effect near 0.5–0.7 SD. They disagree on publication bias and on which components matter. Cognitive training, and problem identification in particular, has the most consistent support. Instructions to be original raise originality but not fluency. Motivation and attitude outcomes move least.

| Meta-analysis | Studies | Overall effect (interval) | Bias finding |
|--|--|--|--|
| Scott, Leritz & Mumford 2004 | 70 effect sizes (4,210 participants per Sio) | Δ = .68, SE .09, 90 % CI .55–.81; .64 with outliers removed | Fail-safe N = 168, a method Sio et al. report as widely criticised for understating bias |
| Haase, Hanel & Gronau 2023 (adults) | 84 papers, 332 effect sizes, 4,557 participants | g = 0.53, 95 % CI [0.44, 0.61], 95 % PI [−0.84, 1.90] | None detected: Egger z = 1.03, p = .30; trim-and-fill added 0 studies; weight-function adjusted g = 0.55 |
| Sio & Lortie-Forgues 2024 | 169 studies, 844 effect sizes, 18,486 participants, 48 unpublished | g = 0.53, 95 % CI [0.47, 0.59], 95 % PI [−0.58, 1.63] | Strong: published g = 0.58 vs unpublished 0.38 (p = .006); RoBMA BF₁₀ = 64.56; adjusted 0.29–0.32 |

Sources: [Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf), [Haase et al. 2023](https://repository.essex.ac.uk/34344/1/CreativityEnhancementMethods_accepted.pdf), [Sio & Lortie-Forgues 2024](https://eprints.whiterose.ac.uk/id/eprint/209749/).

**Fluency, originality and usefulness.**

- Scott et al. found originality largest (Δ = .81, 90 % CI .56–1.06), then flexibility .75, fluency .67 and elaboration .54.
- Sio & Lortie-Forgues found no difference between fluency, flexibility and originality (86 studies, F = 0.62, p = .540). They state this does not support the claim that training helps originality most.
- Haase et al. found larger effects on fluency and originality than on elaboration and flexibility, and almost none on idea quality.
- The evidence therefore conflicts on originality versus fluency, and usefulness is almost unmeasured.

**Components.**

- **Cognitive strategies.** Scott et al.:
  - A cognitive framework correlated r = .31 (β = .24) with effect size.
  - Among the processes trained, problem identification had the largest weight (r = .37, β = .48), then idea generation (β = .18) and conceptual combination (β = .14).
  - Idea evaluation had a negative weight (β = −.20).
  - Techniques of critical thinking (β = .26), convergent thinking (β = .12) and constraint identification (β = .07) related positively.
  - Imagery, metaphors, expressive activities and "illumination" related negatively (expressive activities r = −.27, illumination β = −.38).
  - These are correlations across about 70 effect sizes with no correction for bias.
  - Sio & Lortie-Forgues confirm the broad contrast: cognitive training beat non-cognitive training (B = 0.40, p = .022), and combined training did too (B = 0.49, p = .012). This holds with standard error and publication status in the model.
  - A companion paper clustering 156 programmes into 11 types found idea-production and cognitive training most effective and imagery training less so ([Scott et al. 2004b, ERIC abstract](https://eric.ed.gov/?id=EJ948814)).
- **Realistic practice.** Realistic practice correlated r = .31 with effect size, and amount of practice r = .24 (β = .32). Applying a general model of creativity rather than an ad hoc set of techniques correlated r = .39 (β = .46) (Scott et al., Table 8).
- **Instructions to be original.** See Q7. Explicit instructions raise originality (0.83) but not fluency (0.02).
- **Motivation and attitude.** These are Scott et al.'s weakest criterion (Δ = .24). Haase et al. found that methods addressing personality were as effective as other methods.
- **Convergent-thinking enhancement.** Haase et al.'s headline that convergent-thinking methods beat divergent ones rests on 11 effect sizes: g = 1.23, 95 % CI [0.14, 2.32], 95 % PI [−1.92, 4.38]. It is too thin to carry a recommendation.

## 5. Q3 Reviews and venues that test methods, and where they call the evidence weakest

**Finding.** The engineering-design and TRIZ communities summarise methods mainly through student experiments and case collections. Their own reviews say controlled evidence is thin. No review from DCC, ICED, ASME IDETC, the ETRIA TRIZ Future Conference or TRIZfest that pools controlled comparisons was found.

- **Shah, Vargas-Hernandez & Smith 2003 (Design Studies)** wrote: "Despite several claims and much anecdotal evidence about the usefulness of these methods, little formal experimental evidence exists currently to indicate that these methods are effective in engineering design." They add that the rules of many methods "seem to have been specified arbitrarily" ([Shah et al. 2003](https://web.mit.edu/sloan2/dese/readings/week02/shahHernandezSmith03.pdf), p. 113). The paper proposed four outcome metrics, quantity, quality, novelty and variety, which later studies adopted.
- **Du, Miller, MacDonald & Gormley 2015 (Design Science)** screened over 1,600 abstracts and more than 300 studies, giving priority to test-versus-control experiments. They note:
  - Most samples were students.
  - Some studies had a single control team. Chulvi et al. 2013 compared TRIZ, SCAMPER, brainstorming and no method with one control team.
  - "Evidence refuting or disproving effectiveness is more difficult to find."
  - The review reports Arlitt et al. 2012 as refuting evidence on the contradiction matrix (see Q5).
  - It reports Daly et al. 2012 as finding that Design Heuristics cards gave more original concepts with a small sample and two judges ([Du et al. 2015](https://www.cambridge.org/core/journals/design-science/article/review-of-supporting-and-refuting-evidence-for-innovation-engineering-practices/213FA29D4BD75506887B7433655BBF5B)).
- **TRIZ Future Conference as a data source.** A 2021 Design Science study of how inventive principles are chosen drew its 161 solutions from 53 TRIZ Future Conference papers (2015–2019), described as a "sample of convenience". It states that "TRIZ has not been developed following the standard procedures of scientific validation" and that the contradiction matrix's "reliability is often questioned" ([Design Science 2021](https://www.cambridge.org/core/journals/design-science/article/process-for-individuating-triz-inventive-principles-deterministic-stochastic-or-domainoriented/81CEAB2A6483D6A7D42010A22F5B9839)). The conference record is mostly applications and cases, not controlled tests.
- **Creativity psychology.** The field's summaries of training are the meta-analyses in Q2. Sio & Lortie-Forgues call its weakest points:
  - publication bias;
  - no active control in 65 % of studies;
  - cluster randomisation analysed at the individual level;
  - 7 % of studies powered for the adjusted effect;
  - 9 replications, 7 of them before 2010;
  - one preregistration;
  - no methodological improvement across 1970–2022.
- **Not retrieved:** handbook chapters (Cambridge Handbook of Creativity), the ICED, DCC and IDETC proceedings as wholes, and TRIZfest proceedings.

## 6. Q4 Split literatures and whose evidence on TRIZ is heard

**Finding (partial).** Fragmentation is acknowledged from inside each field, but no citation study measures how often creativity psychology, engineering invention methodology, Russian-language TRIZ, the philosophy of discovery and AI open-endedness cite one another. The question stays open.

- Hennessey & Amabile's Annual Review abstract reports "a growing fragmentation in the field". It says "investigators in one subfield often seem unaware of advances in another." This was seen only as an abstract excerpt in search results; the publisher page could not be fetched.
- **Evidence of the split in what was read:**
  - In the parts read, none of the three psychology meta-analyses names TRIZ among its training types, techniques or moderators. Scott et al.'s technique list and Sio & Lortie-Forgues's moderators contain no TRIZ entry. Haase et al. give brainstorming, Six Hats and mind-mapping as examples of single-method training.
  - Sio & Lortie-Forgues "only included studies reported in English". Their sample is 97 North American, 39 Asian and 26 European studies, so Russian-language TRIZ-pedagogy studies are excluded by design.
  - Shah et al. describe two traditions: cognitive psychologists' "highly controlled lab experiments" and design theorists' "experiments in simulated design environments".
- **TRIZ's custodians.**
  - The Design Science 2021 article says TRIZ was not developed through standard scientific validation and that attempts at standards such as VDI 4521 are "still insufficient".
  - A 2026 article in the International TRIZ Association's journal, seen only in a search-result excerpt, says expert certification "frequently occurs within closed commercial associations" without external academic oversight. It also calls inflated counts of analysed patents an "illusion of 'infallible empirical statistics'". The PDF could not be read.
  - The questions that fall between communities remain unaddressed here. These include who tests TRIZ under a control group, and who tests discovery heuristics prospectively. See Open questions.

## 7. Q5 Which version of brainstorming and TRIZ was tested

**Finding.** The negative evidence on brainstorming concerns Osborn-style interacting groups compared with nominal groups. The positive evidence on TRIZ concerns a short lecture on the 40 principles and the contradiction matrix, not ARIZ. Where the matrix was tested against random principles, it added nothing. The table should recommend nominal (individual-then-pooled) generation and the inventive principles used as stimuli. Full ARIZ has *no test found*.

**Brainstorming.**

- *Osborn rules in interacting groups versus nominal groups.* Mullen, Johnson & Salas pooled 18 articles with 20 studies, giving 34 quantity tests (2,577 people in 844 groups) and 9 quality tests (638 people in 244 groups). Interacting groups were "significantly less productive than nominal groups, in terms of both quantity and quality." The loss grew with group size, with an experimenter present, and with spoken rather than written contributions.
  - With written contributions, the quality loss vanished (d = −0.08, k = 3).
  - With tape-recorded contributions it was large (d = 2.13, k = 5).
  - Osborn had promised that a group would generate "twice as many ideas" as individuals ([Mullen et al. 1991](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf)).
- *Electronic brainstorming.* DeRosa, Smith & Hantula 2007 reportedly found electronic groups equal to nominal groups overall and better than them only above about eight members. This is a secondary report seen in search results; the article was not fetched.
- *Single-method training that includes brainstorming, Six Hats or mind-mapping* (Haase et al. category): g = 0.61, 95 % CI [0.18, 1.03], k = 48, 95 % PI [−1.43, 2.64]. It is not broken down by technique.
- *Scott et al.:* the use of brainstorming within a training course correlated r = .09 (β = −.03) with effect size.

**TRIZ.**

- *Hernandez, Schmidt & Okudan Kremer 2012 (ASEE), with a 2013 Journal of Mechanical Design version.*
  - Treatment: one PowerPoint lecture plus handouts of "TRIZ principles and Contradiction Matrix".
  - Control: no formal method and no lecture.
  - Samples: 21 control vs 9 TRIZ seniors at UTEP; 20 vs 21 graduate students at Maryland; Penn State teams from 120 students.
  - Task: one design problem (a traffic light that sheds snow), with one ideation session scored. The paper's description of which session was scored is internally inconsistent.
  - Result: TRIZ "improves Variety and Novelty of ideas generated while decreasing the quantity" ([Hernandez et al. 2012](https://peer.asee.org/experimental-assessment-of-triz-effectiveness-in-idea-generation.pdf)).
  - Bounds: passive control, small cells, one task, students, novelty scored within the pool.
- *Arlitt et al. 2012, as reported by Du et al. 2015:* "using the correct TRIZ matrix had no significant advantage of facilitating idea generation over using randomly provided inventive principles."
- *Chulvi et al. 2013, as reported by Du et al. 2015:* TRIZ gave more novel solutions than SCAMPER or no method but fewer than brainstorming, with one control team.
- *What practice uses:* inventive principles are "the most popular TRIZ technique" (Design Science 2021, citing Ilevbare et al. 2013 and Spreafico & Russo 2016). Hernandez et al. note that the contradiction matrix is the part instructors use most.
- *ARIZ, substance–field analysis, laws of evolution:* *no controlled test found* in this pass. The cluster "Systematic invention and its contested record" takes this up.

## 8. Q6 From students in short sessions to experts, months-long work and agents; LLM advantages against stronger baselines

**Finding.** The human training evidence is mostly from children and students in sessions of a few hours, with no months-long research outcome. [LLM] LLM advantages over people hold against average or low-stake human baselines and on rated outcomes. They shrink against the best humans, and they reversed in the one study that executed the ideas.

**People.**

- **Samples:** in Sio & Lortie-Forgues, 68 studies used university students, 59 children in US grades 1–8, 15 preschoolers and 18 non-student adults. The median total training time was 360 minutes and the median duration 21 days. They flag non-student adults as under-represented.
- Haase et al. found that occupational and student samples benefited similarly. Scott et al. had only 3 occupational effect sizes (Δ = 1.41).
- **Real work:** in organisational settings, training effects on job behaviour or transfer were g = 0.34, not significant ([McKay et al. 2024](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1111/caim.12605?fields=title,abstract,year,authors,venue)).
- **Experts:** Linsey et al. 2010, as reported by Du et al. 2015, found that example designs fixated even experienced designers.
- *No test found* of a creativity technique on a research programme lasting months.

**[LLM] Against which human baseline.**

- **Koivisto & Grassini 2023 (Scientific Reports).**
  - Humans: 256 native English speakers on Prolific, paid £2 for about 13 minutes.
  - Models: ChatGPT-3.5, ChatGPT-4 and Copy.Ai, each run in 11 sessions on four Alternate Uses Task objects.
  - Scoring: semantic distance, plus human raters blind to AI involvement.
  - Result: "On average, the AI chatbots outperformed human participants", but "the best human ideas still matched or exceed those of the chatbots" ([Koivisto & Grassini 2023](https://chatgptiseatingtheworld.com/wp-content/uploads/2023/09/Kolvisto-Grassini-study.pdf)). An author correction (2024) revised one analysis.
- **Bellemare-Pepin et al.** compared LLMs with 100,000 humans on the Divergent Association Task. LLMs beat the average human, but the top models "fall short" of highly creative individuals ([arXiv 2405.13012](https://arxiv.org/abs/2405.13012)).
- **Girotra et al. 2023.**
  - Pools: 200 product ideas by students in a pre-LLM product-design course, 100 GPT-4 ideas, and 100 GPT-4 ideas seeded with good examples.
  - Rating: about 20 US college-age mTurk respondents per idea gave five-box purchase intent.
  - Mean purchase probability: 40.4 % (SD 11.2) for students, 46.8 % (SD 10.8) for GPT-4 (+16 %), and 49.3 % (SD 12.0) for GPT-4 with examples (+22 %). The ideas were not built or sold ([Girotra et al. 2023](https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf)).
- **Si, Yang & Hashimoto (ICLR 2025).**
  - Humans: 49 NLP researchers wrote ideas, paid $300 plus a $1,000 bonus for the top 5, spending 5.5 hours on average. 37 of 49 thought of the idea on the spot. They rated their ideas at about the top 43 % of their own past ideas.
  - Reviewers: 79 blind reviewers.
  - Result: AI ideas were rated more novel, 5.64 vs 4.84 (+17 %, p < 0.01). Feasibility did not differ significantly.
  - Of 4,000 seed ideas per topic, only about 200 (5 %) were unique ([Si et al. 2024](https://arxiv.org/html/2409.04109)).
- **Si et al. 2025, execution.**
  - Executors: 43 researchers (19 human ideas, 24 AI ideas), about 103 hours each within three months.
  - Reviews: 181 blind reviews from 58 reviewers.
  - Score change from ideation to execution, AI vs human: novelty −1.05 vs −0.01 (p = .025); excitement −1.76 vs +0.08 (p = .001); effectiveness −1.88 vs −0.05 (p = .003); overall −1.98 vs −0.63 (p = .004).
  - After execution, human ideas scored higher on every metric, e.g. overall 3.97 vs 3.41, but not significantly (p = .175–.586). Scope was limited to NLP prompting topics ([Si et al. 2025](https://arxiv.org/html/2506.20803)).

**Implication.** None of these human baselines is a motivated expert with a stake in the outcome. The one stronger test, execution, removed the LLM advantage. Evidence that carries to an agent therefore needs an outcome beyond rated novelty. This is an inference from the studies above.

## 9. Q7 Active controls, effort and demand

**Finding.** Training compared with an active control did not differ significantly from training compared with an inactive control. Yet a bare instruction to be creative produces a sizeable originality gain by itself. So did random rather than matrix-selected TRIZ principles, and so did simply having more time. The share of training effects that is method rather than goal, effort or demand cannot be estimated from current studies, and it may be large.

- **Active vs inactive control.** 59 of 169 studies (35 %) had an active control. Control type did not moderate effect size (B = −0.06, SE 0.09, p = .489) ([Sio & Lortie-Forgues 2024](https://eprints.whiterose.ac.uk/id/eprint/209749/), Table 8). The authors note that without an active control, "motivation and expectation for improvement" cannot be ruled out.
- **"Be creative" as the natural active control.** First shown by Christensen, Guilford & Wilson in 1957, the effect has been replicated about 20 times (Harrington 1975 among them), according to Nusbaum et al.
  - In Nusbaum, Silvia & Beaty, 141 students each did one task under "be creative" instructions (ideas that are "clever, unusual, interesting, uncommon, humorous, innovative, or different", new rather than remembered, quality over quantity) and one under "be fluent".
  - Creativity ratings rose (b = .169, SE .024, standardised β = .47).
  - Participants gave about 2.1 fewer ideas (β = −.32).
  - Fluid intelligence predicted creativity more strongly under "be creative" ([Nusbaum et al. 2014](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/122043/files/2020/08/2014b_Nusbaum_PACA.pdf)).
- **Meta-analysis of instructions** (Said-Metwaly, Fernández-Castilla, Kyndt & Van den Noortgate; 38 studies, 165 effect sizes):
  - Explicit vs standard instructions: overall 0.26 (p = .03).
  - Originality 0.83 (p = .007); fluency 0.02 (p = .94); flexibility −0.85 (p = .37).
  - Egger's test was significant for originality (t = 8.81, p < .0001), so the originality figure may be inflated.
  - Effects on originality were larger in untimed conditions (1.84 vs 0.49) ([KU Leuven manuscript](https://lirias.kuleuven.be/retrieve/6daaf8fd-8bf9-4045-a86a-832a30c1dc4a)).
- **Time on task.** In the same work's time-limit meta-analysis (12 studies, 57 effect sizes), long limits raised originality but not fluency or flexibility. A technique compared with a control that has less time confounds method with time.
- **Random vs selected stimuli.** Matrix-selected TRIZ principles did no better than random ones (Arlitt et al. 2012, via Du et al. 2015). This points to provocation by any principle, not to the matrix.
- **Demand cues.**
  - Haase et al. found single-session manipulations more effective with a trainer present (g = 0.67 vs 0.38), while trainer presence did not matter for training courses (0.61 vs 0.60).
  - Scott et al. found that criterion tasks similar to the training exercises did not inflate effects (Δ = .63 vs .72).
- **[LLM] Analogue.**
  - IDEAFix tested 5 models (Llama-3.1-70B, Qwen3-30B, Gemini-2.5-Flash, GPT-4o, Grok-4.1-fast) on 81 design briefs in 567 variants: 14,350 prompts, 3 runs each, 25 prompting strategies, embedding metrics only.
  - "All method-inspired prompts significantly outperformed the control prompts."
  - Prompts inspired by complex methods "such as C-K theory or SCAMPER do not necessarily improve the novelty". TRIZ prompts came close to or exceeded the best simple alternatives, and homogenisation persisted across models ([IDEAFix](https://arxiv.org/html/2606.00875.pdf)).
  - In Goes et al. (GPT-4, temperature 0, 5 objects, 5 responses per prompt, GPT-4 grading its own answers 1–5), replacing "common" with "creative" in the prompt raised the mean score from 1.04 to 2.00. A prompt with an expert definition and heuristics reached 2.28 ([Goes et al. 2023](https://kar.kent.ac.uk/101551/1/Pushing_the_Limits_of_GPT_s_Creativity_for_Alternative_Uses_and_Torrence_Tests.pdf)). The judge is the generator, so this is weak evidence.

## 10. Q8 Adequately powered, preregistered, actively controlled trials

**Finding.** In the human creativity-training literature, *no trial was found* that is adequately powered, preregistered and actively controlled. The single preregistered study had a non-randomised passive control, and originality did not improve. Scott et al.'s finer ranking of training types has not been re-tested under bias adjustment. Only its coarse cognitive-versus-non-cognitive contrast survives.

- **Quality criteria.** Sio & Lortie-Forgues used four: individual randomisation, an active control, a pretest, and power to detect 0.3 SD.
  - No study met all four.
  - The 19 studies (11 %) meeting three gave g = 0.28, 95 % CI [0.15, 0.42], 95 % PI [−0.36, 0.92]. That is 47 % below the overall 0.53. Bias adjustment lowered it to 0.09–0.13, which is 75–83 % below.
  - 30 % of studies had 80 % power for d = 0.53, and 5–7 % for d = 0.29–0.32.
  - Only 1 of 82 individually randomised studies reached N = 350.
  - Of 72 verbal-DT studies, 29 reported only some of fluency, flexibility and originality, which the authors read as suggestive of selective reporting.
- **The one preregistered study.** Ritter, Gu, Crijns & Biekens 2020 (PLoS ONE, osf.io/znw5h):
  - Design: an "Applied Creativity" course of about 140 hours over two semesters. 198 students were recruited (133 training, 65 control) and 78 analysed (57 vs 21). The control was non-enrolled students, not randomised.
  - Fluency rose (interaction F(2,152) = 7.62, ηp² = .092), and so did flexibility (ηp² = .086).
  - Originality did not change (F = 0.023, p = .977), and rated usefulness fell from 3.85 to 3.16. There was no follow-up ([Ritter et al. 2020](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0229773)).
- **Haase et al.'s contrary bias result** (no bias, adjusted g = 0.55) comes from a different set: adult studies, more than half single-session manipulations such as meditation or drugs. Sio & Lortie-Forgues excluded it for that reason. Their direct comparison with 48 unpublished studies (g = 0.38 vs 0.58 published) is the stronger test of bias for training.
- **Scott's ranking.** Sio & Lortie-Forgues confirm that cognitive and combined training beat non-cognitive training after controlling for standard error and publication status. The 17 most precise studies (Top10 %, g = 0.30, 95 % CI [0.09, 0.50]) were all cognitive. Scott's finding that originality gains most, and its pretest moderator (posttest-only Δ 1.01 vs pre–post .54), did not replicate.
- **[LLM].** *No preregistered test found* of a prompting technique for idea generation against an active prompt control with human or executed outcomes. IDEAFix is large (14,350 prompts × 5 models × 3 runs) but uses embedding metrics. Si et al. use blind expert review and execution but test one ideation agent, not a technique.

## 11. Q9 Durability of gains, and skill versus priming

**Finding.** Durability is rarely measured. Where it is, results conflict: one adult meta-analysis shows persistence, while an organisational meta-analysis shows the effect roughly halving after a delay. The way effects fade cannot yet tell a taught skill from a primed mode, because single-session manipulations are never followed up for long or repeated.

- Only 23 of 169 studies (14 %) used a delayed post-test. Post-test timing did not moderate effects (8 days or longer: B = −0.13, p = .397, 8 studies) ([Sio & Lortie-Forgues 2024](https://eprints.whiterose.ac.uk/id/eprint/209749/)).
- In Haase et al., same-day effects (g = 0.45, k = 233) and later ones (0.56, k = 89) did not differ.
  - Training measured after more than 100 days gave g = 0.74, 95 % CI [0.44, 1.06], k = 28, 95 % PI [−0.69, 2.55].
  - "No manipulation study employed a follow-up measurement with such a delay", and no manipulation study used repeated exposure.
- **Organisational training.** Delayed assessment gave a smaller effect than immediate assessment (McKay et al. 2024 abstract, confirmed via Semantic Scholar). A search-result excerpt of the abstract gives the values as g = 0.40 vs 0.86, a 53 % drop.
- In Ritter et al. 2020, gains in fluency and flexibility plateaued after the first semester, with no follow-up.
- **[LLM-adjacent, people].** In two preregistered experiments with 1,100 people, LLM assistance gave short-term boosts during assisted tasks but "may inadvertently hinder independent creative performance" afterwards ([arXiv 2410.03703](https://arxiv.org/abs/2410.03703)).
- **For an agent (inference).** A model carries no state between sessions unless its context does. The human layer that maps onto in-context instruction is single-session manipulation and explicit instruction, not multi-week courses. Durability for an agent is a question of whether the instruction is present in every session, which no human study tests.

## 12. Q10 Transfer beyond divergent-thinking tests

**Finding.** Gains are measured mostly on tasks like the training. DT tests predict real achievement weakly, and transfer to products and job behaviour is smaller, or absent where measured.

- **Divergent thinking and real achievement.**
  - Kim 2008: r = .216 between DT scores and creative achievement across 27 studies (47,197 participants), against r = .167 for IQ across 17 studies ([ERIC abstract](https://eric.ed.gov/?id=EJ894235)).
  - Said-Metwaly et al. 2022: r = .17 across 70 studies, as reported by Sio & Lortie-Forgues.
- **Single-measure studies.** 78 % of single-measure studies used only DT. Scott et al. found that studies with a single dependent variable showed Δ = .11, against .76 with several (Table 4).
- **Transfer within training studies.**
  - Haase et al. report positive effects for assessments not trained directly, with trainings beating manipulations there (B = .18, p = .03), but "almost no" effect on idea quality.
  - Ritter et al. 2020 found transfer to the Remote Associates Test (ηp² = .045). There was none to idea selection, and usefulness fell.
- **Products and jobs.** Scott et al.: performance criteria Δ = .35 vs DT .75. McKay et al.: job behaviour g = 0.34, not significant.
- **[LLM].** Rated novelty did not transfer to executed quality (Si et al. 2025, Q6). The Scientific Reports version of Bellemare-Pepin et al. reports that the Divergent Association Task tracked creative-writing performance across LLMs, as convergent validity across tasks; this was seen only in a search-result excerpt. *No test found* linking an LLM's AUT or DAT score to inventions or adopted designs.

## 13. Test register: every technique this cluster touches

"People" is the primary evidence layer. Each entry gives design, sample, comparison, result and bounds, or *no test found*.

| Technique | Test on people | [LLM] test |
|--|--|--|
| Creativity training packages (overall) | Meta-analysis, 169 studies, mostly students; g = 0.53 → 0.29–0.32 after bias correction → 0.09–0.13 in higher-quality studies (Sio 2024) | No test found |
| Cognitive-strategy training (problem identification, conceptual combination) | Moderator analyses: cognitive vs non-cognitive B = 0.40, p = .022 (Sio); problem identification β = .48 across 70 effect sizes (Scott); correlational, no single-technique trial | No test found |
| Idea evaluation inside training | Negative weight β = −.20 overall; positive for problem-solving criteria r = .51, negative for performance r = −.39 (Scott) | No test found in this cluster |
| Critical/convergent thinking, constraint identification | β = .26 / .12 / .07 (Scott); convergent methods g = 1.23 [0.14, 2.32], k = 11 (Haase) | No test found |
| Imagery, metaphors, expressive activities | Negative correlations with effect size (Scott); imagery training less effective (Scott 2004b) | No test found |
| Explicit "be creative" / quality-over-quantity instruction | Within-person, n = 141 students, vs "be fluent": β = .47 creativity, about 2.1 fewer ideas (Nusbaum 2014); 38-study meta-analysis: 0.26 overall, 0.83 originality with funnel asymmetry, 0.02 fluency | GPT-4 self-graded AUT 1.04 → 2.00 (Goes 2023); method prompts beat control prompts on embedding metrics (IDEAFix 2026) |
| Longer time on task | 12-study meta-analysis: long limits raise originality, not fluency | No test found (Si 2024: about 5 % unique among 4,000 samples, so more sampling saturates) |
| Osborn-style interacting brainstorming | Contradicted: 20 studies, interacting < nominal groups on quantity and quality (Mullen 1991) | No test found in this cluster (multi-agent ideation is a separate cluster) |
| Nominal-group generation (alone, then pool) | Supported as the comparison condition that wins in Mullen 1991; quality loss absent with written contributions (d = −0.08, k = 3) | No test found in this cluster |
| Electronic brainstorming | Equal to nominal groups overall, better above about 8 members (DeRosa 2007, secondary report only) | No test found |
| Single-method training (brainstorming, Six Hats, mind-mapping) | Pooled g = 0.61 [0.18, 1.03], k = 48, PI [−1.43, 2.64] (Haase); no technique-level split | Six Hats in multi-agent discussion: not verified in this pass |
| SCAMPER | Chulvi 2013 (via Du 2015): less novel than TRIZ, one control team | IDEAFix: does not necessarily improve novelty over simpler prompts |
| C-K theory, Design Thinking prompts | No test found in this pass | IDEAFix: C-K does not necessarily improve novelty; Design Thinking not among top performers |
| TRIZ: principles + contradiction matrix (lecture) | Passive control, 9–21 students per cell, one task: novelty and variety up, quantity down (Hernandez 2012) | IDEAFix: TRIZ prompts close to or above the best alternatives on embedding novelty |
| TRIZ: matrix-selected vs random principles | No significant advantage for the matrix (Arlitt 2012, via Du 2015) | No test found |
| Full ARIZ, substance–field analysis, laws of evolution | No test found | No test found |
| Design Heuristics cards | Freshman engineers, cards vs none, more original (Daly 2012, via Du 2015; small sample, two judges) | No test found |
| Few-shot examples of highly rated ideas | Fixation from examples even in experienced designers (Linsey 2010, via Du 2015) | GPT-4 seeded with good ideas: purchase intent 49.3 % vs 46.8 % unseeded (Girotra 2023) |
| Chain-of-thought prompting for idea diversity | No human analogue tested | GPT-4, product ideas: highest diversity among prompts tested, close to human groups (Meincke et al. 2024, abstract) |
| Human re-ranking of LLM ideas | No test found in this cluster | AI ideas + human rerank novelty 5.81 vs human 4.84 (Si 2024); LLM and human rankings overlapped on 17 of 49 ideas |
| Meditation, cultural exposure | g = 0.66 each, k = 19 and 8 (Haase) | No agent analogue; not applicable |
| Cognitive drugs | g = 0.10 [−0.08, 0.29], k = 20, not significant (Haase) | Not applicable |

## 14. Open questions / further work

- **Q4, the citation split,** is unmeasured. A co-citation analysis across Creativity Research Journal, Design Studies, the Journal of Mechanical Design, the TRIZ Future Conference and AI open-endedness venues would answer it. Hennessey & Amabile's statement was seen only as an abstract excerpt.
- **Russian-language TRIZ evidence** (eLIBRARY, CyberLeninka, dissertation abstracts) was not searched. Sio & Lortie-Forgues exclude non-English studies, so the Russian TRIZ-pedagogy record is absent from the human layer above.
- **Venue-level summaries** (DCC, ICED, ASME IDETC, ETRIA TFC, TRIZfest) and handbook chapters were not retrieved. The Arlitt et al. and Chulvi et al. results are known here only through Du et al. 2015.
- **Acar, Runco & Park 2020** (meta-analysis of instructions) was identified, but its numbers were not seen in a fetched source and are not reported.
- **No preregistered, powered, actively controlled trial** of any creativity technique was found, on people or on models. An actively controlled agent test would compare technique-prompt against "be creative"-prompt against neutral prompt at equal tokens, with blind expert ratings and an execution outcome. It would fill the gap for agents directly.
- **No study measures how fast single-session instructions fade** or whether repeating them sustains the effect. This is the question that bears most directly on an agent.
- **No test of a technique on a months-long research outcome,** apart from the ideation–execution study of one LLM ideation agent, which tested no technique.

## 15. Sources

- Sio, U. N., & Lortie-Forgues, H. (2024). *Psychological Bulletin*, 150(5), 554–585. https://eprints.whiterose.ac.uk/id/eprint/209749/
- Haase, J., Hanel, P. H. P., & Gronau, N. (2023). *Psychology of Aesthetics, Creativity, and the Arts*. https://repository.essex.ac.uk/34344/1/CreativityEnhancementMethods_accepted.pdf
- Scott, G., Leritz, L. E., & Mumford, M. D. (2004). *Creativity Research Journal*, 16, 361–388. http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf
- Scott, Leritz & Mumford (2004b). Types of creativity training. *Journal of Creative Behavior*. https://eric.ed.gov/?id=EJ948814
- McKay, A. S., Reiter-Palmon, R., Coombes, S. M. T., & Coombs, J. E. (2024). *Creativity and Innovation Management*, 33(4). https://api.semanticscholar.org/graph/v1/paper/DOI:10.1111/caim.12605?fields=title,abstract,year,authors,venue
- Nusbaum, E. C., Silvia, P. J., & Beaty, R. E. (2014). *PACA*. https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/122043/files/2020/08/2014b_Nusbaum_PACA.pdf
- Said-Metwaly, S., Fernández-Castilla, B., Kyndt, E., & Van den Noortgate, W. Testing conditions and creative performance. https://lirias.kuleuven.be/retrieve/6daaf8fd-8bf9-4045-a86a-832a30c1dc4a
- Kim, K. H. (2008). *Journal of Creative Behavior*, 42, 106–130. https://eric.ed.gov/?id=EJ894235
- Ritter, S. M., Gu, X., Crijns, M., & Biekens, P. (2020). *PLoS ONE*, 15(3), e0229773. https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0229773
- Mullen, B., Johnson, C., & Salas, E. (1991). *Basic and Applied Social Psychology*, 12(1), 3–23. https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf
- Du, P., Miller, C., MacDonald, E., & Gormley, P. (2015). *Design Science*, 1, e5. https://www.cambridge.org/core/journals/design-science/article/review-of-supporting-and-refuting-evidence-for-innovation-engineering-practices/213FA29D4BD75506887B7433655BBF5B
- Hernandez, N. V., Schmidt, L. C., & Okudan Kremer, G. E. (2012). ASEE AC 2012-4512. https://peer.asee.org/experimental-assessment-of-triz-effectiveness-in-idea-generation.pdf
- Shah, J. J., Vargas-Hernandez, N., & Smith, S. M. (2003). *Design Studies*, 24, 111–134. https://web.mit.edu/sloan2/dese/readings/week02/shahHernandezSmith03.pdf
- The process for individuating TRIZ Inventive Principles (2021). *Design Science*. https://www.cambridge.org/core/journals/design-science/article/process-for-individuating-triz-inventive-principles-deterministic-stochastic-or-domainoriented/81CEAB2A6483D6A7D42010A22F5B9839
- Koivisto, M., & Grassini, S. (2023). *Scientific Reports*, 13, 13601. https://chatgptiseatingtheworld.com/wp-content/uploads/2023/09/Kolvisto-Grassini-study.pdf
- Bellemare-Pepin et al. Divergent creativity in humans and large language models. https://arxiv.org/abs/2405.13012
- Girotra, K., Meincke, L., Terwiesch, C., & Ulrich, K. T. (2023). Ideas are dimes a dozen. https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf
- Meincke, L., Mollick, E. R., & Terwiesch, C. (2024). Prompting diverse ideas. https://arxiv.org/abs/2402.01727
- Si, C., Yang, D., & Hashimoto, T. (2024). Can LLMs generate novel research ideas? https://arxiv.org/html/2409.04109
- Si, C., et al. (2025). The ideation–execution gap. https://arxiv.org/html/2506.20803
- Goes, F., Volpe, M., Sawicki, P., Grześ, M., & Watson, J. (2023). ICCC 2023. https://kar.kent.ac.uk/101551/1/Pushing_the_Limits_of_GPT_s_Creativity_for_Alternative_Uses_and_Torrence_Tests.pdf
- Carichon, F., Sharma, S., Girard, M., Rampa, R., & Farnadi, G. (2026). IDEAFix. https://arxiv.org/abs/2606.00875 and https://arxiv.org/html/2606.00875.pdf
- Human creativity in the age of LLMs: randomized experiments on divergent and convergent thinking. https://arxiv.org/abs/2410.03703

## 16. Candidate techniques

Each entry gives the test on people, the test on language models, the technique as one instruction to an agent, and the outcome that would refute its usefulness for an agent.

**1. Explicit creativity goal with a definition (be creative, quality over quantity, new rather than remembered)**

- *People:*
  - Within-person experiment, 141 students, "be creative" vs "be fluent" on the Alternate Uses Task: creativity ratings β = .47, about 2.1 fewer ideas (β = −.32).
  - Meta-analysis of 38 studies: 0.26 overall, 0.83 on originality (funnel asymmetry, so likely inflated), 0.02 on fluency.
  - Bounds: mostly students, toy tasks, same-session measurement.
- *Language models:* GPT-4, 5 objects × 5 responses, self-graded 1–5: 1.04 → 2.00 when "common" became "creative", and 2.28 with an expert definition (Goes 2023; judge is the generator). In IDEAFix, all method prompts beat control prompts on embedding novelty and diversity (5 models, 14,350 prompts).
- *Instruction:* "Before generating, set the goal as ideas that are uncommon, remote and clever and that you have not seen before. Prefer fewer strong ideas to many weak ones."
- *Refuted for an agent if* blind expert ratings or execution outcomes show no gain over a neutral prompt for the same model and token budget, or if feasibility or usefulness fall enough that fewer ideas survive testing.

**2. Problem identification before generation (part of cognitive-strategy training)**

- *People:* across 70 effect sizes, problem identification had the largest weight among trained processes (r = .37, β = .48). Cognitive training beat non-cognitive training in the 169-study meta-analysis (B = 0.40, p = .022). These are correlations and moderators, not a single-technique trial, and the overall effect is bias-sensitive (0.53 → 0.29–0.32).
- *Language models:* none found.
- *Instruction:* "Before proposing solutions, write at least two different statements of the problem, with what is given, what is wanted and what constrains it. Generate against the statement that exposes the real constraint."
- *Refuted for an agent if,* in an ablation with equal tokens, the pipeline with the problem-statement step yields no better blind-rated or executed ideas than the same pipeline without it.

**3. Analytic techniques over expressive ones: critical thinking, constraint identification, convergent checks**

- *People:* across 70 effect sizes, critical thinking β = .26, convergent thinking β = .12 and constraint identification β = .07 related positively to training effects. Imagery, metaphors and expressive activities related negatively. Convergent-thinking enhancement gave g = 1.23 [0.14, 2.32] on only 11 effect sizes (PI −1.92 to 4.38). Evidence is correlational and thin.
- *Language models:* none found.
- *Instruction:* "For each candidate idea, name the binding constraint it must satisfy and the weakest assumption it rests on, before elaborating it."
- *Refuted for an agent if* adding the constraint and assumption step lowers originality without raising the share of ideas that pass an external check, compared with generation without it.

**4. Independent generation before pooling (nominal group), not interactive brainstorming**

- *People:* meta-analysis of 20 studies (34 quantity tests, 2,577 people; 9 quality tests, 638 people). Interacting groups produced less than nominal groups on quantity and quality. The loss grew with group size and was absent for quality when contributions were written (d = −0.08, k = 3). Electronic brainstorming matched nominal groups overall (secondary report).
- *Language models:* none found in this cluster. Multi-agent ideation is covered by the map's collaboration cluster, question 5.
- *Instruction:* "When several sub-agents or samples generate ideas, have each generate independently without seeing the others. Pool and deduplicate only afterwards."
- *Refuted for an agent if,* at equal size and token budget, independent samples yield no more non-redundant ideas and no better top ideas than agents that see one another's ideas while generating.

**5. Inventive principles as provocation (TRIZ principles, contradiction stated, matrix optional)**

- *People:*
  - Hernandez et al. 2012: one lecture on the principles and the matrix vs no method, 9–21 students per cell plus 120 in teams, one task. Novelty and variety rose and quantity fell. Passive control.
  - Arlitt et al. 2012, via Du et al. 2015: matrix-selected principles were no better than random ones.
  - ARIZ: no test found.
- *Language models:* IDEAFix (5 models, embedding metrics): TRIZ-inspired prompts came close to or exceeded the best alternatives on novelty, while C-K and SCAMPER did not necessarily help. No blind human ratings.
- *Instruction:* "When an improvement in one property worsens another, state that contradiction in one sentence. Then apply three inventive principles drawn at random from the 40 and develop one idea per principle."
- *Refuted for an agent if* principle-driven prompts do no better under blind expert rating than prompts with an equal number of random unrelated stimulus words, or no better than the plain creativity goal of candidate 1.

**6. Generating past the obvious, with longer runs on one problem**

- *People:* meta-analysis of 12 studies (57 effect sizes): longer time limits raised originality but not fluency or flexibility. Explicit instructions helped originality more in untimed conditions (1.84 vs 0.49).
- *Language models:* GPT-4 pushed with successive turns asking for better answers rose from a self-graded 2.28 to 3.74 (Goes 2023; self-judged). Against this, about 5 % of 4,000 sampled research ideas were unique (Si 2024), so more sampling saturates.
- *Instruction:* "Do not stop at the first ideas. After the first batch, ask what an expert would find obvious in it, set those aside, and generate a second batch that avoids them."
- *Refuted for an agent if* ideas from later batches are not rated more original than first-batch ideas in blind review, or if most later ideas duplicate earlier ones.

**7. Few-shot exemplars of highly rated ideas (left open)**

- *People:* examples fixate designers, even experienced ones (Linsey 2010, via Du 2015). This is evidence against.
- *Language models:* GPT-4 seeded with good ideas reached a mean purchase intent of 49.3 % vs 46.8 % unseeded and 40.4 % for student ideas, with about 20 mTurk raters per idea and no built product (Girotra 2023). Novelty and diversity under seeding were not reported.
- *Instruction:* "If you have examples of ideas that were judged good, read them for the qualities that made them good. Do not reuse their content."
- *Refuted for an agent if* seeded runs raise mean ratings but lower the diversity or novelty of the set, or the quality of the best idea, compared with unseeded runs.

**8. Stepwise (chain-of-thought) generation of many distinct ideas (left open)**

- *People:* no human analogue tested.
- *Language models:* GPT-4, product ideas: chain-of-thought gave the highest diversity of the prompts evaluated, close to groups of people (Meincke, Mollick & Terwiesch 2024; abstract-level numbers only).
- *Instruction:* "Generate ideas one at a time. Before each new one, state in a phrase how it differs from all previous ones."
- *Refuted for an agent if* the diversity gain does not appear under human judgement of distinctness, or if the top ideas are no better than those from a single-shot list.

**9. Outcome-based selection over rated novelty (left open; a criterion for every row)**

- *People:* DT scores predict real achievement at r = .17–.22, and job-behaviour transfer of training is g = 0.34 (not significant).
- *Language models:* LLM research ideas rated more novel (5.64 vs 4.84) lost significantly more after about 103 hours of execution (overall −1.98 vs −0.63, p = .004). The best LLM judge agreed with human reviewers 53.3 % of the time, against 56.1 % between humans (Si 2024; 2025).
- *Instruction:* "Judge a generated idea by the result of the cheapest test that could fail it, not by how novel it reads. Record which technique produced each idea that passed."
- *Refuted for an agent if,* across tasks, ideas ranked by cheap tests fare no better on later execution than ideas ranked by rated novelty.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route researches questions 1–10 of the map's "Strength of the evidence base" cluster as dispatched -->
<!-- COMPLETE -->
