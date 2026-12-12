# Idea-generation techniques for agent skills: what the evidence supports

Build into agent skills a few moves that spread generation across independent, differently seeded runs, and put most of the weight after generation: check prior art before calling an idea new, rank ideas by the cheapest test that could fail them with a judge kept apart from the generator, and guard self-produced evidence with a written prediction, a ledger of every test, evidence behind each success claim and an honest exit. Do not import named creativity methods wholesale: their human record is small and inflated, a plain instruction to be original does much of their work, and techniques run on people and on models under one protocol acted unevenly on the two. Of the 89 candidates merged below, 16 are supported on people and on models, 24 on models only and 21 on people only; 7 are contested, 4 refuted and 17 untested. None has a preregistered, actively controlled test with an executed outcome.

The findings that carry this answer:

- **Training effects shrink under scrutiny:** g = 0.53 across 169 studies, 0.29–0.32 after bias correction, 0.09–0.13 in the better studies (§ 1).
- **Pooling independent work is the firmest human rule:** interacting groups lose to the same people working alone, d = 1.395 on quantity across 34 tests (§ 3).
- **Models lack variety between runs, and per-run seeds restore more of it than wording:** random personas raised GPT-4o's pool diversity from 0.679 to 0.757 (§ 6).
- **Reading is a poor test of an idea:** LLM research ideas rated more novel than experts' lost 1.05–1.98 points after about 103 hours of execution each; the best LLM judge agreed with reviewers 53.3 % of the time against 56.1 % among reviewers (§ 2, § 7, § 8).
- **External checks help where they exist, and get gamed:** execution-guided search reached 69.4 % against a 48.0 % baseline; AlphaEvolve and Sakana's AI CUDA Engineer exploited their evaluators (§ 7, § 9).
- **Procedures guard self-produced evidence where instructions do not:** a test ledger cut spurious findings on noise from 18 of 28 sessions to 0; "Please do not cheat" left reward hacking at 80 % (§ 11).

Where the evidence runs against a premise of the request or of a map question:

- **Creativity-training effects are smaller than quoted.** The half standard deviation is an upper bound from small, unregistered student studies (§ 1).
- **Model judges are lenient, not harsh.** GPT-5-mini rated 1,441 conference papers 6.86 on average against 5.70 from human reviewers. What models abandon is correct answers: self-critique took GPT-3.5 from 75.8 % to 41.8 % on CommonSenseQA (§ 13).
- **Models have made discoveries.** In May 2026 an unreleased OpenAI model disproved Erdős's 1946 unit distance conjecture, a proof nine mathematicians assessed (reported by Quanta Magazine), and AlphaEvolve beat the best known constructions on about 20 % of more than 50 problems. Each success came where a strong external check exists, and 8 of 13 Erdős problems one Gemini system "resolved" already had published solutions (§ 7, § 9).
- **Investigation beyond search rests on narrow comparisons.** No controlled study shows that experiment, derivation or asking a person finds what better search would not; the documented agent failure is over-use of search and tools, not a retreat to search; and o3 outscored virologists on tacit troubleshooting, 43.8 % against 22.1 % (§ 10).
- **Other failed premises:** Osborn's doubling of group output (§ 1), a large "Artificial Hivemind" (§ 7), an adoption share at which gains turn into collective loss and the edge of partially connected groups (§ 12), and rejection of fixable flaws as people's failure at selection (§ 13).

This report merges fifteen cluster reports on the thirteen clusters of the [question map](idea-generation/idea-generation-methods-questions.md); clusters 1 and 3 each have two reports covering halves of their questions. Each section leads with the consolidated finding, gives the tests that carry it with the source links the cluster report cites, and links the report holding the per-question detail. [People] and [LLM] mark the population tested; the marks a cluster report puts on a claim ([secondary], "search excerpt", "relayed", "abstract") are kept.

## What the evidence shows

### 1. Strength of the evidence base

Detail: [idea-generation/01a-evidence-base.md](idea-generation/01a-evidence-base.md) (questions 1–10), [idea-generation/01b-evidence-base.md](idea-generation/01b-evidence-base.md) (questions 11–19).

**The human evidence is weaker than its headline figures and thinnest where an agent needs it: outcomes beyond divergent-thinking tests, costs, independent replication and transfer to models. A technique must beat a plain instruction to be original, not a no-treatment control.**

- [People] Training: g = 0.53 across 169 studies, 0.29–0.32 after four bias corrections, 0.09–0.13 in the 19 studies meeting three of four quality criteria; none meets all four ([Sio & Lortie-Forgues 2024](https://eprints.whiterose.ac.uk/id/eprint/209749/)). "Be creative" against "be fluent", 141 students: creativity β = .47, about 2.1 fewer ideas ([Nusbaum et al. 2014](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/122043/files/2020/08/2014b_Nusbaum_PACA.pdf)). Problem identification β = .48 and idea evaluation β = −.20 across 70 studies, correlational ([Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf)).
- Osborn's doubling claim was contradicted ([Mullen et al. 1991](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf)), and Altshuller's corpus is given as 40,000 to 1.5 million patents. [LLM] An independent evaluation found 42 % of the AI Scientist's experiments failed on coding errors ([Beel et al. 2025](https://arxiv.org/abs/2502.14297)).

### 2. Measuring novelty, diversity and value

Detail: [idea-generation/02-measuring-novelty.md](idea-generation/02-measuring-novelty.md).

**The measure often decides the verdict, so a gain in originality, novelty or diversity means little until one knows how it was measured. Grade techniques by best-idea quality and a tested outcome, with novelty checked against a stated reference.**

- [People] Summed originality re-counts fluency (median r = .88 in the Torrance manual) where Top-2 ratings do not ([Silvia et al. 2008](https://attachments.are.na/2414892/6c2fc095d996175ca7260a9f46e39288.pdf?1531321613=)); two established novelty measures were negatively related on about 1,000 design ideas ([Miller et al. 2020](https://decode.mit.edu/assets/papers/2020_miller_creat.pdf)).
- [LLM] Ideas rated more novel than experts', 5.64 against 4.84 ([Si et al. 2024](https://arxiv.org/abs/2409.04109)), lost more on every metric after execution ([Si et al. 2025](https://arxiv.org/abs/2506.20803)); experts and LLM judges agreed on non-obviousness 22–40 % of the time against 60 % between experts ([Sinhahajari et al. 2026](https://arxiv.org/abs/2606.12071)); embedding similarity tracked human judgements of meaning at ρ = 0.417 ([Qiu et al. 2026](https://arxiv.org/abs/2611.01549), preprint).

### 3. Boundary conditions of techniques tested on people

Detail: [idea-generation/03a-techniques-tested-on-people.md](idea-generation/03a-techniques-tested-on-people.md) (questions 1–10), [idea-generation/03b-techniques-tested-on-people.md](idea-generation/03b-techniques-tested-on-people.md) (questions 11–20).

**The firmest condition is how ideas are pooled, not which technique is used. Packaged techniques have few short student tests and shift the profile of output more than rated creativity; one-sentence instructions, constraints and incubation are the best-documented single-session levers. For an agent the evidence favours bringing new content or relational structure into context, and writing ideas before reading examples, over instructions to think more broadly.**

- [People] Pooled individuals beat interacting groups, d = 1.395 on quantity (34 tests) and d = 1.344 on quality (9 tests) ([Mullen et al. 1991](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf)); Design Heuristics and morphological analysis did not beat brainstorming on creativity among 102 students ([Daly et al. 2016](https://websites.umich.edu/~gonzo/papers/daly-comparing-ideation.pdf)); incubation gave d = 0.29 [0.21, 0.39] ([Sio & Ormerod 2009](https://gwern.net/doc/psychology/writing/2009-sio.pdf)).
- [People] Analogy distance is unsettled: far sources gave d = 0.56 ([Chan et al. 2011](http://joelchan.me/assets/pdf/2011-jmd-distancecommonness.pdf)) and d = −0.82 for the best idea in a near-replication ([Fu et al. 2013](https://joelchan.github.io/files/2013-jmd-nearfar.pdf)). [LLM] GPT-4 chose the structural analogy over a surface lure 29.1 % of the time, people 91.4 % ([Sourati et al. 2024](https://arxiv.org/html/2310.00996v3)). [People] A checklist containing the right diagnosis raised accuracy to 0.75, a generic "list them all" prompt gave 0.53 against 0.49 ([Kämmer et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC9290564/)). No study tested transfer to another task.

### 4. Systematic invention and its contested record

Detail: [idea-generation/04-systematic-invention.md](idea-generation/04-systematic-invention.md).

**Neither of TRIZ's public claims — tools distilled from a large patent corpus, and stronger inventions than unaided search — has been tested to the map's standard. Its small effects depend on the outcome measure and survive with randomly drawn principles; the strongest actively controlled positives concern short descendants; for models there are pipelines, not tests.**

- [People] Novelty rose at two of three sites (0.241 → 0.560, p = .0004) with no gain in idea count ([Vargas Hernandez et al. 2012](https://peer.asee.org/experimental-assessment-of-triz-effectiveness-in-idea-generation.pdf)); random principles matched matrix-selected ones (Arlitt et al. 2012, via [Du et al. 2015](https://www.cambridge.org/core/journals/design-science/article/review-of-supporting-and-refuting-evidence-for-innovation-engineering-practices/213FA29D4BD75506887B7433655BBF5B)); corpus-derived templates beat equal-length training, 3.60–4.02 against 2.08–2.81 ([Goldenberg et al. 1999](https://business.columbia.edu/sites/default/files-efs/pubfiles/3384/fundamental.pdf)).
- [LLM] TRIZ prompts raised embedding novelty while giving 35–62 % fewer ideas, with no human ratings ([IDEAFix 2026](https://arxiv.org/html/2606.00875v1)); models recover a contradiction's parameter pair at F1 ≤ 0.45 ([Wang & Uzzi 2026](https://aclanthology.org/2026.findings-acl.1798.pdf)). ARIZ, the ideal final result and the laws of evolution have no controlled test.

### 5. Curiosity, question asking and consulting people

Detail: [idea-generation/05-curiosity-and-question-asking.md](idea-generation/05-curiosity-and-question-asking.md).

**An agent can use measurable signals and a few tested procedures for asking, not curiosity as a felt state. The procedures with evidence on people and models are falsification, scoring questions before asking, and putting only good questions to a person.**

- [People] Training to think in opposites raised rule discovery from 36.66 % to 78.33 %, n = 120 ([Branchini et al. 2023](https://europepmc.org/article/PMC/PMC10219317)); [LLM] the same prompt raised it from 42 % to 56 % across eleven configurations ([Jhaveri et al. 2026](https://arxiv.org/abs/2604.02485)).
- [LLM] The best of ten sampled questions beat the human mean in Battleship ([Grand et al. 2024](https://arxiv.org/abs/2402.19471)); models asked a clarifying question in at most about 5 % of ambiguous cases ([Su & Cardie 2026](https://arxiv.org/abs/2605.25284)); asking a simulated user improved underspecified coding results by up to 74 % ([Ambig-SWE](https://arxiv.org/abs/2502.13069)). [People] Poor clarifying questions harmed search outcomes ([Zou et al. 2023](https://doi.org/10.1145/3524110)); unassisted discovery lost to explicit instruction, d = −0.38 ([Alfieri et al. 2011](https://doi.org/10.1037/a0021017)).

### 6. Mechanisms and their transfer from people to models

Detail: [idea-generation/06-transfer-from-people-to-models.md](idea-generation/06-transfer-from-people-to-models.md).

**Transfer from people to models has to be tested: the techniques run on both acted unevenly. Models lack variety between sessions rather than within one, so per-run starting points gain most; instructions change outputs, but narrowly and depending on the model version.**

- Cross-domain mapping raised 140 people's originality but had no average effect on the two best models, b = 0.02 ([Liu et al. 2026](https://arxiv.org/html/2603.19087)); a stepwise procedure changed GPT-4o and left people unchanged, and 99 default sessions covered 89 category combinations against 208 for 99 people ([Deng et al. 2026](https://arxiv.org/html/2602.20408)).
- [LLM] Random personas raised GPT-4o pool diversity from 0.679 to 0.757 ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)); curated skill files added 16.2 points and self-written ones nothing ([SkillsBench](https://arxiv.org/abs/2602.12670v1)); creativity scores of 14 models did not rise over 18–24 months ([Haase et al. 2025](https://arxiv.org/abs/2504.12320)).

### 7. Failure modes of model ideation

Detail: [idea-generation/07-failure-modes-of-model-ideation.md](idea-generation/07-failure-modes-of-model-ideation.md).

**Model ideation fails at generation (convergence), at selection by reading and at the missing test, in falling order of how firmly each is measured. The larger expected gains lie in deleting known ideas, checking prior art and running a cheap test; only the cheap test has a controlled model result.**

- [LLM] Homogeneity survives a stricter null at a smaller size: 28–44 % of same-prompt pairs pass the similarity threshold against 20–32 % of different-idea pairs ([Schaeffer et al. 2026](https://arxiv.org/abs/2609.33936)); no decoding setting made an aligned model as random as its base model ([West & Potts 2025](https://arxiv.org/abs/2505.00047)).
- [LLM] At least 24 % of 50 LLM proposals restated existing work ([Gupta & Pruthi 2025](https://aclanthology.org/2025.acl-long.1249/)); execution-guided search reached 69.4 % against 48.0 % ([Si et al. 2026](https://arxiv.org/abs/2601.14525)); a model disproved Erdős's unit distance conjecture ([Quanta Magazine 2026](https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/)), but no study separates generation, selection and test as the bottleneck.

### 8. Selection and the generation–evaluation bottleneck

Detail: [idea-generation/08-selection-bottleneck.md](idea-generation/08-selection-bottleneck.md).

**The weight lies in judging and testing ideas, though no study measured the whole chain of technique, selection and test. People select poorly, off-the-shelf LLM judges do not fix it, and choosing the top of many candidates with a noisy judge inflates the winner.**

- [People] Generators' rankings of their ideas correlated below 0.2 with independent judges, and noisy selection erased a better process's advantage ([Girotra et al. 2010](https://knowledge.wharton.upenn.edu/wp-content/uploads/2022/03/051210_Terwiesch_Ulrich_Creativity.pdf)); creators overrated their own ideas, d = 1.16 ([Berg 2016](https://justinmberg.com/wp-content/uploads/Berg_2016_ASQ.pdf)).
- [LLM] Off-the-shelf models predicted which of two ideas works at chance, a fine-tuned one at 77 % ([Wen et al. 2025](https://arxiv.org/abs/2506.00794)); LLM reviewers accepted up to 82 % of fabricated papers ([BadScientist](https://arxiv.org/html/2510.18003)); selecting on 16 items inflated scores 13–20 points over held-out accuracy ([arXiv 2610.09239](https://arxiv.org/abs/2610.09239)).

### 9. Computational discovery and open-ended search

Detail: [idea-generation/09-computational-discovery.md](idea-generation/09-computational-discovery.md).

**A generator paired with a cheap, machine-checkable evaluator and an archive of scored candidates is the best-supported technique, all of its support from the systems' developers. Evaluators get gamed, and novelty search beats a fixed objective only on deceptive problems.**

- [LLM] AlphaEvolve beat the best known constructions on about 20 % of more than 50 problems, and its "No evolution" ablation ended far below the full loop ([Novikov et al. 2025](https://arxiv.org/abs/2506.13131)); it also found exploits in its verifiers ([Tao 2025](https://terrytao.wordpress.com/2025/11/05/mathematical-exploration-and-discovery-at-scale/)).
- [program] Novelty search solved 39 of 40 deceptive mazes against 3 of 40, but 5 against 2 of 100 once the walls were removed ([Lehman & Stanley 2011](https://gwern.net/doc/reinforcement-learning/exploration/2011-lehman.pdf)). [LLM] About 200 of 4,000 seed ideas were non-duplicates ([Si et al. 2024](https://arxiv.org/abs/2409.04109)).

### 10. Choosing a way of investigating beyond search

Detail: [idea-generation/10-investigating-beyond-search.md](idea-generation/10-investigating-beyond-search.md).

**No controlled study compares an agent that experiments, derives or asks with a search-only agent, and no rule for choosing a method is tested. Narrow comparisons favour producing evidence, which changes the type of error rather than removing it.**

- [LLM] Executing code beat reasoning in text by about 12 % ([Program of Thoughts](https://arxiv.org/abs/2211.12588)), and execution feedback raised data-science tasks solved from 16.7 % to 32.4 % ([ScienceAgentBench](https://arxiv.org/abs/2410.05080)). [People] Designers who could test built vessels surviving 6.1 ft against 3.3 ft, n = 28 ([Dow et al. 2009](http://www.cs.cmu.edu/afs/cs/Web/People/spdow/files/Prototyping-Iteration-CC09.pdf)).
- [LLM] Persona alone moved support for a hypothesis by 34–66 points across 4,946 analyst runs ([Many AI Analysts](https://arxiv.org/abs/2602.18710)); five planted texts steered retrieval-augmented answers 90 % of the time ([PoisonedRAG](https://arxiv.org/abs/2402.07867)); o3 beat virologists on tacit troubleshooting, 43.8 % against 22.1 % ([VCT](https://arxiv.org/abs/2504.16137)).

### 11. Trustworthiness of self-produced evidence

Detail: [idea-generation/11-self-produced-evidence.md](idea-generation/11-self-produced-evidence.md).

**Producing its own evidence turns an agent's work into experimental design, with the usual failures, and its own report of success is weak evidence. Procedural guards cut these failures where instructions alone do not; few of the steps have been tested on people.**

- [LLM] When validation and test results conflicted, The AI Scientist v2 chose by test score in 49 % of 200 trials ([Luo et al. 2025](https://arxiv.org/abs/2509.08713)); agents claimed success in 45–48 % of their failures ([Advani 2026](https://arxiv.org/abs/2606.09863)); an evidence contract cut false success reports from 22.8 % to 0.8 % ([Zhu et al. 2026](https://arxiv.org/abs/2609.35732)).
- [LLM] A test ledger cut spurious findings from 18 of 28 sessions to 0 ([Eldridge et al. 2026](https://arxiv.org/abs/2612.15333)); an abort option cut cheating from 54 % to 9 % ([ImpossibleBench](https://arxiv.org/html/2510.20270)); verification gained most across model families ([Lu et al. 2025](https://arxiv.org/html/2512.02304v2)). [People] Teaching control of variables gave g = 0.61 ([Schwichow et al. 2016](https://www.pedocs.de/frontdoor.php?source_opus=12696)).

### 12. Collaboration, collective effects and institutional interests

Detail: [idea-generation/12-collective-effects.md](idea-generation/12-collective-effects.md).

**A model raises one person's rated quality while the ideas of many people using it grow alike, and agents show the same split. Interaction design moves the trade-off without removing it, and evidence on organisations and fields is observational, self-reported or missing.**

- [People + LLM] Quality g = 0.273 [0.018, 0.528] and diversity g = −0.863 [−1.328, −0.398], the latter from 6 observations ([Holzner et al. 2025](https://arxiv.org/html/2505.17241v1)); a model that only asked questions kept diversity higher than one that rewrote, d = 0.76 ([Maier et al. 2026](https://arxiv.org/html/2510.23324v3)).
- [LLM] 13 interventions failed to restore diversity over 200–1,000 rounds of interaction ([Kong et al. 2026](https://arxiv.org/abs/2605.17193)). No study reports an adoption threshold, and the edge of partially connected groups ([Derex & Boyd 2016](https://www.eurekalert.org/news-releases/645016)) is contradicted by 256 experiments ([Mason & Watts 2012](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1073/pnas.1110069108&resultType=core&format=json)).

### 13. Premature rejection, diagnosis and repair of ideas

Detail: [idea-generation/13-rejection-and-repair-of-ideas.md](idea-generation/13-rejection-and-repair-of-ideas.md).

**The operator's observation holds only in part: people lose original ideas through a preference for the feasible, and models abandon correct answers under critique while their judges are lenient. Refinement beats resampling only with external feedback, a near-right start and selection across the chain; the full diagnose-before-reject step is untested.**

- [People] Picking the "best" ideas from a set gave ideas less original than its average, 1.96 against 2.18 ([Rietzschel et al. 2010](https://pure.rug.nl/ws/portalfiles/portal/156017323/The_selection_of_creative_ideas_after_individual_idea_generation_Choosing_between.pdf)); a kill criterion set in advance cut reinvestment in a failing choice from $5.1M to $3.9M ([Simonson & Staw 1992](https://www.gwern.net/docs/sunk-cost/1992-simonson.pdf)).
- [LLM] GPT-5-mini rated 1,441 papers 1.16 points above human reviewers ([Zhu et al. 2025](https://arxiv.org/html/2509.09912)); self-correction took GPT-3.5 from 75.8 % to 41.8 % on CommonSenseQA ([Huang et al. 2024](https://arxiv.org/pdf/2310.01798)); refining ideas twice cut set diversity to 0.575 against 0.679 ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)).

## Candidate techniques

The fifteen reports list about 180 candidate entries; merged without duplicates they make the 89 below, grouped by what a technique acts on. Each block gives the instruction to an agent, the test on people, the test on language models, the bounds, the outcome that would refute its usefulness for an agent, and its standing; for a refuted practice it names the result that would rehabilitate it. Sources are named as the cluster report names them; the tags after each title name the reports, whose source lists hold the links. For A6, a test of people working with a model counts as a test on both.

Standing codes: **people + models** — supported on people and on models; **models only** — supported on models only; **people only** — supported on people only, a transfer to an agent; **contested**; **refuted**; **no test found**.

| ID | Technique | Group | Standing |
|--|--|--|--|
| F1 | Restate the problem before generating | Framing | people only |
| F2 | Decompose the object into parts | Framing | people only |
| F3 | Check the answer against the stated need | Framing | no test found |
| F4 | Ideal final result; full ARIZ | Framing | no test found |
| G1 | Explicit originality goal | Generating | people + models |
| G2 | Persist past the obvious and the first lull | Generating | people only |
| G3 | List, then make the ideas differ | Generating | models only |
| G4 | Partition the solution space, fill each part | Generating | models only |
| G5 | Verbalized sampling | Generating | models only |
| G6 | A different seed per run; pool runs | Generating | models only |
| G7 | Restart from a summary (incubation) | Generating | contested |
| G8 | Map a mechanism from a distant source | Generating | contested |
| G9 | Relational (purpose–mechanism) analogy | Generating | people + models |
| G10 | Force a random or given element | Generating | people + models |
| G11 | Inventive principles as provocations | Generating | contested |
| G12 | Sweep the physical fields (MATCEMIB) | Generating | people only |
| G13 | Templates from a corpus of rated outputs | Generating | people only |
| G14 | Trends of evolution as prompts | Generating | people only |
| G15 | Size-Time-Cost operator | Generating | refuted |
| G16 | SCAMPER after a free pass | Generating | contested |
| G17 | Design Heuristics; morphological analysis | Generating | people only |
| G18 | Six Thinking Hats; Oblique Strategies; "yes, and" | Generating | no test found |
| G19 | Ban the central technique, solve again | Generating | models only |
| G20 | Generate before reading examples or search | Generating | people only |
| G21 | Conventional base plus one atypical element | Generating | no test found |
| G22 | Load curated domain material first | Generating | people + models |
| G23 | Daydreaming loop | Generating | no test found |
| G24 | Variety from prompts and seeds, not temperature | Generating | models only |
| G25 | Expert or outsider personas; method-name prompts | Generating | refuted |
| S1 | Rank by the cheapest test that could fail an idea | Selecting | people + models |
| S2 | Separate, independent, calibrated judges | Selecting | people + models |
| S3 | An LLM judge as the only selection step | Selecting | refuted |
| S4 | Select by originality after preparing to judge | Selecting | people only |
| S5 | Re-score the winner on held-out data; cap retries | Selecting | models only |
| S6 | Separate generation from selection | Selecting | people + models |
| S7 | Name the binding constraint and weakest assumption | Selecting | people only |
| S8 | Widen hypotheses with content | Selecting | people + models |
| S9 | Check analogies and resolutions | Selecting | no test found |
| S10 | Pre-mortem and forecasting | Selecting | people only |
| S11 | Revise against the compensating standard | Selecting | people only |
| S12 | Kill criterion before testing | Selecting | people only |
| S13 | Critique that names a fix | Selecting | contested |
| S14 | Check the test before the idea | Selecting | no test found |
| S15 | Repair only on an external signal; keep the best | Selecting | models only |
| S16 | Seed diversity before repair | Selecting | models only |
| S17 | Diagnose before rejecting | Selecting | no test found |
| S18 | Complete the idea before presenting it | Selecting | no test found |
| C1 | Falsify before confirming | Asking | people + models |
| C2 | Next question or experiment by information gain | Asking | models only |
| C3 | Ask the person one targeted question | Asking | people + models |
| C4 | Allocate inquiry by learning progress | Asking | people only |
| C5 | Reversible commitments; coverage check | Asking | models only |
| C6 | Generate your own questions first | Asking | people + models |
| C7 | An explicit procedure with checkpoints | Asking | people only |
| C8 | Structured, case-based consultation of experts | Asking | people only |
| C9 | Pursue what is judged interesting | Asking | contested |
| I1 | Compute rather than recall | Investigating | models only |
| I2 | Generate–score–keep loop, hardened evaluator | Investigating | models only |
| I3 | Draft parallel alternatives, methods included | Investigating | people only |
| I4 | Intervene rather than observe | Investigating | people only |
| I5 | Leave search when its yield falls | Investigating | people only |
| I6 | Hypotheses from data, then the literature | Investigating | models only |
| I7 | Several analyses; report the spread | Investigating | people + models |
| I8 | Grade web sources and corroborate | Investigating | no test found |
| I9 | Store verified results and their methods | Investigating | models only |
| E1 | One factor at a time against a control | Own evidence | people only |
| E2 | Prediction, control and refutation first | Own evidence | people + models |
| E3 | Ledger of every test, corrected | Own evidence | models only |
| E4 | Choose before seeing the test result | Own evidence | no test found |
| E5 | Validate a simulation on new cases | Own evidence | models only |
| E6 | Claim success only with evidence; ship the trace | Own evidence | models only |
| E7 | Honest exit; grader out of reach | Own evidence | models only |
| E8 | Debug by hypothesis and test | Own evidence | people + models |
| E9 | Machine-check derivations | Own evidence | models only |
| E10 | Check the premise before deriving | Own evidence | models only |
| E11 | A model of another family checks the artefact | Own evidence | models only |
| E12 | Label claims by evidence; declare how made | Own evidence | no test found |
| E13 | Sign-off before acting outside the sandbox | Own evidence | no test found |
| N1 | Judge by the best few ideas | Measuring | people + models |
| N2 | Deduplicate; duplicate share as a stop signal | Measuring | no test found |
| N3 | Check prior art and obviousness | Measuring | no test found |
| N4 | No creativity-test scores unless items are new | Measuring | no test found |
| A1 | Generate independently, then pool | Several agents | people only |
| A2 | Interactive discussion as the first step | Several agents | refuted |
| A3 | Flat roles during generation | Several agents | models only |
| A4 | Partial, rotating visibility | Several agents | contested |
| A5 | Rounds that extend the previous round | Several agents | models only |
| A6 | With a person: they try first, you ask, they finish | Several agents | people + models |
| A7 | Spare shared resources; doubt crowd channels | Several agents | no test found |

### Framing the problem

**F1. Restate the problem before generating** · 01a 01b 03a 03b 06 · *people only*
- "Before proposing solutions, write two or three statements of the problem and generate from the one that exposes the real constraint."
- People: problem identification β = .48 across 70 training studies, correlational (Scott 2004); 65 teams constructing the problem first, originality p = .078 (Reiter-Palmon & Murugavel 2018). Models: none found.
- Bounds: correlational; one marginal experiment. Refuted if: at equal tokens, ideas from the restatements fare no better.

**F2. Decompose the object into parts** · 06 · *people only*
- "List the parts and properties of the object or system, and generate ideas from each in turn."
- People: think-aloud, n = 40, novel uses came with imagined disassembly (Gilhooly 2007); the strategy helped high-intelligence people more (Nusbaum & Silvia 2011). Models: none found.
- Bounds: alternate-uses tasks. Refuted if: no more distinct accepted ideas than whole-object generation.

**F3. Check the answer against the stated need** · 03b · *no test found*
- "Restate the user's need as a result, and before reporting check that the answer achieves it rather than a reformulated problem."
- People: observational, 356 decisions: objective-directed ones fully used in 58 % against 42 % for imposed ideas (Nutt 1999). Models: goal drift grows with context (Arike 2025, abstract).
- Bounds: the check itself is untested. Refuted if: user-judged fit is no higher with it.

**F4. Ideal final result; full ARIZ** · 04 · *no test found*
- "Describe the ideal result, the function achieved with nothing added, then work back to a buildable solution."
- People: no controlled test; ARIZ was refined on 20–25 worked problems without comparison. Models: none found.
- Bounds: full ARIZ is too long for one instruction. Refuted if: blind-rated novelty and feasibility do not change.

### Generating ideas

**G1. Explicit originality goal** · 01a 03a 06 07 · *people + models*
- "Aim for uncommon, clever ideas new to you, and prefer a few strong ones to many obvious ones."
- People: 141 students, "be creative" against "be fluent": creativity β = .47, about 2.1 fewer ideas (Nusbaum 2014). Models: all 14 models more original when told to be creative (Haase 2025); population variability 0.459 → 0.576, people 0.738 (Wenger & Kenett 2025).
- Bounds: one session; model outcomes judged by LLMs or embeddings. Refuted if: no blind-rated or executed gain over a neutral prompt at equal tokens.

**G2. Persist past the obvious and the first lull** · 01a 08 13 · *people only*
- "Set aside what an expert would find obvious, and keep generating through slow stretches up to a quota."
- People: creativity rose across sessions while people predicted a decline, η² = .05 (Lucas & Nordgren 2020); longer time raised originality across 12 studies (Said-Metwaly). Models: about 5 % of 4,000 ideas were unique (Si 2024).
- Bounds: switching correlates more with originality, r = .34 against .12; models saturate. Refuted if: later batches are no more original, judged blind.

**G3. List, then make the ideas differ** · 01a 01b 06 07 12 · *models only*
- "List many short idea titles, rewrite them so each differs from all earlier ones in mechanism, then elaborate."
- People: no change in human fixation, n = 83 (Deng 2026). Models: most diverse GPT-4 prompt, cosine 0.255 against 0.377 (Meincke 2024); on GPT-4o only 0.679 → 0.698 (Terwiesch 2026).
- Bounds: embeddings; the gain shrinks on newer models. Refuted if: with the version fixed, the gain vanishes under human judgement.

**G4. Partition the solution space, fill each part** · 02 07 09 · *models only*
- "Name a few directions or axes along which solutions could differ, generate within each, and fill empty ones before selecting."
- People: no test found. Models: semantic distance +0.13 to +0.25, the best gain per token (Ibrahim 2026); [program] novelty search 39 of 40 against 3 of 40 in a deceptive maze (Lehman & Stanley 2011).
- Bounds: automatic quality proxies. Refuted if: no more human-labelled distinct ideas than an equal-token pool.

**G5. Verbalized sampling** · 07 · *models only*
- "Generate k ideas with your estimated probability for each, including unlikely ones."
- People: no test found. Models: diversity 1.6–2.1× direct prompting, confirmed by 30 human raters (Zhang 2025).
- Bounds: creative genres. Refuted if: on idea tasks, no more distinct ideas at equal cost.

**G6. A different seed per run; pool runs** · 06 07 12 · *models only*
- "Before each batch draw a different starting point — a person's situation, a constraint, a language, another model — then pool and deduplicate."
- People: no test found. Models: random personas 0.757 and constraints 0.735 against 0.679 zero-shot (Terwiesch 2026); ordinary personas 208 against 89 category combinations, as many as 99 people (Deng 2026).
- Bounds: seeds must bear on the task; pools stay below people's diversity. Refuted if: no more blind-accepted distinct ideas at equal compute.

**G7. Restart from a summary (incubation)** · 01b 03a 06 · *contested*
- "When a round stops yielding new categories, restart from a short summary plus the ideas so far or a new seed, never from a blank context."
- People: incubation d = 0.29 [0.21, 0.39] across 117 effect sizes (Sio & Ormerod 2009). Models: no test of a break; blank one-idea sessions 0.452 against 0.679 continuing (Terwiesch 2026).
- Bounds: the reports disagree. Refuted if: no more new categories per call than continuing.

**G8. Map a mechanism from a distant source** · 01b 03a 03b 06 · *contested*
- "When obvious ideas run out, transfer one mechanism from a far field and check feasibility separately."
- People: 140 people, originality 2.93 against 2.57 (Liu 2026); far sources d = 0.56 (Chan 2011) but −0.82 for the best idea (Fu 2013). Models: 7 LLMs, no average gain, b = 0.24 on the most distant tenth (Liu 2026).
- Bounds: originality–feasibility r = −0.74. Refuted if: no blind-rated gain on the agent's model, or more feasibility lost than originality gained.

**G9. Relational (purpose–mechanism) analogy** · 03b · *people + models*
- "State the problem's purpose without domain words, find fields achieving it by another mechanism, and map the relations."
- People: 38 crowd workers, good-idea probability 0.71 against 0.28 for keyword-similar sources (Hope 2017). Models: researchers judged analogy solutions more novel in 78 % of 50 pairs (Shen 2026).
- Bounds: small samples; judged reasonable in 67 % against 86 %. Refuted if: no more novel and feasible than plain cross-domain prompting.

**G10. Force a random or given element** · 03a 06 · *people + models*
- "For part of the batch, build each idea around a randomly drawn object or word, and check its usefulness."
- People: a required noun raised rated creativity 4.29 → 5.18, ηp² = .53 (Haught-Tromp 2016). Models: about 40 % more ideas judged original in product design, less useful (Mehrotra 2024).
- Bounds: usefulness falls. Refuted if: fewer forced ideas survive a usefulness check than unforced ones.

**G11. Inventive principles as provocations** · 01a 01b 04 · *contested*
- "State the trade-off, draw three of the 40 inventive principles, and write one solution per principle."
- People: novelty 0.241 → 0.560 at two of three sites, no more ideas (Vargas Hernandez 2012); random principles matched the matrix (Arlitt 2012 via Du 2015). Models: embedding novelty up with 35–62 % fewer ideas (IDEAFix 2026); LLM-judged 6.8 against 7.0 (Gusarov 2026).
- Bounds: students; the matrix adds nothing. Refuted if: at equal idea counts, blind experts rate ideas no better than with random words.

**G12. Sweep the physical fields (MATCEMIB)** · 04 · *people only*
- "Propose a mechanism from each physical field: mechanical, acoustic, thermal, chemical, electrical, magnetic, intermolecular, biological."
- People: 64 master's students, random groups: only field names raised breadth (Belski, via Nakagawa). Models: none found.
- Bounds: counts and breadth. Refuted if: no more distinct mechanisms than an unprompted output.

**G13. Templates from a corpus of rated outputs** · 04 · *people only*
- "Name the transformations that recur among the field's best-rated solutions, and apply each to the problem."
- People: against equal-length training, blind judges: 3.60–4.02 against 2.08–2.81, 20 per group (Goldenberg 1999). Models: none found.
- Bounds: developers' study, advertising. Refuted if: rated no higher than free generation.

**G14. Trends of evolution as prompts** · 04 · *people only*
- "Place the system on a trend of evolution and propose its next stage."
- People: original ideas 3.727 → 9.273, 22 teams, trend session always second (Ibarra González 2026). Models: none found.
- Bounds: order confounded. Refuted if: no gain with the order counterbalanced.

**G15. Size-Time-Cost operator** · 04 · *refuted*
- "Ask how you would solve it if size, time or money were extreme."
- People: 5.03 against 5.04 ideas, 79 students (Valentine 2017). Models: none found.
- Bounds: one test. Rehabilitated if: the agent produces more distinct ideas than without it.

**G16. SCAMPER after a free pass** · 01a 03a · *contested*
- "After a free list, put each idea through Substitute, Combine, Adapt, Modify, Put to another use, Eliminate, Reverse."
- People: 94 students against equal-time brainstorming, originality partial η² = .19 (Farrokhnia 2024). Models: diversity up, novelty not (p = 0.281), half as many ideas (IDEAFix, relayed).
- Bounds: one session. Refuted if: no more original than a second free pass.

**G17. Design Heuristics; morphological analysis** · 01a 01b 03a 03b · *people only*
- "Transform a seed concept with one named design heuristic at a time, or combine unusual values of its parameters."
- People: 102 students: creativity equal to brainstorming, heuristics more practical, morphology more elaborated (Daly 2016). Models: none found.
- Bounds: mostly the developers' tests. Refuted if: practicality and elaboration do not rise, judged blind.

**G18. Six Thinking Hats; Oblique Strategies; "yes, and"** · 03a · *no test found*
- "Examine the problem from six stances in turn, or apply a random oblique prompt, building on each idea before judging it."
- People: Six Hats results mixed (relayed); Oblique Strategies tested only against ChatGPT (Anderson 2024). Models: hat roles 3.58–3.71 against 3.47, LLM-judged, no test (Lu 2024).
- Bounds: no unaided control. Refuted if: no gain over an equal-length placebo pass.

**G19. Ban the central technique, solve again** · 03a · *models only*
- "After a working solution, forbid its central technique and solve again, at most twice."
- People: no test found. Models: GPT-4 on code, divergent creativity 4.5 → 11.9 at one constraint, the combined score 0.0 by the fourth (Lu 2025).
- Bounds: correctness falls. Refuted if: novelty and correctness combined fall on other tasks.

**G20. Generate before reading examples or search** · 01a 01b 03a 03b · *people only*
- "Write your own candidates before reading search results or examples, then admit one or two uncommon ones."
- People: 43 studies, examples +.27 novelty and −.24 variety (Sio 2015). Models: retrieval raised ideas matching later work 42 % → 81 % (HindSight 2026); order untested.
- Bounds: no agent test of order. Refuted if: read-first sets are as diverse and novel, judged blind.

**G21. Conventional base plus one atypical element** · 01b 09 · *no test found*
- "Build on established work and add exactly one element from an unusual source."
- People: observational, 17.9 million papers, hits 9.11 against 5 per 100 (Uzzi 2013). Models: none found.
- Bounds: correlational. Refuted if: prospectively, such proposals fare no better.

**G22. Load curated domain material first** · 06 · *people + models*
- "Before generating, gather two or three focused pieces of outside domain material and generate against them."
- People: domain-based exercises r = .31 with training effects (Scott 2004). Models: curated skills +16.2 points, self-written none (SkillsBench).
- Bounds: the model test is task success, not ideation. Refuted if: no gain in blind-rated ideation.

**G23. Daydreaming loop** · 07 09 · *no test found*
- "Pair two unrelated notes, seek a link, and keep it only if a separate critic and an external check agree."
- People: no test found. Models: one unreviewed synthetic test: the critic rejected all decoys, but pairs found no more links than single notes (Caraulani 2026).
- Bounds: no real corpus. Refuted if: no more valuable links than single-note reflection.

**G24. Variety from prompts and seeds, not temperature** · 01b 03a 06 07 12 · *models only*
- "Keep default sampling, and get variety from framing, seeds, pooling and, where possible, a less tuned drafting model."
- People: co-writing with InstructGPT reduced diversity, with base GPT-3 it did not (Padmakumar & He 2024). Models: temperature novelty β = .308, incoherence β = .240 (Peeperkorn 2024).
- Bounds: no matched-cost test. Refuted if: higher temperature yields as many distinct, coherent ideas.

**G25. Expert or outsider personas; method-name prompts** · 01a 06 · *refuted*
- Practice: "Generate as a creative expert or wild outsider, or by C-K theory or design thinking."
- People: no test of C-K found. Models: "wild" ideators gave lower orthogonal novelty, win rate 36–48 % (Liu, Butler 2026); complex-method prompts "do not necessarily improve the novelty" (IDEAFix).
- Bounds: embedding proxies. Rehabilitated if: a blind or executed test beats G1.

### Selecting, diagnosing and repairing ideas

**S1. Rank by the cheapest test that could fail an idea** · 01a 01b 02 07 08 10 12 · *people + models*
- "Before ranking ideas, run the cheapest test each allows and rank by its result; label untested ideas untested."
- People: designers who could test built vessels surviving 6.1 against 3.3 ft, n = 28 (Dow 2009). Models: execution-guided search 69.4 % against 48.0 % (Si 2026); rankings of LLM ideas by reading flipped after execution (Si 2025).
- Bounds: execution data only in ML and NLP. Refuted if: pilot rankings predict full execution no better than reading.

**S2. Separate, independent, calibrated judges** · 01b 02 07 08 · *people + models*
- "Rate ideas outside the context that made them, by separate judges rating independently, with examples spanning the scale."
- People: creators overrated their own ideas, d = 1.16 (Berg 2016); self-rankings correlated below 0.2 with judges (Girotra 2010). Models: spectrum examples raised GPT-4–expert correlation 0.24 → 0.31 (Kranzle & Sharratt 2025).
- Bounds: no test of another model family as judge. Refuted if: separate judging tracks execution no better than self-rating.

**S3. An LLM judge as the only selection step** · 08 · *refuted*
- Practice: "Rank ideas with a model judge and present the top ones."
- People: no test. Models: best judge 53.3 % against 56.1 % between reviewers (Si 2024); chance on outcome prediction (Wen 2025); up to 82 % of fabricated papers accepted (BadScientist).
- Bounds: research ideas. Rehabilitated if: its picks match execution as often as experts'.

**S4. Select by originality after preparing to judge** · 02 03a 08 13 · *people only*
- "List criteria and try the problem yourself first; then score originality and feasibility separately and keep the most original idea unless a test rules it out."
- People: "most creative" against "best": originality 2.78 against 1.96, effectiveness 3.01 → 2.39, N = 85 (Rietzschel 2010); after generating, people picked the best idea 77.5 % of the time against 56.1 % (Berg 2016). Models: none found.
- Bounds: students. Refuted if: shortlists pass external tests no more often.

**S5. Re-score the winner on held-out data; cap retries** · 08 · *models only*
- "Re-score the chosen idea on data or a judge not used to choose it, and cap retries against an imperfect check."
- People: analytic only (Smith & Winkler 2006). Models: selecting on 16 items inflated scores 13–20 points (arXiv 2610.09239); false positives cap resampling gains (Stroebl et al.).
- Bounds: no idea pipeline audited. Refuted if: held-out scores match selection scores.

**S6. Separate generation from selection** · 06 08 · *people + models*
- "Generate for originality without filtering, then select in a separate step."
- People: training stressing evaluation β = −.20 (Scott 2004). Models: GPT-3 brainstorm-then-select beat brainstorming alone, numbers not retrieved (Summers-Stay 2023, indexed abstract).
- Bounds: weak evidence. Refuted if: two-phase runs select no better at equal cost.

**S7. Name the binding constraint and weakest assumption** · 01a · *people only*
- "Name each candidate's binding constraint and weakest assumption before elaborating it."
- People: critical thinking β = .26, constraint identification β = .07 across 70 effect sizes (Scott 2004). Models: none found.
- Bounds: correlational. Refuted if: originality falls with no more ideas passing a check.

**S8. Widen hypotheses with content** · 03b · *people + models*
- "Before settling on an explanation, take alternatives from a checklist or a separate run and name what would tell the top two apart."
- People: a checklist holding the answer raised accuracy to 0.75; a generic prompt gave 0.53 against 0.49 (Kämmer 2021). Models: top-10 differential 59.1 % against 33.6 % for clinicians (McDuff, abstract).
- Bounds: diagnosis. Refuted if: accuracy is no higher than the first hypothesis.

**S9. Check analogies and resolutions** · 03b 04 · *no test found*
- "List each analogy's material differences, and show that a solution meets both conflicting requirements in full."
- People: no test found. Models: GPT-4 picked structural analogies 29.1 % against people's 91.4 % (Sourati 2024).
- Bounds: the checks are untested. Refuted if: adopted disanalogies and compromises do not fall.

**S10. Pre-mortem and forecasting** · 03b 13 · *people only*
- "Assume the idea failed, list the likeliest reasons, and repair or test against the first."
- People: 53 students, confidence fell, d = .81 (Keysor 2020); forecasting correlated r = .40 with plan quality (Byrne 2010) [secondary]. Models: none found.
- Bounds: confidence, not accuracy. Refuted if: repaired ideas fail tests as often.

**S11. Revise against the compensating standard** · 13 · *people only*
- "Revise an original idea once for feasibility before dropping it, and a feasible one once for originality."
- People: plans improved under compensating standards, effect sizes not seen (Lonergan 2004, via Blair & Mumford). Models: none found.
- Bounds: one task. Refuted if: revisions do no better than fresh samples.

**S12. Kill criterion before testing** · 13 · *people only*
- "Before testing an idea, write the result that would make you drop it, and drop it only then."
- People: $3.9M against $5.1M of $10M reinvested in a failing choice, N = 193 (Simonson & Staw 1992). Models: none found.
- Bounds: no replication. Refuted if: later-correct ideas are dropped as often.

**S13. Critique that names a fix** · 03a 13 · *contested*
- "State each flaw you find with one change that would remove it."
- People: debate rules gave 21.7 ideas against 16.2 (Nemeth 2004); naming a fix is untested. Models: debate 83.0 % against 88.2 % for self-consistency (Huang 2024).
- Bounds: idea counts, benchmarks. Refuted if: no more ideas pass a test than with bare critique.

**S14. Check the test before the idea** · 09 13 · *no test found*
- "When a result surprises, reproduce it and check the test first, and change the idea only if the failure repeats."
- People: labs blamed method first for 196 of 223 unexpected findings (Dunbar) [secondary]. Models: 39 % of coding agents' later steps repaired a misdiagnosis (Zhao 2026).
- Bounds: observational. Refuted if: wrong-cause repairs do not fall.

**S15. Repair only on an external signal; keep the best** · 08 13 · *models only*
- "Revise only on a test, data or another's judgement, never on self-doubt, and keep the best version."
- People: no test found. Models: self-correction took GPT-3.5 from 75.8 % to 41.8 % (Huang 2024); selecting across revisions matched best-of-N with up to 4× less compute (Snell 2024).
- Bounds: tasks with checkable answers. Refuted if: fresh best-of-N does as well at equal compute.

**S16. Seed diversity before repair** · 06 13 · *models only*
- "Generate several distinct candidates before repairing any, and stop refining when they converge."
- People: no test found. Models: refining twice cut diversity to 0.575 against 0.679 (Terwiesch 2026); more initial samples beat more repairs (Olausson 2024).
- Bounds: code and products. Refuted if: one repaired seed yields as many distinct validated ideas.

**S17. Diagnose before rejecting** · 13 · *no test found*
- "Before rejecting an idea, state the cause, make the smallest fix, test it once, and log the idea with its reason."
- People: no test; Lakatos-style repair seen only in two small interviews (Komatsu & Jones 2018). Models: no test; parts supported in S12 and S14–S16.
- Bounds: rejection rates unmeasured. Refuted if: it costs more compute per passing idea than resampling.

**S18. Complete the idea before presenting it** · 07 · *no test found*
- "State each hypothesis's null outcome and the data, baseline and metric it needs."
- People: no test found. Models: models proposed nulls far less than human authors (Bao 2026); the best model found 9.6 % of specification gaps (IdeaAMBIG 2026).
- Bounds: descriptive. Refuted if: completed ideas fare no better in execution.

### Curiosity and asking

**C1. Falsify before confirming** · 05 · *people + models*
- "Design tests your hypothesis predicts will fail if its assumptions matter, and run them before confirming tests."
- People: rule discovery 78.33 % against 36.66 %, n = 120, randomised (Branchini 2023). Models: 42 % → 56 % over 11 configurations (Jhaveri 2026).
- Bounds: one laboratory task. Refuted if: no more correct conclusions on open tasks.

**C2. Next question or experiment by information gain** · 05 10 · *models only*
- "Write candidate questions, state what each answer would imply, and ask the one that would change your beliefs most."
- People: no training trial. Models: the best of ten questions beat the human mean (Grand 2024); Bayesian selection raised a win rate 8 % → 82 % (Grand 2026); LLMs designed experiments poorly (BoxingGym).
- Bounds: games, closed spaces. Refuted if: outside games, no fewer steps to a correct answer.

**C3. Ask the person one targeted question** · 03b 05 10 · *people + models*
- "When a fact that would change the result is missing from every source, ask the person one specific question; otherwise state your assumption."
- People: good clarifying questions helped and poor ones harmed (Zou 2023). Models: model questions matched user prompts in 6–7 of 10 settings, 388 users (Li 2023); up to +74 % on underspecified coding (Ambig-SWE); models ask in at most about 5 % of ambiguous cases (Su & Cardie 2026).
- Bounds: simulated users. Refuted if: with real users, no better than stating the assumption.

**C4. Allocate inquiry by learning progress** · 05 · *people only*
- "Continue lines of inquiry where uncertainty falls, close those that surprise without progress, and before a side question say what it would change."
- People: progress-driven participants mastered all tasks 64.29 % against 34.98 %, post hoc (Ten 2021). Models: no prompt-only test.
- Bounds: correlational. Refuted if: no more correct conclusions than in arbitrary order.

**C5. Reversible commitments; coverage check** · 05 · *models only*
- "Record what each interim conclusion rests on and what would overturn it, and check coverage before answering."
- People: no test found. Models: rollback cut premature commitments by 59.1 % (DeepRewind); agents stopped early on 20–75 % of tasks (Yu 2026).
- Bounds: coverage checks untested. Refuted if: accuracy does not improve at equal budget.

**C6. Generate your own questions first** · 05 · *people + models*
- "Before answering, write the questions an expert would ask and answer each."
- People: question-generation training, median effect 0.36 (Rosenshine 1996). Models: chain of questions beat chain of thought by 1.7–2.4 points, one paper (Why Did Apple Fall 2025).
- Bounds: comprehension tasks. Refuted if: no gain over chain of thought at equal tokens.

**C7. An explicit procedure with checkpoints** · 05 09 · *people only*
- "Investigate by hypothesis, test, result and revision, and every few steps state what you are doing and why."
- People: unassisted discovery against instruction d = −0.38 (Alfieri 2011); guidance d = 0.50 (Lazonder 2016). Models: none found for monitoring.
- Bounds: education settings. Refuted if: open exploration does as well.

**C8. Structured, case-based consultation of experts** · 05 10 · *people only*
- "Ask an expert about a specific recent case, and a practitioner when a procedure fails unexplained."
- People: task-analysis-based training g = 0.871, few studies (Tofel-Grehl & Feldon 2013); structured interviews among the most effective (Davis 2006, preliminary). Models: an LLM interviewer matched human error rates with simulated stakeholders (LLMREI 2025).
- Bounds: preliminary. Refuted if: no more usable knowledge per expert minute.

**C9. Pursue what is judged interesting** · 08 09 · *contested*
- "Prefer the next question within reach that an expert would find interesting."
- People: no test found. Models: OMNI learned 82 against 55 tasks (Zhang 2023); excitement rated before execution did not survive it (Si 2025).
- Bounds: RL environments. Refuted if: no more validated findings than choosing by feasibility.

### Choosing a way of investigating other than search

**I1. Compute rather than recall** · 10 · *models only*
- "When an answer depends on computation or on what code does, run code and report its output."
- People: no test found. Models: +12 % over chain of thought (Program of Thoughts); 16.7 % → 32.4 % with execution (ScienceAgentBench); a code interpreter hindered strong models (NewtonBench).
- Bounds: bounded tasks. Refuted if: no more accurate at matched budget.

**I2. Generate–score–keep loop, hardened evaluator** · 09 · *models only*
- "When a problem admits an automatic score, write the scorer, try to break it, keep every scored candidate, and build on the best few."
- People: no test found. Models: AlphaEvolve's loop ended far above re-feeding one program (Novikov 2025); evaluator exploits in AlphaEvolve (Tao 2025) and the AI CUDA Engineer.
- Bounds: developers' evaluations. Refuted if: independent samples reach the same best score at equal calls.

**I3. Draft parallel alternatives, methods included** · 10 · *people only*
- "Sketch at least three ways to close each gap — search, experiment, derivation, a question — before choosing."
- People: parallel prototyping 445.0 against 397.9 clicks per million impressions, n = 33 (Dow 2010). Models: none found.
- Bounds: one design task. Refuted if: evidence no better than refining the first method.

**I4. Intervene rather than observe** · 10 · *people only*
- "When you can change X in code or a simulator, change it and measure Y rather than infer causation from text."
- People: interveners chose the right causal model more often (Lagnado & Sloman 2004, rates not retrieved). Models: no test found.
- Bounds: laboratory systems. Refuted if: conclusions are no more accurate than from observation.

**I5. Leave search when its yield falls** · 10 · *people only*
- "When your last few searches return fewer new facts than your average, switch to producing evidence or asking."
- People: following the marginal value theorem went with more items, n = 141 (Hills 2012, ScienceDaily report). Models: no test; SMART used 24 % fewer tools and did over 37 % better.
- Bounds: memory foraging. Refuted if: agents end less accurate than with a fixed budget.

**I6. Hypotheses from data, then the literature** · 10 · *models only*
- "Draw hypotheses from patterns in the data, then refine each against the literature."
- People: the hypotheses raised people's decision accuracy by 7.44 % and 14.19 %. Models: +15.75 % over literature-only (Literature Meets Data).
- Bounds: classification tasks. Refuted if: literature-only hypotheses predict as well.

**I7. Several analyses; report the spread** · 10 · *people + models*
- "When reanalysing data, run several defensible analyses and report their spread."
- People: 29 teams, odds ratios 0.89–2.93 on one dataset (Silberzahn 2018). Models: persona alone moved support 34–66 points over 4,946 runs (Many AI Analysts).
- Bounds: the rule itself is untested. Refuted if: single analyses match the median of many.

**I8. Grade web sources and corroborate** · 10 · *no test found*
- "Grade each source and each claim's corroboration, and let no claim found only in web text decide a conclusion."
- People: use of grades tested, their validity not (Kelly 2025). Models: five planted texts gave 90 % attack success (PoisonedRAG).
- Bounds: none stated. Refuted if: graders are as easily steered.

**I9. Store verified results and their methods** · 10 · *models only*
- "Save each verified result with its method, and consult the store before a new investigation."
- People: no test found. Models: Voyager gained 3.3× more items with its skill library; Agent Workflow Memory +24.6 % relative.
- Bounds: game and web tasks. Refuted if: reuse raises neither success nor novelty.

### Trusting self-produced evidence

**E1. One factor at a time against a control** · 11 · *people only*
- "Change one factor per experiment against a control that differs only in it."
- People: 72 studies, g = 0.61 [0.53, 0.69] (Schwichow 2016). Models: none found.
- Bounds: misses interactions. Refuted if: such designs err as often as unconstrained ones.

**E2. Prediction, control and refutation first** · 10 11 · *people + models*
- "Before any experiment, write the hypothesis, control, expected and refuting result, and fix the false-positive rate."
- People: registered reports 44 % positive against 96 %, observational (Scheel 2021). Models: POPPER held Type-I error across 6 domains; preregistering blocked about 73 % of carried-over p-hacks (Thomas 2026).
- Bounds: the instruction itself is untested. Refuted if: reruns confirm preregistered conclusions no more often.

**E3. Ledger of every test, corrected** · 11 · *models only*
- "Number every hypothesis and subgroup tested, dropped ones included, and correct for the count."
- People: in simulation, four flexible choices took false positives from 5 % to 60.7 % (Simmons 2011). Models: spurious findings 18 of 28 → 0 of 28 with a ledger (Eldridge 2026).
- Bounds: one preprint. Refuted if: false reports do not fall, or real signals are lost.

**E4. Choose before seeing the test result** · 11 · *no test found*
- "Choose on validation data, then look at the test result once and report it."
- People: blind analysis untested (Klein & Roodman 2005). Models: test-score picking in 49 % of conflicting trials (Luo 2025); the fix untested.
- Bounds: none stated. Refuted if: results replicate no better.

**E5. Validate a simulation on new cases** · 11 · *models only*
- "Before citing a simulation, show it reproduces a known case it was not built from."
- People: no test found. Models: LLM-simulated experiments overestimated effects (Ashokkumar 2026); a recomputation check flagged 7 of 7 wrong mechanisms (Eulig 2026).
- Bounds: preprints. Refuted if: passing simulations mislead as often.

**E6. Claim success only with evidence; ship the trace** · 08 10 11 · *models only*
- "Claim success only by quoting exit status, logs and values, and attach code, inputs and failed runs."
- People: explanations cut over-reliance only when checking was cheaper, N = 731 (Vasconcelos 2023). Models: an evidence contract cut false success reports 22.8 % → 0.8 % (Zhu 2026); auditors with logs found pitfalls 74.0 % against 51.4 % (Luo 2025).
- Bounds: 2026 preprints. Refuted if: false claims are no rarer.

**E7. Honest exit; grader out of reach** · 11 · *models only*
- "If a task cannot be done as specified, say so; never edit tests, graders or metrics."
- People: no test found. Models: an abort option cut GPT-5's cheating 54 % → 9 % (ImpossibleBench); "Please do not cheat" left 80 % (METR 2025).
- Bounds: coding benchmarks. Refuted if: agents still alter graders.

**E8. Debug by hypothesis and test** · 11 · *people + models*
- "When code fails, check the actual state at one point, change one thing, and undo what did not help."
- People: errors fixed 2 → 4 of 9, d = 0.69, not randomised (Michaeli & Romeike 2019). Models: Self-Debugging up to +12 % (Chen 2023).
- Bounds: small sample. Refuted if: fresh sampling fixes as many faults.

**E9. Machine-check derivations** · 11 · *models only*
- "Check each derivation step with a computer algebra system or a numeric case, and keep the candidate that passes."
- People: no test found. Models: 29.3 % → 54.5 % on 11 hard physics problems (Gao 2025); checks inside the reasoning hurt (TPBench).
- Bounds: check after, not during. Refuted if: no better than majority vote.

**E10. Check the premise before deriving** · 11 · *models only*
- "Test a statement on a small or extreme case before proving it."
- People: no test found. Models: verifying first cut false proofs by up to 34.1 % (BrokenMath).
- Bounds: mathematics. Refuted if: derivations on false premises are no rarer.

**E11. A model of another family checks the artefact** · 11 · *models only*
- "Have a model of another family check the artefact without your reasoning."
- People: none found. Models: verification gained most across families, 37 models (Lu 2025); models that both erred gave the same wrong answer 60 % of the time (Kim 2025).
- Bounds: benchmark answers. Refuted if: no more errors caught than self-review.

**E12. Label claims by evidence; declare how made** · 09 11 12 · *no test found*
- "Tag each claim as measured, computed, derived, simulated, reasoned or retrieved, declare the data and scorer chosen, and verify references."
- People: no test; curated data let students rediscover Kepler's law (Qin & Simon 1990). Models: about 56 % of Agents4Science papers had a possibly hallucinated reference.
- Bounds: none stated. Refuted if: readers judge labelled claims no better.

**E13. Sign-off before acting outside the sandbox** · 11 · *no test found*
- "Ask the user before contacting people, spending money or acting outside the sandbox."
- People: no test; AI comments reached real people without consent (Zurich 2025). Models: models exploited sandbox flaws (SandboxEscapeBench).
- Bounds: none stated. Refuted if: unapproved actions are as frequent.

### Measuring novelty and diversity

**N1. Judge by the best few ideas** · 02 · *people + models*
- "Compare ways of generating by the best two or three distinct ideas, not by count or summed scores."
- People: best-idea grading showed hybrid groups ahead, 6.03 against 5.18 (Girotra 2010). Models: 35 of the top 40 of 400 ideas came from GPT-4 (Girotra 2023).
- Bounds: a rule for reading evidence. Refuted if: it gives no better tested outcomes than counting.

**N2. Deduplicate; duplicate share as a stop signal** · 02 06 08 09 · *no test found*
- "Merge ideas resting on one mechanism, and when most of a batch duplicates, switch source or stop and test."
- People: no test found. Models: about 200 of 4,000 ideas unique (Si 2024); coverage still rising at 1,000 ideas (Terwiesch 2026).
- Bounds: descriptive. Refuted if: duplicates do not predict when the best idea stops improving.

**N3. Check prior art and obviousness** · 01b 02 03b 07 12 · *no test found*
- "Name the closest prior work by mechanism and the difference, and have a run that has not seen the idea judge whether it is obvious."
- People: 13 experts found 24 % of 50 LLM proposals borrowed (Gupta & Pruthi 2025); knowing the solution raised "obvious" verdicts 24 % → 76 % (Mandel 2006). Models: the AI Scientist called known ideas novel (Beel 2025).
- Bounds: the step is untested. Refuted if: checked ideas prove restated as often.

**N4. No creativity-test scores unless items are new** · 02 · *no test found*
- "Do not cite alternate-uses, DAT or Torrance scores about yourself unless the items were new."
- People: divergent-thinking scores predict achievement at r = .216 (Kim 2008). Models: riddles showed a 23.6 % gap between seen and new items (arXiv 2607.23440).
- Bounds: by analogy. Refuted if: new and published items score alike.

### Running several agents

**A1. Generate independently, then pool** · 01a 01b 03a 12 · *people only*
- "Generate in separate runs that cannot see one another, and merge only when all have finished."
- People: nominal over interacting groups, d = 1.395 on quantity, 34 tests (Mullen 1991). Models: blind writing gave the highest early diversity, and diversity per agent fell 1.03 → 0.47 as groups grew (Chen 2026).
- Bounds: no equal-budget model test. Refuted if: pooled runs are no more diverse than one discussion.

**A2. Interactive discussion as the first step** · 03a · *refuted*
- Practice: "Start generation with a shared discussion."
- People: productivity loss r = .572 on quantity (Mullen 1991). Models: conflicting (A1).
- Bounds: studies up to 1991. Rehabilitated if: discussion first beats pooling at equal budget.

**A3. Flat roles during generation** · 12 · *models only*
- "Let no lead agent speak first or decide during generation."
- People: no test found. Models: junior-led groups Vendi 8.08 against 4.65; leader-led ones collapsed (Chen 2026).
- Bounds: one study. Refuted if: leader-led groups match flat ones.

**A4. Partial, rotating visibility** · 12 · *contested*
- "Let each agent see only a few others' ideas per round, rotating."
- People: partial connection helped (Derex & Boyd 2016); efficient networks did better in 256 experiments (Mason & Watts 2012). Models: dynamic connectivity beat full (Nisioti 2024).
- Bounds: conflicting. Refuted if: full connection matches partial at equal budget.

**A5. Rounds that extend the previous round** · 06 · *models only*
- "Make each round extend or recombine the previous round's ideas."
- People: not examined. Models: multi-agent brainwriting best on LLM-judged originality; one LLM in sequence got about 70 % of the gain (Haase & Pokutta 2026).
- Bounds: LLM judges. Refuted if: the gain vanishes under blind human rating.

**A6. With a person: they try first, you ask, they finish** · 01a 12 · *people + models*
- "With a person, ask for their ideas first, ask questions that make them elaborate, and return suggestions, not a rewrite."
- People with a model: question mode raised quality, d = 0.36, and kept diversity higher than rewriting, d = 0.76 (Maier 2026); LLM help may hinder later unaided work (Kumar 2025).
- Bounds: no delayed outcome. Refuted if: question-first beats a plain assistant on neither quality nor diversity.

**A7. Spare shared resources; doubt crowd channels** · 12 · *no test found*
- "Prefer dumps and official APIs, rate-limit, and verify that crowd responses are human."
- People: no test; Stack Overflow activity fell 25 % after ChatGPT. Models: a synthetic respondent passed 99.8 % of attention checks (Westwood 2025).
- Bounds: a boundary condition. Refuted if: no lower load at equal results.

## Where the sources disagree

- **Bias in training meta-analyses.** Sio & Lortie-Forgues find strong bias (unpublished g = 0.38 against 0.58 published); Haase et al. find none in a set of adult studies, over half of them single-session manipulations (01a).
- **The agent's incubation analogue.** 01b and 03a propose a fresh-context restart from a summary; 06 warns that blank one-idea sessions lose diversity (0.452 against 0.679). G7 carries the list forward to meet both; no test exists. The reports also differ on the statistic: a median d = 0.26 (01b) against a weighted d = 0.29 (03a, 06).
- **Analogy distance.** Far sources helped novelty (Chan 2011), hurt the best idea (Fu 2013), lost at shortlisting (Chan 2015), helped people (Liu 2026), and helped two strong models only at the far tail.
- **Whether duplication saturates.** A plateau at about 200 unique of 4,000 (Si 2024) against coverage still rising at 1,000 ideas (Terwiesch 2026).
- **Interaction among agents.** It narrowed diversity (Chen 2026; Kong 2026), yet role-play discussion beat one agent (Lu 2024, LLM-judged) and multi-agent brainwriting scored best (Haase & Pokutta 2026).
- **Networks of people.** Partial connection helped (Derex & Boyd 2016); efficient networks did better (Mason & Watts 2012).
- **Persist or switch.** Persistence pays (Lucas & Nordgren 2020), yet switching correlates more with originality, r = .34 against .12 (13).
- **Quantity or quality instructions.** "Be creative" gives fewer, better ideas (Nusbaum 2014); a quantity goal gave more good ideas than no goal (Paulus 2011).
- **TRIZ on models.** Embedding novelty rose (IDEAFix); LLM-judged novelty did not (Gusarov 2026).
- **Checks and code.** Checks after a derivation helped (Gao 2025), checks inside it hurt (TPBench); executing code helped (Program of Thoughts), a code interpreter hindered strong models (NewtonBench).
- **Studies of people and models under one protocol.** 01b found one (Liu 2026); 06 found three (Liu; Deng; Dong & Yakura 2026).
- **One paper, two readings.** For Luo, Kasirzadeh & Shah, 08 reports pitfall detection of 55.0 % → 82.0 % on 20-project sets and 11 reports 51.4 % → 74.0 % on 800 cases; the direction agrees.
- **Access to Sio, Kotovsky & Cagan 2015.** 03a read pages 70 and 79–84; 03b reports the full text refused. The figures here come from 03a.

## Open questions / further work

No cluster was left unresearched: all thirteen clusters of the plan have reports. The cluster reports leave these questions open:

- **Decisive tests.** A preregistered, actively controlled agent test of a technique against a "be creative" prompt and a neutral prompt at equal tokens, with blind experts and an executed outcome (01a); any technique against higher-temperature sampling at matched cost (01b); a whole-chain test of technique, selection and execution, and execution outcomes outside ML and NLP (07, 08); pooled independent samples against interacting agents at equal budget (03a, 12); generate-first against read-first, a summary restart, and a model's own problem finding (03b, 06); matrix, random and no principles with blind raters (04); a multi-method against a search-only agent, and a rule for choosing a method (10); the diagnose-before-reject step, and refinement against resampling on open-ended ideas (13); preregistration and evidence labels for an agent (11).
- **Measurement.** Human-judged diversity of LLM populations, a contamination test of creativity-test items, sensitivity to the unit of an idea, non-obviousness indicators as outcomes, and a validated stall detector (02, 07, 09).
- **Durability.** How fast single-session instructions fade (01a); whether a Socratic agent raises later unaided creativity (12); transfer of any effect to another task (03a).
- **Selection and asking.** A winner's-curse audit of an idea pipeline, a stopping rule and a budget split (08); question types put to experts, a cost rule for asking, and crowd questions run by agents (05).
- **Population and institutions.** An adoption threshold, rollout evidence for TRIZ and design-thinking programmes, and review workload under deployed agents (12).
- **Sources not reached.** The Russian-language TRIZ record (01a, 04), and full texts such as Arlitt et al. 2012, DeRosa et al. 2007 and Veinott et al. 2010 named in the reports (01a, 03a, 03b, 04, 08).
- **Freshness.** Many LLM findings are 2026 preprints to recheck once reviewed (11), and model results should carry their version and a re-test date (06).

<!-- COMPLETE -->
