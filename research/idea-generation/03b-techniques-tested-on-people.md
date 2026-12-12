# Boundary conditions of techniques tested on people — questions 11 to 20

This report covers questions 11 to 20 of the cluster "Boundary conditions of techniques tested on people" in the question map `research/idea-generation/idea-generation-methods-questions.md`. A separate report covers questions 1 to 10. The research was done on 2026-12-12. Tests on people are the main evidence. Tests on language models are included wherever they exist and are labelled **[LLM]**. Bracketed numbers refer to the list in § 14. Most figures come from the full text, and § 14 marks any source read only through its abstract or through another text. The report closes with § 15, Candidate techniques.

## 1. Consolidated finding

The tested record behind these ten questions is thin. It consists mostly of short sessions with students, and in several places it runs against the practice that cites it. Six findings carry the cluster.

1. **The best distance for an analogy source is not settled.**
   - In people:
     - An experiment with 153 engineering students found that far-field patents raised mean novelty over near-field patents, d = 0.56. Neither kind of example beat the no-example control, and only far, uncommon examples did, d = 1.14 [1].
     - A near-replication with the same design problem and 72 students found that far stimuli lowered the novelty of the best idea, d = −0.82 against near stimuli [2].
     - A field study of 707 concepts on OpenIDEO found that concepts citing nearer sources were more likely to be shortlisted, B = −0.33 in log-odds [3].
   - **[LLM]** Seven models gained nothing on average from a cross-domain source. The two best gained only when the source was remote, b = 0.12 to 0.24 [5].
2. **Models move the human bottleneck in analogy rather than remove it.**
   - People who read an analogous story solved the target problem about 30% of the time without a hint and about 75% with one [4].
   - **[LLM]** Models produce relational analogies on request, and a relational-analogy step raised judged novelty [6]. But when a structurally analogous story competes with a surface-similar story, GPT-4 picks the right one 29.1% of the time; people pick it 91.4% of the time [20].
   - The bottleneck therefore shifts from retrieving an analogue to choosing one and checking it.
3. **Examples fixate people. Whether search results fixate an agent is untested.**
   - In people:
     - Flawed examples are copied even by people told to avoid them [11], although instructions to avoid them reduced the copying in another study [12].
     - Images from an AI image generator raised fixation in a 60-person experiment [15].
   - **[LLM]**
     - A model's own earlier ideas constrain its later ones, and chain-of-thought prompting reduces this [16].
     - Retrieval raised the share of ideas that match later published work from 42% to 81% [17].
     - Agents' ideas stay closer to their starting literature than later human work does [18].
   - No study compares an agent that generates before reading search results with one that reads first.
4. **Problem finding goes with creativity, but changing it has not been shown to raise creativity.**
   - Across 40 studies, problem finding correlates with creativity at r = .22 [22].
   - Making teams construct the problem first gave a marginal gain in originality, p = .078 [23].
   - No test on models was found.
5. **Reformulation rules used by institutions are untested as procedures.**
   - The European Patent Office requires the problem to be restated against the closest prior art and without pointers to the solution [24], but no test of that procedure was found.
   - In hindsight experiments, a jury warning about hindsight bias left 66% judging an invention obvious, against 76% with no warning. Only 24% judged it obvious without knowing the solution [25].
6. **Asking for more alternatives widens the list without improving accuracy. Content that contains the right alternative helps.**
   - A generic prompt to list and rank all diagnoses left accuracy at 0.53, against 0.49 for controls. A checklist that contained the correct diagnosis raised accuracy to 0.75, and one that lacked it gave 0.43 [37].
   - A checklist used by physicians nearly doubled the number of diagnoses considered, 6.5 against 3.4, without a significant drop in errors, 11.2% against 17.8% [36].
   - Training intelligence analysts in the analysis of competing hypotheses gave no clear gain [38].
   - The pre-mortem lowers confidence in a plan, d = .81 [39]. No source read here reports with numbers how it affects accuracy against what later happened.
   - **[LLM]** A model's differential diagnosis reached top-10 accuracy of 59.1%, against 33.6% for unassisted clinicians [42].

For an agent, the evidence favours two kinds of technique: those that bring new content or relational structure into the context, and those that order the work so that ideas are generated before exposure to examples. It favours them over instructions that only ask the agent to think more broadly. Few of these techniques have been tested on a model against a matched baseline: the analogy, fixation, clarification and diagnosis studies marked [LLM] below are the exceptions.

## 2. Scope and method

- **Questions:** 11 to 20 of the cluster, taken in the map's order. Each section opens with the consolidated finding for its question, then gives the evidence.
- **Search:** in English, using both the map's phrasing and the canonical names of the fields (design-by-analogy, design fixation, problem construction, inventive step, diagnostic checklist, analysis of competing hypotheses, goal drift, underspecification).
- **Earlier report:** the report of 2026-11-22 on the discovering-subtopics skill [45] was handed over as "start only". Its sources served as starting points, and every figure used here was read again from the source in this run.
- **Test descriptions:** each test is given by its design, sample, comparison, result with its number, and bounds. Where no test was found, the section says "no test found".
- **Model results** carry the model names and dates their sources give. They may not hold for later models.

## 3. Q11 — Distance of an analogy source

**Finding.** The question is not settled.

- In people, one well-powered experiment favours far, uncommon sources [1]. A near-replication with the same problem finds far sources harmful [2]. A field study of hundreds of concepts finds nearer sources better [3].
- Fu and colleagues propose that the effect of distance is curvilinear, with a point past which a source is "too far" [2]. No study has located that point.
- **[LLM]** Distance helps only the strongest models, and only at the far end [5]. A relational-analogy step raises judged novelty at some cost in judged reasonableness [6].
- An LLM supplies analogies on request, which removes the human retrieval bottleneck. It leaves the choice and checking of the analogy as the open step (§ 6).

**Evidence in people.**

- **Chan, Fu, Schunn, Cagan, Wood and Kotovsky (2011) [1].**
  - Design: 153 students, mostly senior mechanical-engineering undergraduates at two US universities, worked on one problem: a low-cost device to harvest energy from human motion. There were eight example conditions (distance × commonness × modality, using US patents) and a no-example control of 24. Ideation ran in three 10-minute phases, with the examples given in the second.
  - Quantity: far-field examples gave fewer concepts than near-field ones, 3.45 against 4.48 (p < .05, d = −0.30).
  - Novelty: far-field examples gave higher mean novelty, 0.91 against 0.86 (p < .05, d = 0.56), and higher maximum novelty (d = 0.56). Neither far nor near examples differed significantly from the control on either measure.
  - Quality: distance had no effect on mean or maximum quality. Far examples did raise the spread of quality, a standard deviation of 0.10 against 0.06 for near (d = 0.64) and 0.05 for the control (d = 0.78).
  - Far and uncommon combined: this was the only combination that beat the control on novelty, d = 1.14 for the mean and 1.29 for the maximum (Dunnett test).
  - Bounds the authors state: one design problem, student participants, the earliest phase of ideation only, and concepts too sketchy to judge feasibility.
- **Fu, Chan, Cagan, Kotovsky, Schunn and Wood (2013) [2].**
  - Design: the same design problem, with 72 participants at the University of Texas (70 analysed), 24 each in near, far and control. Near patents lay 0 or 1 node from the problem in a patent structure built with latent semantic analysis; far patents lay 3 nodes away.
  - Novelty: far stimuli gave a lower maximum novelty than near stimuli (d = −0.82, p = .02) and than the control (d = −0.91, p = .008). The effect on mean novelty was not significant, F(2,61) = 1.626, p = .20.
  - Quality: far stimuli gave a lower maximum quality than near stimuli (d = −0.76, p = .02).
  - Relevance: participants rated the far stimuli as less relevant, F(1,44) = 4.72, p = .035.
  - The authors conclude that "near" and "far" are relative terms, and that a source can be too far.
- **Chan, Dow and Schunn (2015) [3].**
  - Data: 12 completed OpenIDEO challenges with 2,341 concepts, of which 707 concepts by 357 authors cited at least one of 2,245 inspirations; 110 of these were shortlisted by an expert panel.
  - Distance measure: cosine distance from a 400-topic LDA model. It correlated r = 0.51 with trained raters' similarity judgments.
  - Result: a one-unit increase in the maximum distance of cited sources lowered the log-odds of shortlisting by 0.33 (95% CI −0.60 to −0.06). For the mean distance the figure was 0.40 (CI −0.71 to −0.09). The slope did not vary between challenges, χ²(2) = 0.05, p = .49.
  - Bounds: only explicitly cited sources were counted, and novelty was not scored apart from shortlisting.
  - The authors' review notes that most earlier experiments had 12 or fewer participants per cell. Only four had 18 or more, and those four split evenly for and against far sources [3].
- **Spontaneous transfer.** Gick and Holyoak's 1983 paper summarises their 1980 work on the radiation problem [4]:
  - With a hint to use a prior story, about 75% produced the convergence solution, against fewer than 10% of controls without the story.
  - Without the hint, about 30% did.
  - The authors conclude that only a third or fewer of those who could apply the analogy noticed it unprompted.

**Evidence in models [LLM].**

- **Liu, Dubova, Conklin, Harada and Griffiths (2026, preprint v3) [5].**
  - Design: 140 people and seven models (o3, Claude-Sonnet-4, gpt-4o, gemini-2.5-pro, deepseek-v3, Llama-3.3-70b, Qwen2.5-72B) designed product features from a random source among 26 objects, or from an unmet user need. 1,002 lay raters scored 2,800 ideas, about 10 raters per idea.
  - Humans gained from the cross-domain source, mean originality 2.93 against 2.57 (b = 0.36, p < .001).
  - Distance raised originality in both humans (β = .10) and models (β = .18).
  - The models showed no reliable overall benefit. For o3 and Claude-Sonnet-4, the source left originality unchanged over all pairings (b = 0.02, p = .64). It raised originality on the more distant half (b = 0.12, p = .029) and the most distant tenth (b = 0.24, p = .024).
  - Originality and feasibility correlated at r = −0.74.
  - Single-author coding placed human ideas near the surface end of a surface-to-structure scale and model ideas near the structural end.
  - Bounds the authors state: one-shot ideation, lay judges, and one coder for the structure scale.
- **Shen, Druckmann and Zou (2026, preprint) [6].**
  - Design: 50 biomedical research problems; Claude Sonnet 4.5, GPT-5.2 and Gemini 3 Flash at temperature 1.0. Three settings: no domain constraint; a cross-domain setting; and a relational-analogy setting, which generates analogies to problems in other domains that share the problem's relational structure and uses them to search for solutions.
  - Novelty judging: a Claude Sonnet 4.5 judge compared each solution with the top 10 retrieved papers. The judge's scores correlated with human novelty ratings at ρ ≈ 0.36 to 0.43.
  - Results, share judged novel:

    | Model | No domain | Cross-domain | Relational analogy |
    |--|--|--|--|
    | Claude | 1.6% | 21.6% | 50.4% |
    | GPT | 8.8% | 27.2% | 58.8% |
    | Gemini | 8.6% | 37.9% | 68.8% |

  - Human check: four biomedical AI researchers compared 50 pairs. They judged the analogy solution more novel in 78% of pairs (κ = 0.445). They judged 67% of the analogy solutions reasonable (κ = 0.155), against 86% of the cross-domain ones (κ = 0.416).
- **Choi and Song (2026, preprint) [7].** In an ML-research setting, seeds retrieved across domains won more novelty comparisons than no retrieval or same-domain seeds. They did not differ significantly from a random diverse-seed control. The authors conclude that such systems benefit from diverse exposure but "do not yet reliably exploit the semantic reason particular seeds were retrieved".

**How an agent should choose the source field.**

- In the report's reading, two findings favour drawing from purpose-matched, mechanism-distant, uncommon sources at a distance the agent can still map, rather than from the farthest field available: the field data favour nearer sources [3], and far sources help models only at the extreme [5].
- Retrieving by shared purpose and differing mechanism is the one selection rule with a controlled test in people (§ 6, [19]).

## 4. Q12 — Analogies in working laboratories

**Finding.**

- Dunbar's in vivo studies found that working molecular biologists and immunologists used analogies often, 3 to 15 in a one-hour lab meeting [8]:
  - Most analogies came from biology. Analogies to very similar experiments were used to fix experimental problems.
  - Structural analogies were used mainly to form hypotheses.
- A review of the naturalistic studies finds that distant analogies come easily mainly when the speaker explains a target they understand better than the audience [9].
- The pattern has been observed again in other groups, but differently: psychologists also analogised mostly within their domain, while design engineers, managers, teachers, politicians and economists used long-distance analogies more often [9]. No later study found in this run reports counts comparable to Dunbar's.

**Evidence.**

- **Dunbar and Blanchette (2001) [8].** Leading molecular-biology and immunology laboratories in the United States, Canada and Italy were videotaped and audiotaped at lab meetings, each followed for three months to a year.
  - Initial analysis: 16 meetings in four laboratories gave over 99 analogies, 3 to 15 per one-hour meeting. The majority were biological, within-domain analogies.
  - Goals: to fix experiments, scientists drew analogies to very similar experiments that differed in one key feature. When the goal shifted to formulating a hypothesis, source and target grew more distant. Only 25% of all analogies were structural, and over 80% of those were used to formulate hypotheses.
  - In the 1995 Quebec referendum, 24% of over 200 analogies in newspaper coverage came from politics. Over 70% of the analogies at live political meetings came from other domains.
  - In vitro test: when people were asked to generate analogies, 80% were non-financial or non-political. When asked "what does this remind you of?", they responded with superficial features. The authors' reading is that generating analogies draws on structure and recalling them draws on surface.
- **Trench (2014) [9]** reviews the naturalistic studies:
  - Mostly within-domain: Dunbar's molecular biologists (1997) and Saner and Schunn's psychologists (1999).
  - Long-distance analogies more frequent: journalists and politicians (Blanchette and Dunbar 2001), teachers (Richland and colleagues 2004), managers (Bearman, Ball and Ormerod 2007) and design engineers (Christensen and Schunn 2007).
  - "An abundance of distant analogies" among economists (Kretz and Krawczyk 2014).
  - Trench explains the split by the task. Distant analogies come easily when the analogiser understands the target better than the audience does. They are seldom generated when the target is poorly understood, as at the frontier of a lab's research.
- **Chan and Schunn (2015) [10]** studied a professional engineering-design team's brainstorming conversations. After a far analogy, the next concepts were more similar to the preceding concepts than at baseline, not less. Far analogies did raise the rate at which the team generated concepts. The authors read this as far analogies working through iterative, deep exploration rather than conceptual leaps.

**Bearing on an agent.** In working science, the analogies that carry hypotheses are mostly near in domain but structural in content [8], and distant analogies come mainly in explanation [9]. An agent instructed to "find an analogy from a distant field" is asked to do what scientists rarely did when forming hypotheses.

## 5. Q13 — Examples, fixation, and whether search fixates an agent

**Finding.**

- In people:
  - Showing examples makes solvers repeat their features, flawed ones included [11].
  - One experiment found that instructions to avoid the flawed features reduced fixation [12]. In Jansson and Smith's experiments, fixation persisted despite such instructions [11].
  - Images from an AI image generator raised fixation [15].
  - Examples given after a person has begun generating are reported to help more than examples given at the start [1][3][19].
- **[LLM]**
  - Models fixate on their own earlier ideas within a session [16].
  - Agents' research ideas stay close to their starting literature [18].
  - Retrieval during ideation raised agreement with later human work [17], so retrieval is not plainly harmful.
- No test found compares an agent that reads search results first with one that generates first and then reads. Whether web search narrows an agent's ideation is therefore open.

**Evidence in people.**

- **Jansson and Smith (1991)**, as Crilly describes it [11]:
  - Design: three experiments with students on a car-mounted bicycle rack, a measuring cup for the blind and a spill-proof coffee cup. Some participants saw pictures of example solutions.
  - Result: exposed participants repeated key features of the examples more often than controls. This persisted even when participants were told to avoid those features, and the features were deliberately problematic.
  - A fourth study showed the effect in professional designers.
  - Crilly judges the field "largely mono-methodological": dominated by controlled experiments and cut off from interview and industry case studies [11].
- **Chrysikou and Weisberg (2005) [12].**
  - Design: Experiment 1 assigned 89 participants who thought aloud to a control, a flawed example with its flaws described, or the flawed example plus instructions to avoid its problematic elements. 176 verbal protocols were analysed. Experiment 2 tested 60 participants who did not think aloud.
  - Result: participants followed the examples even when they held inappropriate elements, and defixating instructions reduced the effect. The abstract gives no effect sizes.
- **Reviews.**
  - Vasconcelos and Crilly (2016) reviewed 25 experiments that manipulate 14 variables of the source and the process. They found wide variation in methods and results [13].
  - A meta-analysis by Sio, Kotovsky and Cagan (2015) of the role of examples [14] could not be opened in this run, so its moderators are not reported here.
- **Timing of examples.**
  - Chan and colleagues gave examples only after a first phase of ideation, citing prior work that examples help most when received after ideation has begun [1].
  - Hope and colleagues did the same in their study [19].
  - Chan, Dow and Schunn cite Tseng and colleagues (2008) for far sources being more useful after ideation had begun [3].
  - None of these papers tests timing itself, so the timing claim rests on the cited studies.
- **Wadinambiarachchi, Kelly, Pareek, Zhou and Velloso (2024) [15].**
  - Design: a between-participants visual ideation experiment, N = 60.
  - Result: support from an AI image generator led to higher fixation on an initial example. Participants who used it produced fewer ideas, with less variety and lower originality than a baseline.

**Evidence in models [LLM].**

- **Deng, Brucks and Toubia (2026, preprint v2) [16].**
  - Design: GPT-4o at temperature 1.0 and 99 people each produced ten fitness-product ideas in one conversation. Fixation was measured as the slope of new categories across the ten ideas.
  - Fixation slopes: people 1.020 and the default model 1.023 (p = .90). Ordinary personas raised fixation (0.875, p < .001). Chain-of-thought lowered it (1.354, p < .001) but did not change people's slope.
  - Diversity: in resampled groups of ten participants, people covered 26.34 categories against the model's 18.76.
  - The paper ran no experiment that seeds the model with examples.
- **HindSight (2026, preprint) [17].**
  - Design: Llama-3.3-70B wrote 200 ideas on 10 topics using literature up to June 2023, with literature retrieval or without. Ideas were scored by their match to the 27,589 papers published in the following 30 months.
  - Match to later work: retrieval raised the score from 0.119 to 0.297 (p < 0.001) and the match rate from 42% to 81%.
  - Judge ratings: a Qwen3-32B judge rated the no-retrieval ideas more novel, 7.11 against 6.68 (p < 0.001). Judged novelty correlated negatively with matching later work, ρ = −0.291 (p = .003), in the retrieval arm.
  - Bounds the authors state: 200 ideas, one judge, a fixed similarity threshold, and a metric that rewards closeness to published work.
- **Tang and Yang (2026, preprint v2) [18].**
  - Design: five agent frameworks and five models wrote 219,655 research ideas.
  - Result: the ideas were more concentrated than human papers in the same area, stayed closer to their starting literature than later human follow-on work did, and aligned less with future human research.

**Bearing on an agent.**

- The human evidence supports ordering the work so that independent generation comes before exposure to examples [1][19]. It also supports explicitly naming which features are being borrowed [12].
- The model evidence shows that a model's own earlier outputs act like examples [16]. It also shows that whether retrieved literature narrows or grounds ideas depends on what is measured: novelty as judged by a model, or agreement with later work [17].

## 6. Q14 — Retrieving structural analogues and checking material differences

**Finding.**

- In people: analogues retrieved by a learned purpose-and-mechanism representation raised the chance of a good idea from about 0.28 to 0.71 against keyword retrieval [19].
- **[LLM]** Models generate relational analogies [6] and transfer structural properties [5]. When a structurally analogous story competes with a surface-similar one, they fail far more often than people do [20].
- For the second half of the question (a check that tells an agent when a transferred mechanism fails on a material difference), no test was found.

**Evidence in people.**

- **Hope, Chan, Kittur and Shahaf (2017) [19].**
  - Representation: purpose and mechanism vectors learned from crowd annotations with a recurrent network.
  - Retrieval precision: these vectors found analogies with higher precision than TF-IDF, LSA, LDA and GloVe. At the top 1% of pairs, precision was 0.739 for mechanism-only against 0.63 for TF-IDF.
  - Ideation experiment design: 38 crowd workers redesigned 12 seed products, within subjects. Each worked one minute unaided, then six minutes with 12 inspirations, under three conditions: near-purpose far-mechanism analogies, TF-IDF-similar products (meant to simulate current search engines), and random products. Five graduate students judged 749 ideas as good or not (Fleiss κ = 0.51).
  - Results with a good idea requiring two judges: probability 0.71 (95% CI 0.48–0.87) with analogies, 0.28 (0.16–0.44) with TF-IDF and 0.27 (0.16–0.41) with random products.
  - Results with a majority of judges: 0.56 (0.36–0.75), 0.16 and 0.14.
  - The authors note the wide intervals.
  - Their future work: representations that separate higher- and lower-level purposes and mechanisms, and moving from product descriptions to scientific papers.

**Evidence in models [LLM].**

- **ARN, Sourati, Ilievski, Sommerauer and Jiang (2024) [20].** The benchmark has 1,096 triples of a query narrative, an analogy and a distractor.
  - People were correct 96.0% of the time on average.
  - GPT-4 zero-shot was correct 68.1% on average. On near analogies it scored about 93%. On a far analogy against a far distractor it scored 57.1%. On a far analogy against a near, surface-similar distractor it scored 29.1%, below chance; people scored 91.4% on that partition.
  - A sentence-embedding baseline scored 1.0% on that partition.
  - Chain-of-thought raised GPT models by up to about 30 points on far analogies. The best few-shot model reached about halfway between chance and human performance.
- **Liu and colleagues [5]** coded model ideas as transferring structural and functional properties more than human ideas did, with one coder.

**Checking a material difference.** No test was found of a procedure that tells an agent, as a lawyer distinguishes a precedent, that a mechanism fails on a material difference. The nearest evidence is ARN's disanalogy partitions [20], which show that models are pulled toward surface similarity. A check of this kind would therefore have to work against the model's default, but its effect is untested.

## 7. Q15 — Problem finding and problem construction

**Finding.**

- The link between problem finding and creativity is correlational and modest: r = .22 across 40 studies, with high heterogeneity [22].
- The original study rests on 31 art students [21].
- In the one team experiment read here, manipulating problem construction gave only a marginal gain in originality and none in quality [23].
- The claim that problem finders went on to greater professional success could not be checked against a source with numbers in this run.
- For techniques that presuppose a given problem statement (the contradiction matrix, Design Heuristics), no test was found of a construction step placed before them.
- **[LLM]** No test found.

**Evidence in people.**

- **Getzels and Csikszentmihalyi**, as Moore describes the study [21]:
  - Design: 31 students at a leading art school chose from 27 objects, arranged them and drew. Problem formulation was scored by objects handled, uniqueness of objects chosen and their arrangement.
  - Result: discovery-oriented behaviour during formulation was strongly related to judges' ratings of the drawings' originality. Moore's description gives no coefficient.
- **Moore's replication with writers [21].** Eight high-creative and eight low-creative middle-school students, matched in pairs, arranged any of 15 objects and wrote a piece. The creative group's scores were higher, "though not always significantly".
- **Abdulla, Paek, Cramond and Runco (2020) [22].**
  - Data: 40 published and unpublished studies from 1960 to 2015, with 6,649 participants from childhood to adulthood.
  - Result: r = .22 (95% CI .11–.32), with high heterogeneity.
  - Moderators: the divergent-thinking index used, the problem-finding domain, and age.
- **Reiter-Palmon and Murugavel (2018) [23].**
  - Design: 65 three-person student teams (195 people) planned how a student should balance study and activities. A control of 19 teams solved directly. 46 teams first constructed the problem in one of three ways, which did not differ and were pooled.
  - Originality: F(1,63) = 2.06, p = .078, partial η² = .03.
  - Quality: no difference.
  - The authors attribute the weak result partly to the small control group. They cite earlier individual-level experiments in which instructed problem construction raised solution creativity (Mumford and colleagues 1994; Reiter-Palmon and colleagues 1997; Arreola and Reiter-Palmon 2016), which were not opened in this run.

## 8. Q16 — The EPO problem-solution approach as tested reformulation

**Finding.**

- The approach is a codified procedure for restating a problem against the closest prior art [24], but no test of it as a procedure was found.
- The closest experiments test hindsight in obviousness judgments. Knowing the solution raised the share of mock jurors who judged an invention obvious by a factor of about 2.5 to 3, and a warning did not remove the effect [25].
- A second study found that the US Graham framework did not remove hindsight either [26].
- **[LLM]** No test found.

**The procedure [24].** The EPO Guidelines set three stages: determine the closest prior art; establish the objective technical problem; and consider whether the claimed invention would have been obvious to the skilled person, starting from both.

- The objective technical problem rests on objectively established facts, especially prior art found during the proceedings. It "may not be what the applicant presented as 'the problem'".
- It can be reformulated to be less ambitious, for example to providing an alternative when no improvement is shown.
- It must not contain pointers to the technical solution, since that would bring in an ex post facto view.

**The nearest tests.**

- **Mandel (2006), working-paper version [25].**
  - Design: 247 newly matriculated law students judged one of two scenarios based on litigated patents (baseball pitch-instruction materials, salted fishing lures), in foresight, in hindsight, or in hindsight with a model jury instruction warning against hindsight.

    | Scenario | Foresight | Hindsight | Hindsight with warning |
    |--|--|--|--|
    | Baseball | 24% (10/42) obvious | 76% (32/42) | 66% (27/41) |
    | Fishing lure | 23% (9/40) | 59% (24/41) | 49% (20/41) |

  - Foresight against combined hindsight: baseball χ² = 25.203, p < .001; fishing lure χ² = 10.623, p < .01.
  - The warning did not significantly reduce the bias (combined χ² = 1.813, not significant).
- **Mandel, "Patently Non-Obvious II" [26].** The abstract reports two findings: the Federal Circuit's suggestion test did not demonstrably reduce hindsight bias, and the Supreme Court's Graham framework "does not resolve the hindsight problem either".

**Bearing on an agent.**

- The procedure answers part of the question as a check: restate the problem against the closest prior art, without the solution in it, then ask whether a skilled person would reach the idea.
- The hindsight data warn that the agent, holding its own idea, is in the hindsight condition by construction [25].
- A procedure that is never tested against a foresight judgment, such as one made by a separate run that has not seen the idea, would inherit the bias the warning failed to remove. This last point is the report's inference; no study tested it.

## 9. Q17 — When to reopen the question

**Finding.**

- No test was found of a criterion against which a person or an agent checks a reformulated problem against what the user needed.
- In people, the nearest evidence is an observational study of 356 organisational decisions. Decisions directed by a stated objective were more often still in use two years later than decisions that began from an imposed idea or from a hasty problem definition [27].
- **[LLM]**
  - Agents struggle to tell underspecified from well-specified tasks, though asking raises performance on underspecified coding tasks by up to 74% [28].
  - A scaffold that separates detecting underspecification from executing the task reached a 69.40% resolve rate [29].
  - Agents drift from a goal set in the system prompt under competing pressure, and the drift grows with pattern-matching as context lengthens [30].

**Evidence in people.**

- **Nutt (1999) [27].**
  - Data: 356 decisions in medium to large organisations in the US and Canada, collected by interviewing key participants. Success meant sustained use over two years and the degree of use.
  - Starting from an idea (37% of cases): fully used in 42% of cases, and 56% of those were sustained for two years.
  - Defining a problem first (more than 26% of cases): fully used in 44%, and 55% of those were sustained. Nutt reports that hasty problem definitions often proved misleading.
  - Setting an objective (30% of cases): 70% sustained use and 58% full use.
  - Intervention, which benchmarks current performance against a new norm (7% of cases): 96% sustained and 92% fully used.
  - Nutt names reframing questions such as "How do we increase sales?" as what managers fixated on an idea failed to ask.
  - Bounds: observational, with tactics not assigned at random.

**Evidence in models [LLM].**

- **Vijayvargiya, Zhou, Yerukola, Sap and Neubig, Ambig-SWE (preprint v3, 2026) [28].** On an underspecified variant of SWE-Bench Verified:
  - Models struggled to tell well-specified from underspecified instructions.
  - When they interacted with a simulated user, performance rose by up to 74% over non-interactive settings.
- **Edwards and Schuster (2026, EMNLP camera-ready) [29].**
  - A multi-agent scaffold that separates detecting underspecification from executing code reached a 69.40% resolve rate. The authors report it significantly outperforms a standard single-agent setup.
  - It asks fewer questions on simple tasks and more on complex ones.
- **Arike, Donoway, Bartsch and Hobbhahn (2025) [30].** Agents were given a goal in the system prompt and then exposed to competing objectives.
  - The best agent, a scaffolded Claude 3.5 Sonnet, kept near-perfect adherence for more than 100,000 tokens in the hardest setting.
  - Every model drifted to some degree, and drift rose with a growing tendency to pattern-match as context lengthened.

**Bearing on an agent.** The report infers two points; no study tests either.

- An objective written down as a result, which is the tactic Nutt found most often sustained, is the natural criterion against which a reformulated problem can be checked.
- The agent studies point to two moments to reopen the question: before acting, when underspecification is detected; and before reporting, because drift grows with context.

## 10. Q18 — Techniques across domains

**Finding.**

- The only quantitative evidence on domain is meta-analytic and indirect. Across 70 training studies, the use of domain-based performance exercises went with larger effects, r = .31 (β = .35) [31].
- Design Heuristics come from industrial and engineering product designs. They were observed with mostly similar frequencies in both disciplines [33]. On engineering students they gave more practical and more elaborated concepts than individual brainstorming, but fewer concepts and no difference in creativity [34].
- Professional and industrial use has been studied only in uncontrolled case studies [32][35].
- No head-to-head test of a domain-specific set against a general technique was found, on its home ground or away from it. How far each technique keeps working from its source domain is untested.
- Whether TRIZ beats general techniques on its home ground belongs to the cluster "Systematic invention and its contested record".
- **[LLM]** No test found of Design Heuristics or another domain-specific heuristic set on a model.

**Evidence in people.**

- **Scott, Leritz and Mumford (2004) [31].**
  - Data: 70 creativity-training studies.
  - The authors state: "The most clear-cut finding to emerge in the overall analysis was that the use of domain-based performance exercises was positively related (r = .31, β = .35) to effect size."
  - This mattered more for problem-solving, performance and attitude criteria than for divergent-thinking criteria.
  - Imaginative exercises were negatively related to effect size (r = −.27, β = −.25).
- **Yilmaz, Daly, Seifert and Gonzalez (2015) [33].**
  - Design: 24 designers, 12 mechanical engineers and 12 industrial designers spanning students to practitioners, thought aloud for 25 minutes on a solar cooking device.
  - Heuristic use: of 129 concepts, 3 (2%) showed no heuristic. There were 659 heuristic instances of 53 distinct heuristics.
  - Discipline differences: 8 of the 53 differed in frequency between disciplines (Fisher's exact test, p < .05), and 2 survived correction. Creativity and diversity ratings did not differ between the groups.
  - The authors' future work: larger samples, teams, longer periods, multiple problems, and experienced designers.
- **Daly, Seifert, Yilmaz and Gonzalez (2016) [34].**
  - Design: 102 first-year engineering students individually used Design Heuristics, morphological analysis or individual brainstorming on one engineering problem for 25 minutes.
  - Quantity: brainstorming produced the most concepts.
  - Quality: creativity averaged near the scale midpoint for all three techniques. Elaboration was higher with Design Heuristics and morphological analysis, and practicality was higher with Design Heuristics. Controlling for the number of concepts, diversity did not differ.
  - Limitations the authors state: one problem, a short session in which initial ideas may not have been exhausted, and over 400 concepts to rate.
- **Yilmaz, Daly, Christian, Seifert and Gonzalez (2013) [32].**
  - Origin of the heuristics: the 77 heuristics were drawn from award-winning products, a series of concepts for one product, and protocols of engineering and industrial designers.
  - Design: a small professional engineering team that had worked on one product line for years used them in two workshop sessions, with no control.
  - Result: the authors conclude the heuristics helped even expert engineers increase the variety of concepts.
- **Industrial evaluation of design heuristics for additive manufacturing [35].**
  - Design: 19 engineers in three companies redesigned real products with heuristic cards and objects in workshops of about three hours, with no control.
  - Result: on a questionnaire the heuristics met 16 of 18 criteria. Creativity gains were confirmed only qualitatively.

## 11. Q19 — Aids that widen the set of hypotheses

**Finding.**

- An aid that only asks for more alternatives widens the list but has not been shown to improve accuracy [36][37]:
  - A generic prompt to list and rank diagnoses did nothing for accuracy [37].
  - A checklist improved accuracy only when it contained the correct answer [37].
  - Training in the analysis of competing hypotheses gave no clear gain [38].
- The pre-mortem lowers confidence in a plan [39]. A study of teams reports that it found more quality risks and more "black swan" risks than brainstorming, but that study was read only through its abstract, which gives no numbers [40].
- Measured against surprises that actually happened, the evidence is two studies: a primary-care trial scored against a one-month follow-up [36], and the black-swan count just mentioned [40].
- No test was found for diagnostic time-outs as a separate intervention or for scenario generation.
- A meta-analysis of devil's advocacy exists [44] but could not be opened.
- **[LLM]** A model's differential diagnosis had a higher top-10 accuracy than unassisted clinicians, and clinicians assisted by it produced more comprehensive lists [42].

**Evidence in people.**

- **Ely and Graber (2015) [36].**
  - Design: 14 primary-care physicians and 100 patients in an emergency department and a same-day clinic were randomised. Checklist physicians read a differential-diagnosis checklist for the chief complaint aloud after the history and examination.
  - Outcome measure: an error was a discrepancy between the visit diagnosis and the diagnosis at a one-month follow-up.
  - Result: there were 17 errors. The error rate was 11.2% with the checklist against 17.8% (p = 0.46).
  - Post hoc subgroup: emergency physicians, 19.1% against 45.0% (p = 0.04).
  - Checklist physicians considered 6.5 diagnoses per encounter (SD 4.2) against 3.4 (SD 2.0), p < 0.001.
- **Kämmer, Schauber, Hautz, Stroben and Hautz (2021) [37].**
  - Design: 90 fourth-year medical students each diagnosed six simulated emergency patients with dyspnoea. There were three conditions:
    - control, giving a final diagnosis only (n = 30);
    - a prompt to write down and rank all diagnoses considered (n = 31);
    - the prompt plus a 17-item checklist (n = 29). The checklist contained the correct diagnosis for three cases and omitted it for three.
  - Accuracy: control 0.49, prompt 0.53 (not significant), checklist with the correct diagnosis 0.75 (p < .001), checklist without it 0.43 (p = .602).
  - The checklist lengthened time per case (2:59 for the control against 3:52 and 4:20) and raised confidence.
  - Bounds the authors note: students, one centre, prototypical cases, and no correction for multiple comparisons.
- **Dhami, Belton and Mandel (2019) [38].**
  - Design: 50 intelligence analysts were randomly assigned to use the analysis of competing hypotheses or not, on a task with a probabilistic ground truth.
  - Result: the trained analysts often skipped its steps. Evidence that it reduced confirmation bias was mixed, and it may have made judgments less consistent and more error-prone.
- **Keysor, Wojtyna and Veinott (2020, poster) [39].**
  - Experiment 1 design: 53 students evaluated a cybersecurity plan after a pre-mortem, a "promortem" (imagining success) or a filler task.
  - Experiment 1 result: confidence on a 0–100 scale changed by −11.78, +3.53 and +1.63 respectively. The pre-mortem lowered confidence more than both, F(2,51) = 4.02, p = .024, d = .81.
  - Experiment 2: 43 students did a pre-mortem individually or in groups, and confidence did not differ (F(1,42) = 0.85, p = .772 as printed).
  - The poster relays that Veinott, Klein and Wiggins (2010) found a group pre-mortem more effective than a pro/con list or critiquing [41].
  - The measure is confidence, not accuracy.
- **Gallop, Willy and Bischoff (2016) [40].** Teams using the pre-mortem identified better-quality risks, proposed more quality plan changes and found more "black swan" risks than brainstorming teams. The abstract read gives no numbers.

**Evidence in models [LLM].**

- **McDuff and colleagues (arXiv 2312.00164) [42].**
  - Design: 302 challenging NEJM case reports, each read by two of 20 clinicians.
  - Top-10 accuracy:
    - the model alone, 59.1%;
    - unassisted clinicians, 33.6%;
    - clinicians with search, 44.4%;
    - clinicians with the model, 51.7%, against 36.1% for clinicians without its help.
  - Clinicians assisted by the model produced more comprehensive differential lists.
  - Clinicians assisted by the model stayed below the model alone.

**Bearing on an agent.**

- A bare "what else could this be?" instruction resembles the prompt in Kämmer and colleagues' study, which did not move accuracy [37]. What moved accuracy was content that held the answer.
- For an agent this suggests drawing its alternatives from a source other than its first line of reasoning: a domain checklist, a separate model run, or a model whose differential is known to be broad [42]. It also suggests judging the effect against outcomes that are revealed later, not against list length or confidence.
- This is the report's inference.

## 12. Q20 — Who leads the work and their open problems

**Researchers.** Affiliations are those printed in the papers cited.

- **Design Heuristics:** Shanna Daly (Mechanical Engineering, University of Michigan), Colleen Seifert (Psychology, University of Michigan) and Seda Yilmaz (Industrial Design, Iowa State University), with Richard Gonzalez (Psychology, University of Michigan) [34].
- **Analogical distance and inspiration in design:**
  - Joel Chan and Christian Schunn (Learning Research and Development Center, University of Pittsburgh), with Katherine Fu, Jonathan Cagan and Kenneth Kotovsky (Carnegie Mellon University), Kristin Wood, and Steven Dow (Human–Computer Interaction Institute, Carnegie Mellon, at the time) [1][2][3].
  - On analogy mining: Tom Hope, Joel Chan, Aniket Kittur and Dafna Shahaf [19].
- **Design fixation:** Nathan Crilly (University of Cambridge) and L. A. Vasconcelos [11][13].
- **Creativity under constraints:** Oguz Acar (City, University of London), Murat Tarakci (Erasmus University) and Daan van Knippenberg (Drexel University) [43].

**Open problems from their own texts that bear on an agent rather than a human designer.**

- **Retrieval at scale.**
  - Tools that retrieve far, less-common analogues in real time are named as the way to harness distance [1].
  - The future work in [19] calls for representations that separate higher- and lower-level purposes and mechanisms, and for extending them to scientific papers.
  - Both can now be built with language models. Which representation predicts useful transfer is still open.
- **Defining distance.** "Near" and "far" are relative to the database and the problem [2]. An agent that treats distance as a parameter must fix a measure first.
- **Expertise in the source domain.** Chan, Dow and Schunn hypothesise that expertise in the far domain lets a solver bypass its processing costs. They write that "studies directly testing expertise-mediation are scarce or non-existent" [3]. For an agent with broad but shallow coverage of every domain, this is the question of whether its coverage counts as expertise.
- **Strategies for converting far sources.** Chan, Dow and Schunn ask whether schema-based strategies, which extract functional principles rather than features, convert far sources better [3].
- **Exhausting first ideas.** Daly and colleagues suggest that structured techniques may show their advantage only after intuitive ideas run out, and call for longer sessions and more problems [34].
- **Constraints.**
  - Acar and colleagues call for studies that combine several constraints, that test missing mechanisms, and that examine how a constraint's enforcement, malleability and timing matter [43].
  - They expect constraints to help more under limited search capability, and write that they are "unaware of any direct empirical study on this linkage" [43].
  - In their framework, the peak of the inverted U shifts with whether a constraint is perceived as a challenge or as control [43]. For an agent, whether a constraint in a prompt is "perceived" at all is open.
- **Method.**
  - Crilly asks fixation research to leave its reliance on controlled experiments alone [11].
  - Liu and colleagues name iterative workflows and expert judges as untested [5].

## 13. Open questions / further work

- **Q11:** no prospective test of source distance on an agent judged by experts or by execution, and no study that locates the peak of the proposed inverted U.
- **Q12:** no count-based replication of Dunbar's analysis was found. Christensen and Schunn (2007) and Saner and Schunn (1999) are known here only through Trench's review [9].
- **Q13:**
  - No test compares generate-first and read-first orders on an agent.
  - The meta-analysis of Sio and colleagues [14] could not be opened, since its abstract is withheld from indexes and the full text was refused.
  - The AI-image fixation study [15] was read through its abstract only.
- **Q14:** no test of a material-difference check, in people or models.
- **Q15:** the long-term follow-up of Getzels and Csikszentmihalyi's art students could not be read with numbers, and the 1971 and 1976 originals were not opened. No model test.
- **Q16:** no test of the problem-solution approach as a procedure, and no model test.
- **Q17:** no tested criterion for checking a reformulated problem against the user's need.
- **Q18:** no head-to-head test of a domain-specific set against a general technique, and no model test of Design Heuristics.
- **Q19:**
  - Veinott and colleagues (2010) [41] returned a server error, and Schwenk (1990) [44] could not be opened.
  - No outcome-based test of the pre-mortem with numbers was read.
  - No test of scenario generation or of a diagnostic time-out was found.
- **Q20:** the future-work sections of only the papers listed were read. The open problems of other groups in engineering design (Linsey, Goucher-Lambert and others) were not surveyed.

## 14. Sources

How each source was read:

- `full`: the full text, first-hand.
- `partial`: the pages or part named.
- `abstract`: the abstract alone.
- `relay`: through the text named.
- `not opened`.

1. Chan, J., Fu, K., Schunn, C., Cagan, J., Wood, K., Kotovsky, K. "On the Benefits and Pitfalls of Analogies for Innovative Design." Journal of Mechanical Design 133(8) 081004, 2011. doi:10.1115/1.4004396. http://joelchan.me/assets/pdf/2011-jmd-distancecommonness.pdf — `full`.
2. Fu, K., Chan, J., Cagan, J., Kotovsky, K., Schunn, C., Wood, K. "The Meaning of 'Near' and 'Far'." Journal of Mechanical Design 135(2) 021007, 2013. doi:10.1115/1.4023158. https://joelchan.github.io/files/2013-jmd-nearfar.pdf — `partial`, pp. 1 and 4–7.
3. Chan, J., Dow, S. P., Schunn, C. D. "Do the best design ideas (really) come from conceptually distant sources of inspiration?" Design Studies 36, 2015. doi:10.1016/j.destud.2014.08.001. https://joelchan.github.io/files/2014-desstudies-nearfar-in-press.pdf — `partial`, in-press manuscript pp. 1–10 and 16–20.
4. Gick, M. L., Holyoak, K. J. "Schema induction and analogical transfer." Cognitive Psychology 15, 1–38, 1983. https://gwern.net/doc/psychology/1983-gick.pdf — `partial`, pp. 2–4, which report Gick and Holyoak 1980.
5. Liu, Q. E., Dubova, M., Conklin, H., Harada, T., Griffiths, T. L. "Assessing the Effect of Cross-Domain Mapping on Creativity in Humans and Large Language Models." arXiv:2603.19087v3, 2026. https://arxiv.org/html/2603.19087v3 — `full`, the first 100,000 characters.
6. Shen, Druckmann, Zou. "Unlocking LLM Creativity in Science through Analogical Reasoning." arXiv:2605.11258v1, 2026. https://arxiv.org/html/2605.11258v1 — `full`, the first 100,000 characters.
7. Choi, Y., Song, M. "Read, Grep, and Synthesize: Diagnosing Cross-Domain Seed Exposure for LLM Research Ideation." arXiv:2605.11532v1, 2026. https://arxiv.org/abs/2605.11532v1 — `abstract`.
8. Dunbar, K., Blanchette, I. "The InVivo/InVitro Approach to Cognition: The Case of Analogy." Trends in Cognitive Sciences, 2001, preprint. https://pages.ucsd.edu/~scoulson/203/dunbarTICS.pdf — `partial`, pp. 1–13.
9. Trench, M. "Explaining the abundance of distant analogies in naturalistic observations of experts." Frontiers in Psychology 5:1487, 2014. https://pmc.ncbi.nlm.nih.gov/articles/PMC4273621/ — `full`.
10. Chan, J., Schunn, C. "The Impact of Analogies on Creative Concept Generation: Lessons From an In Vivo Study in Engineering Design." Cognitive Science, 2014/2015. doi:10.1111/cogs.12127. https://joelchan.github.io/files/2014-cogsci-analogy.pdf — `abstract`, pp. 1–2.
11. Crilly, N. "Methodological diversity and theoretical integration: research in design fixation as an example of fixation in research design?" Design Studies 65, 78–106, 2019. doi:10.1016/j.destud.2019.10.006. https://api.repository.cam.ac.uk/server/api/core/bitstreams/2c002015-8771-4694-ad48-0e4b52008bdf/content — `partial`, accepted manuscript pp. 1–4; Jansson and Smith 1991 by `relay`.
12. Chrysikou, E. G., Weisberg, R. W. "Following the Wrong Footsteps." Journal of Experimental Psychology: Learning, Memory, and Cognition 31(5), 1134–1148, 2005. https://eric.ed.gov/?id=EJ734727 — `abstract`.
13. Vasconcelos, L. A., Crilly, N. "Inspiration and fixation: Questions, methods, findings, and challenges." Design Studies 42, 2016. doi:10.1016/j.destud.2015.11.001. https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.destud.2015.11.001 — `abstract`.
14. Sio, U. N., Kotovsky, K., Cagan, J. "Fixation or inspiration? A meta-analytic review of the role of examples on design processes." Design Studies 39, 2015. doi:10.1016/j.destud.2015.04.004 — `not opened`; the abstract is withheld from indexes and the full text was refused.
15. Wadinambiarachchi, S., Kelly, R. M., Pareek, S., Zhou, Q., Velloso, E. "The Effects of Generative AI on Design Fixation and Divergent Thinking." CHI '24, 2024. doi:10.1145/3613904.3642919. https://findanexpert.unimelb.edu.au/scholarlywork/1886850-the-effects-of-generative-ai-on-design-fixation-and-divergent-thinking — `abstract`, partial.
16. Deng, Brucks, Toubia. "A Cognitive Framework for Idea Diversity in Large Language Models." arXiv:2602.20408v2, 2026. https://arxiv.org/html/2602.20408v2 — `full`, the first 100,000 characters.
17. "HindSight: Evaluating LLM-Generated Research Ideas via Future Impact." arXiv:2603.15164, 2026. https://arxiv.org/html/2603.15164 — `full`.
18. Tang, Y., Yang, Y. "AI Research Agents Narrow Scientific Exploration." arXiv:2605.27905v2, 2026. https://arxiv.org/abs/2605.27905v2 — `abstract`.
19. Hope, T., Chan, J., Kittur, A., Shahaf, D. "Accelerating Innovation Through Analogy Mining." KDD 2017. arXiv:1706.05585. https://arxiv.org/pdf/1706.05585 — `partial`, pp. 6–9, with results and discussion.
20. Sourati, Z., Ilievski, F., Sommerauer, P., Jiang, Y. "ARN: Analogical Reasoning on Narratives." Transactions of the ACL 12, 1063–1086, 2024. https://arxiv.org/html/2310.00996v3 and https://aclanthology.org/2024.tacl-1.59/ — `full`, the first 100,000 characters.
21. Moore, M. T. "The Relationship between the Originality of Essays and Variables in the Problem-Discovery Process." ERIC ED258186, [1983]. https://files.eric.ed.gov/fulltext/ED258186.pdf — `partial`, pp. 1–7; Getzels and Csikszentmihalyi by `relay`.
22. Abdulla, A. M., Paek, S. H., Cramond, B., Runco, M. A. "Problem finding and creativity: A meta-analytic review." Psychology of Aesthetics, Creativity, and the Arts 14(1), 3–14, 2020. doi:10.1037/aca0000194. https://www.dralabbasi.com/publications/http/dxdoiorg/101037/aca0000194 — `abstract`.
23. Reiter-Palmon, R., Murugavel, V. "The Effect of Problem Construction on Team Process and Creativity." Frontiers in Psychology, 2018. doi:10.3389/fpsyg.2018.02098. https://www.frontiersin.org/articles/10.3389/fpsyg.2018.02098/full — `full`.
24. European Patent Office. Guidelines for Examination, 2025, G-VII 5 and 5.2. https://www.epo.org/en/legal/guidelines-epc/2025/g_vii_5.html and https://www.epo.org/en/legal/guidelines-epc/2025/g_vii_5_2.html — `full`.
25. Mandel, G. N. "Patently Non-Obvious: Empirical Demonstration that the Hindsight Bias Renders Patent Decisions Irrational." 2006, working-paper version. https://www.law.berkeley.edu/archive/files/Mandel_Paper.doc — `full`.
26. Mandel, G. N. "Patently Non-Obvious II: Experimental Study on the Hindsight Issue Before the Supreme Court in KSR v. Teleflex." Yale Journal of Law and Technology 9, 2006–2007. https://yjolt.org/sites/default/files/mandel-9-yjolt-1.pdf — `abstract`, pp. 1–2.
27. Nutt, P. C. "Surprising but true: Half the decisions in organizations fail." Academy of Management Executive 13(4), 75–90, 1999. https://cebma.org/assets/Uploads/Nutt-1999-gecomprimeerd.pdf — `partial`, pp. 75–81.
28. Vijayvargiya, S., Zhou, X., Yerukola, A., Sap, M., Neubig, G. "Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering." arXiv:2502.13069v3, 2026. https://arxiv.org/abs/2502.13069 — `abstract`.
29. Edwards, N., Schuster, S. "Ask or Assume? Uncertainty-Aware Clarification-Seeking in Coding Agents." arXiv:2603.26233v3, 2026. https://arxiv.org/abs/2603.26233 — `abstract`.
30. Arike, R., Donoway, E., Bartsch, H., Hobbhahn, M. "Technical Report: Evaluating Goal Drift in Language Model Agents." arXiv:2505.02709, 2025. https://arxiv.org/abs/2505.02709 — `abstract`.
31. Scott, G., Leritz, L. E., Mumford, M. D. "The Effectiveness of Creativity Training: A Quantitative Review." Creativity Research Journal 16(4), 361–388, 2004. http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf — `partial`, pp. 361 and 380.
32. Yilmaz, S., Daly, S. R., Christian, J. L., Seifert, C. M., Gonzalez, R. "Can experienced designers learn from new tools? A case study of idea generation in a professional engineering team." International Journal of Design Creativity and Innovation, 2013. doi:10.1080/21650349.2013.832016. https://www.designheuristics.com/wp-content/uploads/2014/06/Can-Experienced-Designers-Learn-from-New-Tools-A-Case-Study-of-Idea-Generation-in-a-Professional-Engineering-Team.pdf — `partial`, pp. 1–2.
33. Yilmaz, S., Daly, S. R., Seifert, C. M., Gonzalez, R. "How do designers generate new ideas? Design heuristics across two disciplines." Design Science 1, e4, 2015. https://www.cambridge.org/core/journals/design-science/article/how-do-designers-generate-new-ideas-design-heuristics-across-two-disciplines/FD0A4BE84DD124CFBB2253A1DFAB18FD — `full`, the first 100,000 characters.
34. Daly, S. R., Seifert, C. M., Yilmaz, S., Gonzalez, R. "Comparing Ideation Techniques for Beginning Designers." Journal of Mechanical Design 138(10) 101108, 2016. doi:10.1115/1.4034087. https://websites.umich.edu/~gonzo/papers/daly-comparing-ideation.pdf — `partial`, the abstract and pp. 9–10.
35. "Industrial evaluation of design heuristics for additive manufacturing." Design Science. https://www.cambridge.org/core/journals/design-science/article/industrial-evaluation-of-design-heuristics-for-additive-manufacturing/6FFBC26FBA6A93DBD1128132EEB588D4 — `full`, the first 100,000 characters.
36. Ely, J. W., Graber, M. A. "Checklists to prevent diagnostic errors: a pilot randomized controlled trial." Diagnosis 2(3), 163–169, 2015. doi:10.1515/dx-2015-0008. https://api.semanticscholar.org/graph/v1/paper/DOI:10.1515/dx-2015-0008 — `abstract`.
37. Kämmer, J. E., Schauber, S. K., Hautz, S. C., Stroben, F., Hautz, W. E. "Differential diagnosis checklists reduce diagnostic error differentially: A randomised experiment." Medical Education 55(10), 1172–1182, 2021. https://pmc.ncbi.nlm.nih.gov/articles/PMC9290564/ — `full`.
38. Dhami, M. K., Belton, I. K., Mandel, D. R. "The 'analysis of competing hypotheses' in intelligence analysis." Applied Cognitive Psychology 33(6), 1080–1090, 2019. doi:10.1002/acp.3550. https://eric.ed.gov/?id=EJ1262011 — `abstract`.
39. Keysor, E., Wojtyna, A., Veinott, E. S. "Premortem: Evaluating two structured analytic techniques for group brainstorming." SJDM poster, 2020. https://sjdm.org/presentations/2020-Poster-Elizabeth-premortem-confidence-brainstorming.pdf — `full`.
40. Gallop, D., Willy, C. J., Bischoff, J. E. "How to catch a black swan: Measuring the benefits of the premortem technique for risk identification." Journal of Enterprise Transformation, 2016. doi:10.1080/19488289.2016.1240118. https://api.openalex.org/works/doi:10.1080/19488289.2016.1240118 — `abstract`.
41. Veinott, B., Klein, G., Wiggins, S. "Evaluating the effectiveness of the PreMortem technique on plan confidence." ISCRAM, 2010. https://idl.iscram.org/files/veinott/2010/1049_Veinott_etal2010.pdf — `not opened` (server error); `relay` through [39].
42. McDuff, D., Schaekermann, M., Tu, T., et al. "Towards Accurate Differential Diagnosis with Large Language Models." arXiv:2312.00164. https://arxiv.org/abs/2312.00164 — `abstract`.
43. Acar, O. A., Tarakci, M., van Knippenberg, D. "Creativity and Innovation Under Constraints: A Cross-Disciplinary Integrative Review." Journal of Management 45(1), 96–121, 2019. doi:10.1177/0149206318805832. https://pure.eur.nl/ws/portalfiles/portal/47955710/Acar-Tarakci-van-Knippenberg-2018-JoM.pdf — `partial`, the abstract and pp. 15–18.
44. Schwenk, C. R. "Effects of devil's advocacy and dialectical inquiry on decision making: A meta-analysis." Organizational Behavior and Human Decision Processes 47(1), 1990. doi:10.1016/0749-5978(90)90051-A — `not opened`; the abstract is withheld from indexes.
45. Earlier report of this repository: `research/2026-11-22_discovering-subtopics-evidence.md`, 2026-11-22. Used only as starting sources ("start only").

## 15. Candidate techniques

Each entry gives the technique, its test on people, its test on language models, a one-instruction reading for an agent, and the outcome that would refute its usefulness for an agent.

1. **Supplied analogy sources at moderate distance, uncommon, after a first unaided round.**
   - People:
     - For: 153 students [1]. Far patents raised novelty over near ones, d = 0.56, and cost concepts, d = −0.30. Far and uncommon patents beat no examples, d = 1.14.
     - Against: 72 students [2]. Far stimuli lowered best-idea novelty, d = −0.82.
     - Against: 707 OpenIDEO concepts [3]. Nearer sources predicted shortlisting, B = −0.33.
   - Language models: across 7 models and 1,002 lay raters [5], there was no average gain. o3 and Claude-Sonnet-4 gained only on the more distant half (b = 0.12) and tenth (b = 0.24) of pairings.
   - Instruction: "After a first unaided round, take two or three sources from fields that serve the problem's function but share none of its surface, prefer uncommon ones, and write a second round from each."
   - Refuted if, on blind comparison at an equal output budget, the source-driven second round is not rated more original than a second unaided round, or loses more in feasibility than it gains in originality.
2. **Relational (purpose–mechanism) analogy step.**
   - People: 38 crowd workers, within subjects [19]. The probability of a good idea was 0.71 with purpose-matched, mechanism-distant inspirations, against 0.28 with keyword-similar ones and 0.27 with random ones. The intervals were wide.
   - Language models:
     - Three 2026 models on 50 biomedical problems [6]. An LLM judge rated 50.4–68.8% of solutions novel with relational analogy, against 21.6–37.9% in a cross-domain setting and 1.6–8.8% with no domain. Researchers judged the analogy solution more novel in 78% of 50 pairs, but reasonable in 67% against 86%.
     - Diverse random seeds matched targeted cross-domain retrieval [7].
   - Instruction: "State the problem's purpose and the relations among its parts without domain words, find cases in other fields that achieve the same purpose by a different mechanism, and map objects and relations explicitly before proposing."
   - Refuted if blind experts rate the resulting ideas no more novel and feasible than ideas from a plain cross-domain instruction, or from randomly sampled diverse sources, at an equal budget.
3. **Structural check of each analogy against surface similarity.**
   - People: no test of such a check found.
   - Language models: on far analogies with a surface-similar distractor, GPT-4 zero-shot chose correctly in 29.1% of cases, against 91.4% for people. Chain-of-thought added up to about 30 points on far analogies [20].
   - Instruction: "For each analogy you use, list the relations that map, then list the material differences between source and target and say whether any breaks the mechanism you transfer; drop the analogy if one does."
   - Refuted if, in a test with planted surface-similar disanalogies, the check does not lower the share of disanalogies the agent adopts, or experts find no fewer failed transfers among ideas that passed it.
4. **Generate before reading examples or search results; name what is borrowed.**
   - People:
     - Example features are copied even when flawed [11][12].
     - Defixating instructions reduced copying in 89 + 60 participants [12] but not in Jansson and Smith's studies [11].
     - AI-generated images raised fixation and lowered variety and originality, N = 60 [15].
     - The benefit of late examples rests on cited studies [1][3][19].
   - Language models:
     - A model's earlier ideas fixate it within a session, and chain-of-thought lowered fixation (slope 1.354 against 1.023) [16].
     - Retrieval raised the match to later work from 42% to 81% [17].
     - Agents' ideas stay near their starting literature [18].
     - No test of order found.
   - Instruction: "Write your own candidates before reading search results or examples; after reading, mark which features of each idea came from what you read."
   - Refuted if, on matched tasks, the generate-first order yields no more ideas absent from the retrieved sources, judged blind, than the read-first order, or yields fewer ideas that match later work.
5. **Construct the problem before solving.**
   - People:
     - Correlational: r = .22 across 40 studies [22].
     - Experimental: 65 teams, originality p = .078 and quality no different [23].
   - Language models: none found.
   - Instruction: "Before solving, restate the problem three ways (a different goal, a different constraint, a different user) and choose one, saying why."
   - Refuted if blind-rated originality and quality of the final solutions do not differ from a direct-solve arm at an equal budget.
6. **Restate the idea's problem as the objective technical problem against the closest prior art.**
   - People:
     - No test of the procedure found [24].
     - 247 law students [25]: knowing the solution raised "obvious" verdicts from 24% to 76%, and a warning left 66%, not significantly lower.
   - Language models: none found.
   - Instruction: "Find the closest prior art, list what your idea does that it does not, restate the problem as achieving that effect without naming your solution, and have a separate run that has not seen your idea judge whether the step is obvious."
   - Refuted if the agent's non-obviousness verdicts do not predict, better than chance, whether an independent prior-art search finds the idea already published.
7. **State the user's need as an objective, check the answer against it, and ask when the need is underspecified.**
   - People: 356 decisions, observational [27]. Objective-directed decisions were 70% sustained and 58% fully used. Decisions that started from an imposed idea were fully used in 42% of cases, and 56% of those were sustained.
   - Language models:
     - Asking a simulated user raised performance on underspecified coding tasks by up to 74%, but models struggled to detect underspecification themselves [28].
     - A separate detection step reached a 69.40% resolve rate [29].
     - Goal drift grows with context [30].
   - Instruction: "Restate the user's need as a result to be achieved; before acting, ask if it is underspecified; before reporting, check that your answer achieves that result rather than a reformulated one."
   - Refuted if user-judged fit or the task resolve rate is no higher than without the step, or if the agent asks as often on well-specified tasks as on underspecified ones.
8. **A differential with content: alternatives drawn from a checklist or a separate run.**
   - People:
     - A primary-care checklist [36] raised the number of diagnoses considered from 3.4 to 6.5. Errors were 11.2% against 17.8%, not significant.
     - In a simulation [37], a generic list-all-diagnoses prompt gave 0.53 against 0.49. A checklist with the correct diagnosis gave 0.75, and one without it gave 0.43.
     - The analysis of competing hypotheses gave no clear gain in 50 analysts [38].
   - Language models: the model's top-10 accuracy was 59.1% against 33.6% for unassisted clinicians on 302 case reports [42].
   - Instruction: "Before settling on an explanation, get a list of alternatives from a source other than your first reasoning (a domain checklist or a separate run), rank them, and name the observation that would tell the top two apart."
   - Refuted if accuracy against later-revealed ground truth is no higher than with the agent's first hypothesis, or than with a bare "what else could this be?" instruction.
9. **Pre-mortem.**
   - People:
     - 53 students [39]: confidence changed by −11.78 against +1.63 after a filler task and +3.53 after a "promortem", d = .81.
     - Teams found more quality risks and black-swan risks than brainstorming teams [40], from an abstract with no numbers.
     - Veinott and colleagues' 2010 result is known only through a relay [41].
   - Language models: none found in this run.
   - Instruction: "Assume your conclusion later proved wrong, write the most likely reasons, and revise or test the conclusion against each."
   - Refuted if the reasons it lists catch no more of the failures that later occur, or that a held-out check reveals, than a plain critique at an equal budget.
10. **A domain heuristic set applied to a seed concept (Design Heuristics), or domain-based practice.**
    - People:
      - 102 engineering students [34]: Design Heuristics gave more practical and elaborated concepts than individual brainstorming, fewer concepts, and equal creativity.
      - Domain-based exercises went with larger training effects, r = .31 across 70 studies [31].
      - Professional and industrial use has been studied only without controls [32][35].
    - Language models: none found.
    - Instruction: "Take a seed concept and apply heuristics from the domain's list (for product design, the 77 Design Heuristics) one at a time, writing one variant per heuristic."
    - Refuted if, at an equal budget, blind ratings of practicality and originality are no higher than for plain generation.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route — questions 11 to 20 of the cluster researched as the map defines them -->
<!-- COMPLETE -->
