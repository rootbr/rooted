# Mechanisms and their transfer from people to models

Cluster report for the question map *Evidence-backed methods for generating ideas, inventing, and exercising curiosity and creativity, and how to teach them to an AI agent* (cluster "Mechanisms and their transfer from people to models", 12 questions). Researched 2026-12-12.

## 1. Scope and method

- **Work list.** The twelve questions under the cluster's heading in the map, answered in map order.
- **Evidence layers.** Tests on people are the primary layer. Tests on language models are marked **[LLM]**. Every technique the cluster touches carries its test (design, sample, comparison, result with its number, bounds) or the words *no test found*.
- **Sources.** English-language peer-reviewed papers, meta-analyses, conference papers and arXiv preprints, searched in the questions' own wording and in the field's terms (representational change, incubation, design fixation, mode collapse, knowledge partitioning, persona prompting, verbalized sampling, agent skills). Many of the LLM sources are 2026 preprints without peer review; the text says so where a conclusion rests on one.
- **Confidence words.** "Confirmed" means two or more independent sources agree; "single study" means one source; "inference" marks this report's own reasoning from the cited results.

## 2. Consolidated finding

1. **Transfer from people to models is not by analogy, and three direct both-population tests show it runs unevenly.** A technique that helps people can do nothing for a model, and the reverse:
   - *Cross-domain mapping* (an analogy from a random distant source) raised the originality of 140 people's ideas (condition × population interaction b = 0.48, SE 0.06, p < .001), but for the two best models it had no average effect (b = 0.02, p = .64). It helped them only with the most distant tenth of source–target pairs (b = 0.24, p = .024) ([Liu et al. 2026](https://arxiv.org/html/2603.19087)).
   - *A chain-of-thought ideation procedure* (draft, then transform, then describe) raised the rate at which a GPT-4o session explored new idea categories, with fixation slope β moving from 1.023 to 1.354. It left people unchanged (β 1.035 against 1.020, human CoT n = 83, p = .70) ([Deng, Brucks & Toubia 2026](https://arxiv.org/html/2602.20408)).
   - *Personas* fixed the model's between-session convergence but deepened its within-session fixation: β 0.875 against 1.023, p < .001 (same study).
2. **What a model lacks is not what a person lacks.**
   - Within one session GPT-4o fixated about as much as people did: β 1.023 against 1.020.
   - Its deficit lay between sessions. 99 default sessions covered 89 category combinations, where 99 people covered 208 (same study). The authors call this a loss of *knowledge partitioning*: people draw on different stores of knowledge, while every session samples one shared distribution.
   - Techniques that relieve human limits the model does not share gain little for it. Access to remote knowledge is one such limit; cheap fluency is another. Techniques that give each run a different starting point gain the most. Tested starting points include random personas, functional constraints, other languages and pooling across models ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2); [Wang et al. 2025](https://aclanthology.org/2025.emnlp-main.324/)).
3. **Instructions do change what a model produces, measured on outputs and not on wording, but the change is narrower than it looks.**
   - On 86 verifiable tasks, curated skill files raised agents' pass rate by 16.2 percentage points. Skills the model wrote for itself gave no benefit ([SkillsBench, Li et al. 2026](https://arxiv.org/abs/2602.12670v1)).
   - Persona and step-by-step prompts changed the mix of meaning-based idea categories, not only the surface text (Deng et al. 2026).
   - Across 524,308 generated pseudo-papers, though, no intervention tested closed the gap with real papers in research *direction*: more context, context selection, critic loops and personas mainly changed how far ideas sat from the literature ([Liu, Butler et al. 2026](https://arxiv.org/html/2610.17439v1)).
   - A model's stated reasoning is not a faithful trace of the process: biasing features cut accuracy by as much as 36% on 13 BIG-Bench Hard tasks without being mentioned in the explanations ([Turpin et al. 2023](https://arxiv.org/abs/2305.04388)).
4. **The human evidence on mechanisms is thin where it matters most.** Mechanisms are isolated experimentally only for insight problems, through representational change ([Knoblich et al. 1999](https://www.kognition.uni-koeln.de/literature/Knoblich_etal_1999.pdf)), and in part for alternative-uses strategies ([Gilhooly et al. 2007](https://www.researchgate.net/publication/6301467_Divergent_thinking_Strategies_for_generating_alternative_uses_for_familiar_objects); [Nusbaum & Silvia 2011](https://libres.uncg.edu/ir/uncg/f/P_Silvia_Are_2011.pdf)). For training, the evidence is a meta-regression across 70 studies. In it, training aimed at problem identification carried the largest weight (β = .48) and training aimed at idea evaluation a negative one (β = −.20) ([Scott, Leritz & Mumford 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf)). This shows which training contents co-occur with larger effects. It does not show which operation produces them.
5. **LLM findings depend on the model version, and the table should date them.**
   - Across 14 models, LLM creativity scores did not rise over 18–24 months ([Haase, Hanel & Pokutta 2025](https://arxiv.org/abs/2504.12320)).
   - A newer model partitioned knowledge worse than GPT-4o: 4.22 against 8.71 first-idea categories (Deng et al. 2026).
   - On GPT-4 chain of thought was the most diverse prompt, close to human groups ([Meincke et al. 2024](https://arxiv.org/pdf/2402.01727)). On GPT-4o, whose default output was already more diverse (0.679 against 0.585 for GPT-4), it added only 0.679 to 0.698 (Terwiesch et al. 2026).
   - Changing the format of a prompt without changing its meaning shifted accuracy by up to 76 points, and which format worked best agreed only weakly from one model to the next ([Sclar et al. 2024](https://arxiv.org/pdf/2310.11324)).

## 3. Findings per question

### Q1. Which cognitive operation does each technique act on, which account of idea generation does it assume, and has any experiment isolated the mechanism?

**Finding.** Mechanisms are isolated by experiment only for insight problems and, in part, for divergent-thinking strategies. Most techniques name an operation and infer it from outcomes. For models, interpretability work isolates internal components linked to creativity scores. No study found tests whether a prompt-level technique works in a model through the operation the human account names.

| Technique | Operation it targets | Account it assumes | Test that isolates the operation |
|--|--|--|--|
| Constraint relaxation / problem reformulation | Relaxing self-imposed constraints on the solution | Representational change (Ohlsson) | **People:** four matchstick-arithmetic experiments predicted problem difficulty and transfer from the two mechanisms, constraint relaxation and chunk decomposition, better than from surface similarity ([Knoblich et al. 1999](https://www.kognition.uni-koeln.de/literature/Knoblich_etal_1999.pdf)). An eye-movement study (N = 24) matched the predictions ([Knoblich, Ohlsson & Raney 2001](https://research.ceu.edu/en/publications/an-eye-movement-study-of-insight-problem-solving/)). With two-move problems (N = 120), difficulty tracked the degree of representational change required ([Öllinger et al. 2006](https://www.researchgate.net/publication/26450071_Heuristics_and_representational_change_in_two-move_matchstick_arithmetic_task)). Bounds: one puzzle family, which a later paper calls too narrow in variety for neuroimaging work ([Frontiers 2017](https://www.frontiersin.org/articles/10.3389/fpsyg.2017.02001/full)). **[LLM]** no test found (searched "LLM matchstick arithmetic insight"). |
| Disassembly / attribute decomposition | Chunk decomposition, re-representation of the object | Representational change | **People:** in a think-aloud protocol study of the Alternative Uses task (think-aloud n = 40, silent control n = 64), the first answers came from memory retrieval; novel uses were associated with imagined disassembly of the object, and thinking aloud did not hurt performance ([Gilhooly et al. 2007](https://www.researchgate.net/publication/6301467_Divergent_thinking_Strategies_for_generating_alternative_uses_for_familiar_objects)). Instruction in the disassembly strategy interacted with fluid intelligence: people high in Gf gained more ([Nusbaum & Silvia 2011, Study 2](https://libres.uncg.edu/ir/uncg/f/P_Silvia_Are_2011.pdf); effect sizes not seen). **[LLM]** no test found. |
| Random-stimulus / forced association | Recombination of remote associates | Remote association (Mednick) | **People:** no isolating test found in this pass. **[LLM]** GPT-4 asked to work in a random object or attribute produced about 40% more product-design ideas judged original (0/1: no matching product on Amazon, Etsy or eBay) and about 28% more original story arcs than control, with lower usefulness. Each task was scored by three of six human raters, and the paper derives the prompt from Mednick's definition ([Mehrotra, Parab & Gulwani 2024](https://arxiv.org/html/2405.06715v1)). This is an outcome test, not an isolation of the mechanism. |
| Cross-domain analogy | Relational (structural) mapping | Analogical transfer | **Both:** the first author hand-coded all 1,400 cross-domain ideas on a surface-to-structural scale. LLM ideas clustered at the structural end and human ideas at the surface end; within human ideas, structural transfer predicted utility (b = 0.21, p < .001) more than originality (b = 0.06, p = .026) ([Liu et al. 2026](https://arxiv.org/html/2603.19087)). Single coder, one study. |
| Incubation | Forgetting of misleading cues; spontaneous activation | Unconscious work vs. conscious-work accounts | **People:** the meta-analysis coded misleading cues as a moderator (29 studies) and read the different incubation effects across problem classes as evidence of different solution processes ([Sio & Ormerod 2009](https://gwern.net/doc/psychology/writing/2009-sio.pdf)). This still infers the mechanism from moderators. **[LLM]** no test found (see Q8). |
| Deferring judgment / separating evaluation from generation | Suspending evaluation | Generation–evaluation split (Osborn) | **People:** in the training meta-regression, training content stressing idea evaluation had a negative regression weight (β = −.20) on the cross-criteria effect (70 studies; [Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf), Table 6). This is a correlation across studies, not a manipulation. |
| Chain-of-thought ideation **[LLM]** | Within-session exploration against fixation | Search in a space of ideas | **[LLM]** Deng et al. separate within-session fixation, measured as the slope of new categories accumulated over 10 ideas, from between-session convergence. Chain-of-thought prompting acts on the first ([Deng, Brucks & Toubia 2026](https://arxiv.org/html/2602.20408)). This is the closest behavioural isolation of a mechanism in models found. |

**Model internals [LLM].**
- Attenuating a small set of components linked to creativity lowered creativity scores and, under fixed decoding, improved factual performance. The creativity steering directions aligned with directions linked to hallucination ([Glazer et al. 2026](https://arxiv.org/abs/2611.35273); no numbers in the abstract).
- Contrastive weight steering raised Divergent Association Task scores by up to 14 human percentile points and reduced mode collapse; its human evaluation used 720 raters. Activation steering matched it on the DAT but did not carry over to the Alternative Uses task ([Schapiro et al. 2026](https://arxiv.org/abs/2607.01433)).
- These results isolate model components; they do not map onto the human operations in the table.

**Einstellung in models [LLM].** A dataset modelled on the Remote Associates Test, with deliberate red herrings (the Only Connect Wall), was built to test fixation in language models; the abstract reports the paradigm but no numbers ([Naeini et al. 2023](https://arxiv.org/abs/2306.11167)).

### Q2. Is creativity domain-general or domain-specific, which side does each technique assume, and who benefits from the general framing?

**Finding.** The performance-based evidence favours domain specificity; the debate is not closed, because the answer depends on method. Most packaged techniques are sold as general. The one randomized test of a packaged general programme found here raised fluency and lowered originality. Who benefits commercially is argued by critics; no study measures it.

- **Domain specificity.** Ratings by expert judges of the same people's products in different domains show generally low inter-correlations. Once variance from mathematics and verbal test scores is removed, the inter-correlations "hover around zero" ([Baer 2012, review](https://textjournal.scholasticahq.com/article/31142-domain-specificity-of-creativity-theory-research-and-practice.pdf)).
- **Domain-specific training transfers only within its domain.** Middle-school students given poetry-relevant divergent-thinking exercises wrote poems that blind expert judges rated more creative than controls' poems, but their short stories were no more creative ([Baer 1996](https://textjournal.scholasticahq.com/article/31142-domain-specificity-of-creativity-theory-research-and-practice.pdf), as summarised by its author; sample size not given in the source seen).
- **The method effect.** Plucker's counterpoint: bivariate analyses and performance measures tend to show specificity, while multivariate analyses and self-report scales tend to show generality ([Baer 1998 / Plucker 1998 debate, as summarised](https://textjournal.scholasticahq.com/article/31142-domain-specificity-of-creativity-theory-research-and-practice.pdf)). Plucker later took a hybrid position, and Baer proposed a hierarchical model with a few general factors and many domain-specific ones.
- **Across 70 training studies,** the use of domain-specific exercises was barely related to effect size (r = .05, β = −.08). Realistic practice (r = .31) and domain-based performance exercises (r = .31, β = .35) were related to it. The authors conclude that training should teach general principles and show their application in a domain ([Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf), Tables 8 and 10).
- **A packaged general programme.** In a randomized experiment, a design-thinking programme was compared against the same NGO's existing science-based programme for hands-on learning, with school children in rural India (255 students according to the [ResearchGate listing](https://www.researchgate.net/publication/350289654_Does_design_thinking_training_increase_creativity_Results_from_a_field_experiment_with_middle-school_students)). It raised ideational fluency and elaboration, but the originality and flexibility of ideas were on average *lower* than in the control group ([Rao, Puranam & Singh](https://www.dfcworld.org/file2015/research_stanford.pdf)). The copy seen is hosted on the programme provider's site.
- **Who benefits.** A design conference paper describes design thinking as having emerged as a commercialised technique and collects practitioners' criticisms of it ([IDSA paper](https://www.idsa.org/wp-content/uploads/2022/09/FINAL_Paper_The-Good-the-Bad-and-the-Wicked.pdf)). A think-tank paper argues that no randomized evidence shows generic creative thinking improves when students discover information for themselves ([CIS 2022](https://www.cis.org.au/wp-content/uploads/2022/03/ap32.pdf)). These are arguments, not measurements; no study found quantifies who gains from the general framing.
- **Which side each technique assumes (inference).** Brainstorming, lateral-thinking tools and design thinking are taught as domain-free. TRIZ was derived from patents and Design Heuristics from product design, yet both are offered beyond those home domains. For an agent the question changes: a model carries material from nearly every domain, so a "general" technique applied to a model always runs on domain content (see Q3).

### Q3. If techniques work mainly as carriers of domain knowledge, what does a technique taught without domain material add, and which studies separate procedure from knowledge?

**Finding.** No human study found crosses a procedure manipulation with a knowledge manipulation in one design. In models, the cleanest separation is SkillsBench: curated procedures that carry domain material help, and procedures the model writes from its own knowledge do not. For remote association, supplying a source adds little to a model that already reaches remote concepts.

- **People.**
  - The Mumford group steered participants toward different types of knowledge by illustrating the value of applying each. On a social-innovation problem, schematic or case-based knowledge produced the best solutions and associational knowledge did not (Scott, Lonergan & Mumford 2005, as summarised in [Mumford, Medeiros & Partlow 2012](https://www.researchgate.net/publication/322405128_Creative_thinking_Processes_strategies_and_knowledge); single secondary source, numbers not seen).
  - The training meta-regression above finds realistic, domain-based practice related to larger effects ([Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf)).
  - Baer's poetry experiment shows content-bound transfer (Q2).
  - None of these isolates the procedure from the knowledge.
- **[LLM] Procedure with and without new material.**
  - SkillsBench v1 covers 86 tasks in 11 domains with deterministic verifiers, 7 agent configurations and 7,308 trajectories. Curated skills raised the average pass rate by 16.2 points; self-generated skills gave no benefit on average. Gains ran from +4.5 points in software engineering to +51.9 in healthcare, and 16 of 84 tasks got worse with curated skills. The authors conclude that "models cannot reliably author the procedural knowledge they benefit from consuming" ([Li et al. 2026, v1](https://arxiv.org/abs/2602.12670v1)).
  - Version 4 has 87 tasks and 18 configurations. There, curated skills raised the pass rate from 33.9% to 50.5%, with per-configuration gains from +4.1 to +25.7 points ([v4 abstract](https://arxiv.org/abs/2602.12670)).
  - Bounds: verifiable tasks, not open-ended ideation.
- **[LLM] Supplied knowledge in research ideation.** In ResearchAgent's ablation, both retrieved references and an entity knowledge store built from co-occurrences across papers improved the generated ideas, and the references more. Even random entities beat no augmentation ([Baek et al. 2024](https://arxiv.org/html/2404.07738v2); numbers not extracted).
- **[LLM] Supplied remote sources.** The cross-domain mapping that helped people did nothing on average for models (Q1, Q10). The authors' explanation is that models already reach distant concepts without a supplied source: a person meets about 1.7 billion words by age 60, while the open-weight models studied were pretrained on 15–18 trillion tokens ([Liu et al. 2026](https://arxiv.org/html/2603.19087)). That explanation is untested.
- **[LLM] More context does not change direction.** Neither more focal papers (5 to 100) nor different ways of selecting them closed the gap between generated and real papers on orthogonal novelty, the share of an idea lying outside the space of its topic's literature ([Liu, Butler et al. 2026](https://arxiv.org/html/2610.17439v1)).
- **Answer (inference).** Taught to an agent with no domain material, a technique adds little where the human version worked by fetching knowledge, as with remote sources and analogies. It adds more where it carries knowledge the model lacks or uses badly: curated procedures, a known failure, a constraint, a case.

### Q4. Which traits or states of the solver moderate a technique's gain, and is there a tested model analogue?

**Finding.** Three human moderators have tests: openness to experience, fluid intelligence and expertise. In models, the tested analogue of expertise is model capability. It moderates the gain from several techniques, mostly upward. Temperature is a weak lever and persona content matters more than persona prestige. No test of trait curiosity as a moderator was found.

- **People.**
  - *Openness.* Among 152 graduate students on the Alternate Uses Test, fluency correlated with rated creative value (r = 0.32, p < .001). The relation rose with openness (interaction β = 0.166, p < .025; R² from 0.27 to 0.29). For low-openness people the relation was flat ([Friis-Olivarius & Christensen 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6409333/)).
  - *Fluid intelligence.* A disassembly strategy helped high-Gf people more ([Nusbaum & Silvia 2011](https://libres.uncg.edu/ir/uncg/f/P_Silvia_Are_2011.pdf)).
  - *Expertise.* Engineering faculty fixated on an example solution and only partly perceived it. Defixation materials with alternative representations of the problem reduced their fixation ([Linsey et al. 2010](https://www.researchgate.net/publication/228915897_A_Study_of_Design_Fixation_Its_Mitigation_and_Perception_in_Engineering_Design_Faculty)). In a replication, novices fixated as much as faculty, but the same materials did not help them ([Viswanathan & Linsey 2013](https://www.researchgate.net/publication/260288991_Design_Fixation_and_Its_Mitigation_A_Study_on_the_Role_of_Expertise)). Sample sizes were not seen.
  - *Trait curiosity (interest or deprivation type):* no test of it as a moderator of a technique's gain found.
- **[LLM] Model capability as moderator.**
  - Cross-domain mapping helped only the two strongest models, and only at large distances ([Liu et al. 2026](https://arxiv.org/html/2603.19087)).
  - More capable models gained more from verbalized sampling ([Zhang et al. 2025](https://arxiv.org/abs/2510.01171)).
  - The benefit of multilingual prompting differed between high- and low-resource languages and across model sizes ([Wang et al. 2025](https://aclanthology.org/2025.emnlp-main.324/)).
  - The persona advantage narrowed, without reversing, in a newer model (Deng et al. 2026).
  - Within one model and one prompt, output ranged from below average to original, and only 0.28% of responses across 14 models reached the top 10% of human benchmarks ([Haase, Hanel & Pokutta 2025](https://arxiv.org/abs/2504.12320)).
- **[LLM] Temperature.**
  - Across temperature values (100 stories each), temperature correlated weakly with novelty and moderately with incoherence ([Peeperkorn et al. 2024](https://arxiv.org/abs/2405.00492); [data](https://github.com/maxpeeperkorn/creativity-parameter)).
  - Raising GPT-4o from 1.0 to 1.5 raised category combinations only from 89 to 97, and at 2.0 the output was often garbled (Deng et al. 2026, Appendix A).
  - Diversity was 0.618 at temperature 0 and 0.679 at 1 ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)).
- **[LLM] Persona content.**
  - "Ordinary" personas sampled from a persona dataset beat curated creative-entrepreneur personas on between-session diversity. The authors' reading is that "for the LLM, a persona is a sampling cue, not a transfer of human cognitive ability" ([Deng et al. 2026, v1](https://arxiv.org/html/2602.20408v1)).
  - In the final version of a study of 162 social roles, adding personas to system prompts did not improve accuracy on 2,410 factual questions across four model families ([Zheng, Pei & Jurgens 2024](https://arxiv.org/abs/2311.10054)). The first version had reported the opposite.
- **[LLM] Context content.** Ideas from a few-shot "Examples" prompt rated especially high on purchase intent ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)); examples also fixate people (map cluster 3).

### Q5. Which sturdier findings of creativity research have been tried on models, and which were passed over?

**Finding.** The two findings the question names have not been carried to models as tested techniques. Training on problem identification has no LLM test. Convergent-thinking methods, which beat divergent ones for people with caveats, lost to a divergence-dominant method in the one LLM comparison. Conceptual combination has LLM tests. Brainstorming-style and method-name prompts dominate the LLM literature, and simple divergence cues beat complex method prompts.

- **People.**
  - *Overall training effect:* across 70 training studies, Δ = .68 (SE .09, 90% CI .55–.81).
  - *Content:* courses built on a cognitive framework related to larger effects (r = .31, β = .24). Among targeted processes, problem identification (r = .37, β = .48), idea generation (r = .21, β = .18) and conceptual combination (r = .16, β = .14) carried the largest unique weights, and idea evaluation was negative (β = −.20).
  - *Techniques:* critical thinking (β = .26) and convergent thinking (β = .12) related positively, while imagery (r = −.21) and expressive activities (r = −.27) related negatively ([Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf), Tables 5–7).
  - *Convergent against divergent:* in a meta-analysis of 332 effect sizes, methods enhancing convergent thinking beat those enhancing divergent thinking. But the eleven convergent effect sizes were widely spread and came from short-term manipulations, not training. Complex training courses, meditation and cultural exposure were most effective (g = 0.66) ([Haase, Hanel & Gronau 2023](https://edoc.hu-berlin.de/items/a8357c0b-1e41-4eff-8ad1-fe3b5355a831)).
- **[LLM] Problem identification.** No test was found in which a model finds or reformulates the problem itself before generating. The closest test had a person pick the problem and GPT-4o generate solutions to it. This "human-picked problem" condition ranked third of ten on diversity, at 0.739 [95% CI 0.730, 0.748], against 0.679 [0.670, 0.688] for zero-shot ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2), Table 3).
- **[LLM] Conceptual combination.** Random-association prompting raised rated originality by about 40% in product design ([Mehrotra et al. 2024](https://arxiv.org/html/2405.06715v1)). Cross-domain mapping helped models only at large distances ([Liu et al. 2026](https://arxiv.org/html/2603.19087)).
- **[LLM] Convergent against divergent.** Haase and Pokutta tested three human group methods: divergence-dominant Brainwriting, the convergence-heavy Disney method and the alternating Double Diamond. The design crossed three generator models, five tasks and five LLM judges (600 ratings). Multi-agent Brainwriting scored highest on LLM-judged originality, while Disney and Double Diamond gave no significant gain. Usefulness did not differ across conditions ([Haase & Pokutta 2026](https://genaicreativity.org/icml2026/files/7/7_paper.pdf)). Bound: LLM judges only.
- **[LLM] An explicit originality goal.** All 14 models gave more original Alternative Uses answers when told to be creative rather than practical; the difference was not significant for Mistral ([Haase, Hanel & Pokutta 2025](https://arxiv.org/abs/2504.12320)).
- **[LLM] Method-name prompts.** IDEAFix ran 25 prompts on five models over 14,350 inputs: Brainstorming, C-K theory, TRIZ, Design Thinking, prospective scenarios, SCAMPER and category negation. Every method prompt beat the controls on embedding-based divergence. But "prompt strategies inspired by complex methods such as C-K theory or SCAMPER do not necessarily improve the novelty", and simpler prompts with explicit divergence cues did better ([Carichon et al. 2026](https://arxiv.org/html/2606.00875v1)). Bound: automatic metrics only.

### Q6. If a technique works in people by relieving a limitation the model does not share, what remains, and which techniques target a limitation the model has?

**Finding.** The tests that exist support the premise of the question.

- **Limits the model lacks.** Remote knowledge and fluency are two such human limits. Techniques that relieve them add little or nothing for a model: cross-domain mapping did nothing on average, and gains in fluency are what a model already produces cheaply.
- **Limits the model has.** The model's own limits are convergence between runs, typicality and fixation within a run. Techniques that target them have measurable effects on models: heterogeneous seeds, chain-of-thought exploration and verbalized sampling. Production blocking is a limit the model does not have. Even so, a build-on-others process structure such as Brainwriting still helped models on LLM-judged originality; the authors attribute this to process structure rather than to the number of agents.

The evidence:

- **Fluency is cheap for models.** A person alone produced about five ideas in 15 minutes; a person with GPT-4 produced about 200, at about USD 0.63 per idea. Among the top 10% of 400 ideas by purchase intent, 35 of 40 came from GPT-4 ([Girotra et al. 2023](https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf)). For people, a technique whose measured gain is fluency is suspect: design-thinking training raised fluency and lowered originality ([Rao, Puranam & Singh](https://www.dfcworld.org/file2015/research_stanford.pdf)).
- **Remote knowledge: a human limit the model does not share.** See the both-population cross-domain test in Q1 and Q10.
- **Fixation within a run: shared.** Within ten sequential ideas, default GPT-4o and people accumulated new categories at the same rate: β 1.023 against 1.020, out of a maximum of 3.0. Even with both interventions, sessions accumulated new categories at about a third of the theoretical maximum ([Deng et al. 2026](https://arxiv.org/html/2602.20408)). In a 48-hour prototyping comparison with graduate engineering students, ChatGPT kept iterating one concept as returns diminished, and it often fixated on the last machine listed ([AI EDAM study](https://www.cambridge.org/core/journals/ai-edam/article/chatgpt-as-an-inventor-eliciting-the-strengths-and-weaknesses-of-current-large-language-models-against-humans-in-engineering-design/1796F76E5B42020B42DCE586CF11E59B)). Generative AI also fixates its users. In a between-participants experiment (N = 60), an image generator caused more fixation on an example than image search ([Wadinambiarachchi et al., CHI 2024](https://dlnext.acm.org/doi/full/10.1145/3613904.3642919)).
- **Convergence between runs: specific to models.**
  - 99 default GPT-4o sessions covered 89 category combinations against 208 for 99 people, and ordinary personas restored 208 (Deng et al. 2026).
  - Pools of GPT-4 ideas were less diverse than those of human groups across plausible prompts ([Meincke, Mollick & Terwiesch 2024](https://arxiv.org/pdf/2402.01727)).
  - Across 23 open-weight models and 13 languages, model output clustered more tightly than human responses ([Davey et al. 2026](https://arxiv.org/abs/2610.16755v1)).
  - One account traces mode collapse to typicality bias in human preference data. Prompting a model to verbalize a distribution of responses raised creative-writing diversity 1.6–2.1× over direct prompting, without loss of factual accuracy or safety ([Zhang et al. 2025](https://arxiv.org/abs/2510.01171)).
- **Production blocking: a human limit absent in models.**
  - In multi-agent LLM systems, densely connected communication topologies caused premature convergence. Groups led by authority figures suppressed diversity more than groups led by junior agents ([Chen et al. 2026](https://arxiv.org/abs/2604.18005); no numbers in the abstract).
  - A single LLM simulating four Brainwriting roles captured about 70% of the multi-agent gain ([Haase & Pokutta 2026](https://genaicreativity.org/icml2026/files/7/7_paper.pdf)).
  - Multi-agent LLM teams beat human teams in rated creativity, Cohen's d = 1.50, on 4,541 LLM ideas against 341 human-team ideas across six tasks, driven by novelty ([Hu et al. 2026](https://arxiv.org/abs/2605.17885); how judges were blinded is not in the abstract).
- **Tedium of a contradiction matrix or morphological box:** no test found that compares the effect of these tools on people and on models.

### Q7. Can an agent be taught a technique by a prompt or skill file, and which encoding has been shown to change what a model produces?

**Finding.** The premise holds in a measured but bounded form. Several encodings change the *distribution* of outputs on meaning-based or verifiable measures, not only the wording. Two caveats limit what this shows:

- stated reasoning is not a faithful trace of how the output was produced;
- over a large corpus, prompt interventions shifted how far ideas sat from the literature but did not change their direction.

| Encoding | Test and result **[LLM]** |
|--|--|
| Step-by-step procedure (chain of thought) | For ideation, GPT-4 chain-of-thought produced the most diverse pool of the strategies tested and came close to human groups ([Meincke et al. 2024](https://arxiv.org/pdf/2402.01727)). It raised the fixation slope from 1.023 to 1.354 ([Deng et al. 2026](https://arxiv.org/html/2602.20408)). For GPT-4o, diversity was 0.698 [0.689, 0.707] against 0.679 [0.670, 0.688] zero-shot ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)). For accuracy, reasoning models gained little from chain of thought at 20–80% more time, on GPQA Diamond only ([Meincke et al. 2025](https://arxiv.org/abs/2506.07142)). |
| Assigned role / persona | No accuracy gain on 2,410 factual questions ([Zheng et al. 2024](https://arxiv.org/abs/2311.10054)). Diversity gains came from ordinary, random personas, while creative-expert personas did not change fixation: β 0.985 against 1.023 (Deng et al. 2026). Random personas reached 0.757 [0.748, 0.766] diversity against 0.679 zero-shot (Terwiesch et al. 2026). |
| Worked examples (few-shot) | Purchase-intent advantage especially pronounced with examples (Terwiesch et al. 2026). No test found of examples narrowing a model's ideas against a no-example control on a meaning-based measure. |
| Skill file (procedure plus domain material) | +16.2 to +16.6 points pass rate. Self-written skills gave no benefit, and focused skills of 2–3 modules beat comprehensive documentation ([SkillsBench](https://arxiv.org/abs/2602.12670v1)). |
| Loop step: refinement | Asking GPT-4o twice to "make this idea bolder" *cut* diversity to 0.575 [0.566, 0.584], with ideas converging on shared features such as scents (Terwiesch et al. 2026). |
| Loop step: role sequence | Brainwriting order beat Disney and Double Diamond, on LLM judges ([Haase & Pokutta 2026](https://genaicreativity.org/icml2026/files/7/7_paper.pdf)). |
| Checklist | No test found. |
| Tool | No test found in this pass for ideation. |
| Weight-level intervention (out of scope for prompts) | Weight steering raised DAT by up to 14 percentile points. Activation steering did not carry over to the Alternative Uses task ([Schapiro et al. 2026](https://arxiv.org/abs/2607.01433)). |

**Process or wording?**

- The strongest evidence that instructions change the generative process, not only wording, comes from measures that ignore surface text:
  - verifiable task outcomes (SkillsBench);
  - a meaning-based taxonomy of 28 categories in place of embeddings, where embedding measures exaggerated the human–LLM gap by two to three times (Deng et al. 2026, with κ = .704 between categorisers).
- Against it:
  - Chain-of-thought explanations omitted the biasing features that drove answers, and accuracy fell by as much as 36% ([Turpin et al. 2023](https://arxiv.org/abs/2305.04388)).
  - Personas, critic loops and extra context mainly changed distance, not direction, across 524,308 pseudo-papers ([Liu, Butler et al. 2026](https://arxiv.org/html/2610.17439v1)).
- **A test that separates the two (inference):** score outputs with a meaning-based measure or an executed outcome, and check whether the instruction's effect survives rewording of the instruction itself (see Q12).

### Q8. What is an agent's analogue of an incubation break, and has any LLM study tested a break or reset against continuous generation?

**Finding.** No LLM test of a break, delay or reset against continuous generation was found. The nearest evidence is a warning against the naive analogue: a fresh context per idea collapsed diversity. Fresh starts that each carry a *different* seed raised diversity.

- **People.** Across 117 studies the incubation effect was positive, mean d = 0.29 ([Frontiers 2016 review](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2016.01076/full), summarising [Sio & Ormerod 2009](https://gwern.net/doc/psychology/writing/2009-sio.pdf)). Divergent-thinking tasks benefited more than linguistic or visual insight problems. Longer preparation gave larger effects, and filling the break with demanding tasks gave smaller ones. For linguistic insight problems, undemanding tasks beat rest (Sio & Ormerod 2009, abstract). Incubation effects were stronger immediately than after a delay ([Gilhooly et al. 2012](http://www.janegarrison.co.uk/wp-content/uploads/2017/05/Gilhooly-et-al.-2012-Dont-wait-to-incubate-Immediate-versus-delayed-incubation-in-divergent-thinking.pdf)). One study found that a break in itself made no significant difference across groups ([Poetic Break 2025](https://www.tandfonline.com/doi/full/10.1080/10400419.2025.2466571)).
- **[LLM] The naive reset.** Generating one idea per independent GPT-4o session gave the lowest diversity of ten conditions, 0.452 [0.442, 0.461], against 0.679 [0.670, 0.688] for one continuing session ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2), Table 3).
- **[LLM] Context does not prevent repeats.** With all earlier titles in the prompt and an instruction to avoid repeats, 4,000 seed ideas still held only about 200 non-duplicates (about 5%, at cosine similarity > 0.8) ([Si, Yang & Hashimoto 2025](https://arxiv.org/pdf/2409.04109)).
- **[LLM] Seeded fresh starts.** Twenty sessions of 100 ideas, each seeded with a random persona or a random functional constraint, reached 0.757 and 0.735 (Terwiesch et al. 2026).
- **Untested recommendation.** A practitioner article advises "reinstating the LLM after each burst of ideas" to mimic incubation ([ORMS Today 2024](https://pubsonline.informs.org/do/10.1287/orms.2024.04.03/full/)); no test is reported.
- **Answer (inference).** A break by itself has no tested value for a model. What incubation is thought to do for people is drop misleading cues and self-imposed constraints. The tested model counterpart is a restart that drops the earlier framing but brings a *new* seed. A reset that keeps neither the earlier ideas nor a new seed falls back to the mode.

### Q9. Do techniques and measures validated on Western samples hold in other cultures, and does model homogeneity vary by language?

**Finding.** The test format partly drives the cultural differences in people's creativity scores. No cross-cultural test of a technique's gain, TRIZ included, was found. Model homogeneity holds in every language tested and varies with the model's competence in the language. Prompting in several languages beats single-language diversity methods, so the evidence supports pooling languages rather than choosing one.

- **People.**
  - Across 221 effect sizes from 41 studies, Western samples scored higher than Eastern ones (g = 0.329, p < .001). The gap grew with age and appeared with test-like tasks but not with game-like ones ([Barth & Stadtmann 2024](https://www.tandfonline.com/doi/abs/10.1080/10400419.2024.2369442)).
  - In a meta-analysis of gifted against non-gifted students, culture was the only significant moderator ([gifted meta-analysis 2025](https://www.tandfonline.com/doi/full/10.1080/13598139.2025.2607991)).
  - *TRIZ outside Soviet engineering schools:* no controlled cross-cultural test found in this pass (the map's TRIZ cluster covers the Russian-language channels).
- **[LLM] Homogeneity by language.**
  - Across 23 open-weight models and 13 languages, the "artificial hivemind" effect was pervasive but uneven. The size of the gap was linked to the model's competence in each language, and the effect held in three embedding spaces and a lexical metric ([Davey et al. 2026](https://arxiv.org/abs/2610.16755v1)).
  - Model output clustered tighter than human responses in every language, significant in 271 of 299 model–language cells ([Davey et al. 2026, PDF](https://arxiv.org/pdf/2610.16755v1); single source).
- **[LLM] Prompting in several languages.** Prompt variants with the cultural and linguistic cues of different cultures, with the responses pooled, consistently beat high-temperature sampling, step-by-step recall and persona prompting on GPT-4o, GPT-4o-mini and LLaMA 70B and 8B ([Wang et al. 2025](https://aclanthology.org/2025.emnlp-main.324/)).
- **People and models in several languages.** In a preregistered metaphor-ideation experiment:
  - Non-native English writers added more collective diversity than native writers, and ideation in the writer's native language gave the most diverse pools.
  - Every simulated LLM pool scored below every human pool, even with personas built from participants' real backgrounds, three model families, native-language prompting and higher temperatures ([Dong & Yakura 2026](https://arxiv.org/abs/2607.26899); no numbers in the abstract).

### Q10. What plays the role of an outsider's naivety for a model? Does simulating a distant field help, and does splitting a naive generator from an expert judge help?

**Finding.** The human outsider advantage is observational. Every model test of a simulated outsider found no gain or a loss on the measure that matters:

- a supplied distant source helped only at extreme distance;
- an "ordinary" persona helped where a "creative expert" persona did not;
- a "wild" persona that bridges distant disciplines produced *less* directional novelty than a conservative one.

Splitting roles changed distance, not direction.

- **People.** Across 166 InnoCentive science challenges and more than 12,000 scientists, solvers were more likely to win the further their own field lay from the problem's field. Women, an outer circle of the establishment, also did better ([Jeppesen & Lakhani 2010](https://pubsonline.informs.org/doi/10.1287/orsc.1090.0491)). Observational; solvers chose which problems to attempt.
- **[LLM] Simulated distance.**
  - Cross-domain mapping gave no average gain for models (b = 0.02, p = .64 for the two best). The gain appeared only at the most distant pairings (top 10%: b = 0.24, p = .024). Originality traded against feasibility (r = −0.74) ([Liu et al. 2026](https://arxiv.org/html/2603.19087)).
  - More eccentric personas and constraints did not raise diversity monotonically. They pushed ideas into regions people had not explored, where the ideas still clustered heavily ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2), Figure 5).
- **[LLM] The naive generator and the expert judge.**
  - In a five-turn ideator–judge dialogue, a "wild" ideator asked to bridge distant disciplines produced *lower* orthogonal novelty than a conservative one (wild-over-conservative win rate 36–48%, p < .05). A "wild" judge raised distance from the nearest paper (win rate 71–77% against 57–67%) but lowered orthogonal novelty ([Liu, Butler et al. 2026](https://arxiv.org/html/2610.17439v1)). Bound: embedding proxies for novelty.
  - In multi-agent systems, junior-led groups suppressed diversity less than authority-led ones ([Chen et al. 2026](https://arxiv.org/abs/2604.18005)).
- **Answer (inference).** A simulated outsider shares the training distribution and acts as a sampling cue. It moves ideas but does not reproduce the outsider's different knowledge. Knowledge the model truly lacks has to come from outside the model: a person, data, an experiment or a curated source (cf. Q3).

### Q11. Why would a hand-made technique beat the same compute spent on sampling many candidates and filtering them? Does quantity still breed quality when samples are correlated?

**Finding.** For people, more ideas bring more good ideas, with selection as the weak point. For models, correlated samples saturate. Duplicates dominate unless runs are seeded differently, though coverage of the idea space keeps improving slowly up to 1,000 ideas. Repeated sampling pays only with a verifier that scales, and common selection methods plateau. A technique beats raw sampling when it changes *which region* is sampled rather than how often.

- **People.**
  - Fluency correlated with quality (r = 0.32) and more so for open people ([Friis-Olivarius & Christensen 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6409333/)).
  - A quantity goal produced more high-quality ideas than a quality goal ([Paulus, Kohn & Arditti 2011](https://www.researchgate.net/publication/260745018_Effects_of_Quantity_and_Quality_Instructions_on_Brainstorming)).
  - More ideas raise the chance that the best idea is in the pool, but whether it gets chosen is a separate empirical question ([Utrecht dissertation *From Quantity to Quality*](https://dspace.library.uu.nl/bitstream/handle/1874/7404/full.pdf)).
- **[LLM] Saturation.**
  - About 5% of 4,000 seed ideas were unique ([Si et al. 2025](https://arxiv.org/pdf/2409.04109)).
  - Even with both interventions, sessions accumulated new categories at about a third of the theoretical maximum ([Deng et al. 2026](https://arxiv.org/html/2602.20408)).
- **[LLM] Coverage with scale.** From 100 to 1,000 GPT-4o ideas, the mean nearest-neighbour distance from human ideas to the closest LLM idea fell from 0.546 to 0.478 with no sign of a plateau. The maximum distance, for the hardest human idea to match, fell only from 0.762 to 0.711 ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)).
- **[LLM] Repeated sampling with verifiers.** Coverage, the share of problems solved by any sample, rose with the number of samples over four orders of magnitude. On SWE-bench Lite it went from 15.9% with one sample to 56% with 250. Majority voting and reward models plateaued beyond several hundred samples ([Brown et al. 2024](https://arxiv.org/abs/2407.21787)). Bound: tasks with checkable answers, not open ideation.
- **Answer (inference).** "Quantity breeds quality" holds for models only once two conditions are met: a step that removes duplicates or seeds runs differently, and a selector that scales. Without them, the 100th idea is mostly a copy and the best one is picked by a judge that plateaus.

### Q12. How long does an LLM prompting finding stay valid across model versions, families and settings, and should the table date its evidence?

**Finding.** Validity is short and cannot be predicted from one model to the next. The table should date every LLM row with the model version and plan re-tests. Which open problems a 90-day re-run would surface cannot be answered from evidence. The density of 2026 preprints among this cluster's sources signals a field that turns over within months.

- **Creativity scores did not rise.** Across 14 models and 18–24 months, scores did not improve, and GPT-4 scored worse than in earlier studies ([Haase, Hanel & Pokutta 2025](https://arxiv.org/abs/2504.12320)).
- **The same intervention behaves differently across versions.**
  - Chain of thought was the most diverse prompt for GPT-4 ([Meincke et al. 2024](https://arxiv.org/pdf/2402.01727)). For GPT-4o it added only 0.679 to 0.698, while GPT-4o's default was already above GPT-4's (0.585) ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)).
  - In a newer model, partitioning got worse (4.22 against 8.71 first-idea categories) and the persona advantage narrowed ([Deng et al. 2026](https://arxiv.org/html/2602.20408)).
  - Gains from chain of thought were marginal for reasoning models ([Meincke et al. 2025](https://arxiv.org/abs/2506.07142)).
- **Formatting alone matters.** Format changes that keep the meaning moved accuracy by up to 76 points, and format performance correlated only weakly between models ([Sclar et al. 2024](https://arxiv.org/pdf/2310.11324)).
- **Repeated runs vary.** Over 100 repetitions of each prompt on 198 GPQA questions, whether a prompt helped or hurt a given question was hard to predict ([Meincke et al. 2025, Report 1](https://arxiv.org/abs/2503.04818)).
- **Sampling settings.** Temperature moved diversity only modestly (Q4).

## 4. Open questions / further work

- **LLM incubation analogue.** No study tests a break, a delay filled with unrelated work, or a restart from a summary against continuous generation. Tried: "incubation LLM ideation", "reset context between rounds", "unrelated task delay language model".
- **LLM problem finding.** No study tests a model's own problem-finding or reformulation step against direct generation with human ratings. Tried: "prompting LLM problem finding problem construction step before ideation". A human experiment with 175 students reportedly found that problem construction did not raise originality. It was seen only in a search snippet with an uncertain citation, so it is not used above.
- **Isolating mechanisms in models.** No study checks whether a prompt technique works in a model through the operation its human account names, such as constraint relaxation or remote association.
- **Trait curiosity as a moderator.** No test found in people or models.
- **Both-population protocols.** Only three studies ran a technique on people and models through one protocol: Liu et al. 2026 (cross-domain mapping), Deng et al. 2026 (chain of thought, personas) and Dong & Yakura 2026 (languages and personas). None used executed outcomes.
- **Executed outcomes.** Every LLM result here rests on rated novelty, embedding distance or LLM judges. No technique in this cluster has an execution outcome on models.
- **Untested human-limit tools.** No test of the contradiction matrix or the morphological box on models against people.
- **Who benefits from the domain-general framing.** Asserted by critics; no measurement found.
- **Human "be creative" instruction effects** (Harrington 1975; Nusbaum, Silvia & Beaty 2014) were not fetched in this pass; they belong to the evidence-base cluster.
- **Single-source items to recheck first:**
  - the 70% share of the multi-agent gain captured by a single LLM, LLM-judged (Haase & Pokutta 2026);
  - the d = 1.50 multi-agent advantage, with judging details unseen (Hu et al. 2026);
  - the 271 of 299 cells (Davey et al. 2026);
  - the Mumford knowledge-type study (secondary summary).

## 5. Sources

People:
- [Knoblich, Ohlsson, Haider & Rhenius 1999, JEP:LMC](https://www.kognition.uni-koeln.de/literature/Knoblich_etal_1999.pdf)
- [Knoblich, Ohlsson & Raney 2001](https://research.ceu.edu/en/publications/an-eye-movement-study-of-insight-problem-solving/)
- [Öllinger et al. 2006](https://www.researchgate.net/publication/26450071_Heuristics_and_representational_change_in_two-move_matchstick_arithmetic_task)
- [Gilhooly, Fioratou, Anthony & Wynn 2007](https://www.researchgate.net/publication/6301467_Divergent_thinking_Strategies_for_generating_alternative_uses_for_familiar_objects)
- [Nusbaum & Silvia 2011, Intelligence](https://libres.uncg.edu/ir/uncg/f/P_Silvia_Are_2011.pdf)
- [Scott, Leritz & Mumford 2004, Creativity Research Journal](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf)
- [Haase, Hanel & Gronau 2023, PACA](https://edoc.hu-berlin.de/items/a8357c0b-1e41-4eff-8ad1-fe3b5355a831)
- [Baer 2012, domain specificity review (TEXT)](https://textjournal.scholasticahq.com/article/31142-domain-specificity-of-creativity-theory-research-and-practice.pdf)
- [Rao, Puranam & Singh, design-thinking experiment](https://www.dfcworld.org/file2015/research_stanford.pdf)
- [Friis-Olivarius & Christensen 2019, Frontiers](https://pmc.ncbi.nlm.nih.gov/articles/PMC6409333/)
- [Linsey et al. 2010](https://www.researchgate.net/publication/228915897_A_Study_of_Design_Fixation_Its_Mitigation_and_Perception_in_Engineering_Design_Faculty)
- [Viswanathan & Linsey 2013](https://www.researchgate.net/publication/260288991_Design_Fixation_and_Its_Mitigation_A_Study_on_the_Role_of_Expertise)
- [Sio & Ormerod 2009, Psychological Bulletin](https://gwern.net/doc/psychology/writing/2009-sio.pdf)
- [Frontiers 2016 incubation review](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2016.01076/full)
- [Gilhooly et al. 2012](http://www.janegarrison.co.uk/wp-content/uploads/2017/05/Gilhooly-et-al.-2012-Dont-wait-to-incubate-Immediate-versus-delayed-incubation-in-divergent-thinking.pdf)
- [Barth & Stadtmann 2024](https://www.tandfonline.com/doi/abs/10.1080/10400419.2024.2369442)
- [Jeppesen & Lakhani 2010, Organization Science](https://pubsonline.informs.org/doi/10.1287/orsc.1090.0491)
- [Paulus, Kohn & Arditti 2011](https://www.researchgate.net/publication/260745018_Effects_of_Quantity_and_Quality_Instructions_on_Brainstorming)
- [From Quantity to Quality, Utrecht dissertation](https://dspace.library.uu.nl/bitstream/handle/1874/7404/full.pdf)

Both populations:
- [Liu, Dubova, Conklin, Harada & Griffiths 2026, Serendipity by Design](https://arxiv.org/html/2603.19087)
- [Deng, Brucks & Toubia 2026](https://arxiv.org/html/2602.20408) (v1 quoted: [arXiv v1](https://arxiv.org/html/2602.20408v1))
- [Dong & Yakura 2026](https://arxiv.org/abs/2607.26899)

[LLM]:
- [Terwiesch, Meincke, Girotra, Mollick, Nave & Ulrich 2026](https://arxiv.org/pdf/2607.27553v2)
- [Girotra et al. 2023](https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf)
- [Meincke, Mollick & Terwiesch 2024](https://arxiv.org/pdf/2402.01727)
- [Si, Yang & Hashimoto 2025](https://arxiv.org/pdf/2409.04109)
- [Haase, Hanel & Pokutta 2025](https://arxiv.org/abs/2504.12320)
- [Haase & Pokutta 2026](https://genaicreativity.org/icml2026/files/7/7_paper.pdf)
- [Carichon et al. 2026, IDEAFix](https://arxiv.org/html/2606.00875v1)
- [Mehrotra, Parab & Gulwani 2024](https://arxiv.org/html/2405.06715v1)
- [Peeperkorn et al. 2024](https://arxiv.org/abs/2405.00492)
- [Zheng, Pei & Jurgens 2024](https://arxiv.org/abs/2311.10054)
- [Zhang et al. 2025, Verbalized Sampling](https://arxiv.org/abs/2510.01171)
- [Li et al. 2026, SkillsBench](https://arxiv.org/abs/2602.12670v1)
- [Baek et al. 2024, ResearchAgent](https://arxiv.org/html/2404.07738v2)
- [Liu, Butler, Machlanski, Bueno & Tsaftaris 2026](https://arxiv.org/html/2610.17439v1)
- [Chen et al. 2026, Diversity Collapse](https://arxiv.org/abs/2604.18005)
- [Hu et al. 2026](https://arxiv.org/abs/2605.17885)
- [Davey et al. 2026, Multilingual Artificial Hivemind](https://arxiv.org/abs/2610.16755v1)
- [Wang, Pan, Linzen & Black 2025](https://aclanthology.org/2025.emnlp-main.324/)
- [Turpin et al. 2023](https://arxiv.org/abs/2305.04388)
- [Meincke et al. 2025, Prompting Science Report 2](https://arxiv.org/abs/2506.07142)
- [Meincke et al. 2025, Prompting Science Report 1](https://arxiv.org/abs/2503.04818)
- [Sclar et al. 2024](https://arxiv.org/pdf/2310.11324)
- [Brown et al. 2024](https://arxiv.org/abs/2407.21787)
- [Glazer et al. 2026](https://arxiv.org/abs/2611.35273)
- [Schapiro et al. 2026, CreativityNeuro](https://arxiv.org/abs/2607.01433)
- [Naeini et al. 2023](https://arxiv.org/abs/2306.11167)
- [Wadinambiarachchi et al. 2024](https://dlnext.acm.org/doi/full/10.1145/3613904.3642919)
- [ChatGPT as an inventor, AI EDAM](https://www.cambridge.org/core/journals/ai-edam/article/chatgpt-as-an-inventor-eliciting-the-strengths-and-weaknesses-of-current-large-language-models-against-humans-in-engineering-design/1796F76E5B42020B42DCE586CF11E59B)
- [ORMS Today 2024](https://pubsonline.informs.org/do/10.1287/orms.2024.04.03/full/)

## 6. Candidate techniques

Each entry gives the technique, its test and result on people, its test and result on language models, one instruction to an agent, and the outcome that would refute its usefulness for an agent.

1. **Give every run its own heterogeneous seed** (an ordinary person's situation, a functional constraint, or a language) and pool the runs.
   - *People:* no test of the technique. The human analogue is observational: distant-field solvers won more often across 166 challenges ([Jeppesen & Lakhani 2010](https://pubsonline.informs.org/doi/10.1287/orsc.1090.0491)). Native-language ideation gave the most diverse human pools ([Dong & Yakura 2026](https://arxiv.org/abs/2607.26899)).
   - *LLM:*
     - Random personas: diversity 0.757 [0.748, 0.766] against 0.679 [0.670, 0.688] zero-shot. Random constraints: 0.735 [0.726, 0.744]. Random sonnets: 0.686, so the seed must relate to the task ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)).
     - Ordinary personas: 208 against 89 category combinations, equal to 99 people ([Deng et al. 2026](https://arxiv.org/html/2602.20408)).
     - Multilingual prompting beat temperature, persona and step-by-step recall ([Wang et al. 2025](https://aclanthology.org/2025.emnlp-main.324/)).
   - *Instruction:* "Before each batch of ideas, draw a different concrete starting point that bears on the task — an ordinary person's situation, a functional constraint, or a different language — generate the batch from it, then pool and deduplicate the batches."
   - *Refuted if:* at equal idea count and compute, seeded pools contain no more distinct ideas that blind human or expert raters accept as useful than unseeded pools, or their share of feasible ideas falls.

2. **Diverge in steps inside one context:** short drafts first, then make them different, then describe (chain of thought for ideation).
   - *People:* the same procedure did not change fixation (β 1.035 against 1.020, human CoT n = 83, p = .70) and slightly lowered category combinations (184 against 196) ([Deng et al. 2026](https://arxiv.org/html/2602.20408)).
   - *LLM:*
     - Fixation slope rose from 1.023 to 1.354 (Deng et al. 2026).
     - Most diverse prompt for GPT-4 ([Meincke et al. 2024](https://arxiv.org/pdf/2402.01727)).
     - For GPT-4o, diversity 0.698 [0.689, 0.707] against 0.679 [0.670, 0.688] ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)).
   - *Instruction:* "Generate short drafts of many ideas first; then rewrite them so that each differs from the others in mechanism or user; only then elaborate."
   - *Refuted if:* on the current model, the stepwise procedure gives no more distinct categories per session than direct listing on a meaning-based measure. The small GPT-4o margin suggests this may already be close.

3. **Keep earlier ideas in context; restart only with a new seed** (the tested counterpart of incubation).
   - *People:* incubation, mean d = 0.29 across 117 studies, larger for divergent thinking and with undemanding fillers ([Sio & Ormerod 2009](https://gwern.net/doc/psychology/writing/2009-sio.pdf)).
   - *LLM:* no test of a break. One-idea fresh sessions fell to 0.452 [0.442, 0.461] against 0.679 for a continuing session ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)). Only about 5% of 4,000 ideas were unique even with earlier titles in the prompt ([Si et al. 2025](https://arxiv.org/pdf/2409.04109)).
   - *Instruction:* "Do not start a fresh context without carrying forward the list of ideas so far or a new starting point; when a round stops yielding new categories, restart from a one-paragraph problem summary plus a new seed."
   - *Refuted if:* in a controlled comparison, a restart from a summary plus a seed yields no more new categories per call than continuing the same context.

4. **Map from a far, not a near, source domain, then check feasibility.**
   - *People:* 140 participants; cross-domain M = 2.93 [95% CI 2.87, 2.99] against 2.57 for user-need prompts; interaction b = 0.48 ([Liu et al. 2026](https://arxiv.org/html/2603.19087)).
   - *LLM:* no average effect (b = 0.02, p = .64); gain only for the most distant tenth of pairs (b = 0.24, p = .024), and only for the strongest models; originality–feasibility r = −0.74 (same study).
   - *Instruction:* "If you use an analogy, choose a source field semantically far from the target, transfer its structure rather than its surface, and then test the idea's feasibility separately."
   - *Refuted if:* far-source mappings, rated blind, are no more original than unaided ideas on the agent's model, or lose more feasibility than they gain originality.

5. **Force a random concept into the idea** (remote association).
   - *People:* no test found in this pass.
   - *LLM:* about +40% ideas judged original (0/1 market-existence check, 3 of 6 human raters per task) in product design, about +28% in stories, lower usefulness ([Mehrotra et al. 2024](https://arxiv.org/html/2405.06715v1)).
   - *Instruction:* "For part of the batch, pick an unrelated object or attribute at random and build an idea that uses it; mark these ideas for a usefulness check."
   - *Refuted if:* the forced-association ideas that survive the usefulness check are fewer than those of an unforced batch of equal size.

6. **Decompose the object or problem into parts before generating** (disassembly).
   - *People:* think-aloud study (n = 40) linked novel uses to imagined disassembly ([Gilhooly et al. 2007](https://www.researchgate.net/publication/6301467_Divergent_thinking_Strategies_for_generating_alternative_uses_for_familiar_objects)). Strategy instruction helped high-Gf people more ([Nusbaum & Silvia 2011](https://libres.uncg.edu/ir/uncg/f/P_Silvia_Are_2011.pdf)).
   - *LLM:* none found.
   - *Instruction:* "List the components and properties of the object or system, then generate ideas from each component in turn."
   - *Refuted if:* component-wise generation gives no more distinct accepted ideas than whole-object generation on the agent's model.

7. **Find and state the problem before solving it** (problem identification).
   - *People:* largest unique weight among training contents (r = .37, β = .48) in a meta-regression over 70 studies, correlational ([Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf)).
   - *LLM:* none found for a model's own problem finding. Human-picked problems with LLM solutions reached 0.739 [0.730, 0.748] diversity ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)).
   - *Instruction:* "Before generating solutions, write several distinct statements of the problem — whose problem, what fails, under what constraint — and generate from each."
   - *Refuted if:* ideas generated from agent-written problem statements are rated no better, or no more diverse, than ideas generated from the original prompt.

8. **Build on earlier ideas in a fixed sequence of roles** (Brainwriting order).
   - *People:* not examined in this pass (map cluster 3).
   - *LLM:* multi-agent Brainwriting highest on LLM-judged originality; Disney and Double Diamond no significant gain; a single LLM in sequence captured about 70% of the gain; 600 ratings by 5 LLM judges ([Haase & Pokutta 2026](https://genaicreativity.org/icml2026/files/7/7_paper.pdf)).
   - *Instruction:* "Run generation in rounds in which each round must extend or recombine ideas from the previous round, not restart."
   - *Refuted if:* the advantage disappears under blind human rating, or under controls that give the single-LLM condition the same distinct personas as the multi-agent one.

9. **Load curated domain material before applying any technique:** cases, constraints, known failures, in short focused form.
   - *People:* Baer's poetry training transferred to poems, not stories ([Baer 2012](https://textjournal.scholasticahq.com/article/31142-domain-specificity-of-creativity-theory-research-and-practice.pdf)). Domain-based performance exercises related to effect size (r = .31, β = .35) ([Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf)).
   - *LLM:* curated skills +16.2 points (v1) and 33.9% to 50.5% (v4); self-written skills no benefit; focused skills beat comprehensive ones ([SkillsBench](https://arxiv.org/abs/2602.12670v1)).
   - *Instruction:* "Before generating, gather two or three focused pieces of domain material from outside your own knowledge (a case, a constraint, a known failure) and generate against them; do not substitute a procedure you wrote yourself."
   - *Refuted if:* on open-ended ideation scored by blind experts or by execution, curated material raises neither quality nor diversity over the bare technique.

10. **Generate at volume only with deduplication and a scalable check.**
    - *People:* fluency–quality r = 0.32, moderated by openness ([Friis-Olivarius & Christensen 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6409333/)). A quantity goal gave more good ideas than a quality goal ([Paulus et al. 2011](https://www.researchgate.net/publication/260745018_Effects_of_Quantity_and_Quality_Instructions_on_Brainstorming)).
    - *LLM:* coverage improved from 0.546 to 0.478 mean nearest-neighbour distance between 100 and 1,000 ideas, with no plateau ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)). About 5% of 4,000 ideas were unique ([Si et al. 2025](https://arxiv.org/pdf/2409.04109)). Majority voting and reward-model selection plateaued beyond several hundred samples ([Brown et al. 2024](https://arxiv.org/abs/2407.21787)).
    - *Instruction:* "When generating many ideas, remove near-duplicates after each batch, stop when a batch adds few new ones, and send survivors to a check you did not write yourself."
    - *Refuted if:* at equal compute, the best idea chosen from the large deduplicated pool is not better under external evaluation than the best of a small seeded pool.

11. **State originality as the goal of the generation phase, separately from feasibility.**
    - *People:* not examined in this pass (map cluster 1). Training content stressing evaluation related negatively to effect size (β = −.20) ([Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf)).
    - *LLM:* all 14 models more original when told to be creative rather than practical, not significant for Mistral ([Haase et al. 2025](https://arxiv.org/abs/2504.12320)). Simple divergence cues beat complex method prompts ([IDEAFix](https://arxiv.org/html/2606.00875v1)).
    - *Instruction:* "In the generation phase, aim for originality and do not filter for feasibility; filter in a separate later phase."
    - *Refuted if:* separating the phases yields no more ideas that pass the later feasibility filter than generating with both goals at once.

12. **Not recommended on present evidence** (each refuted or null on models):
    - *Temperature as a creativity knob:* weak link to novelty, moderate link to incoherence ([Peeperkorn et al. 2024](https://arxiv.org/abs/2405.00492)); 89 to 97 combinations from 1.0 to 1.5 ([Deng et al. 2026](https://arxiv.org/html/2602.20408)).
    - *Creative-expert or "wild outsider" personas:* no fixation change (β 0.985); lower orthogonal novelty, win rate 36–48% ([Liu, Butler et al. 2026](https://arxiv.org/html/2610.17439v1)).
    - *Iterative "make it bolder" refinement:* diversity fell to 0.575 ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)).
    - *Complex method-name prompts such as C-K theory or SCAMPER:* no reliable novelty gain ([IDEAFix](https://arxiv.org/html/2606.00875v1)).
    - *Model-written skill files:* no benefit ([SkillsBench](https://arxiv.org/abs/2602.12670v1)).
    - *What would rehabilitate any of them:* a blind, human-rated or executed comparison on a current model showing a gain at equal compute.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: Route: cluster — the cluster's twelve questions were researched as one unit from the question map -->
<!-- COMPLETE -->
