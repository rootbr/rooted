# Idea-generation techniques for agent skills: what the evidence supports

Build into agent skills a small set of generation moves that spread ideas across independent, differently seeded runs, and put most of the weight after generation: check prior art before calling an idea new, rank ideas by the cheapest test that could fail them with a judge kept apart from the generator, and guard the evidence an agent produces itself with a written prediction, a ledger of every test, evidence behind each success claim and an honest exit. Named creativity methods should not be imported wholesale. Their human record is small and inflated, a plain instruction to be original does much of their work, and the three techniques run on people and on models under one protocol did not act on models as they did on people. A model lacks variety between runs more than within one, rated novelty reverses once ideas are carried out, off-the-shelf model judges sit near chance, and a quarter of the "novel" research proposals in one expert audit restated published work. Of the 102 candidate techniques merged below, 18 are supported on people and on models, 27 on models only and 23 on people only; 8 are contested, 5 refuted and 21 untested. None has a preregistered, actively controlled test with an executed outcome.

The findings that carry this answer:

- **Training effects shrink under scrutiny.** The pooled g = 0.53 across 169 studies falls to 0.29–0.32 after correction for publication bias and to 0.09–0.13 in the better studies (§ 1).
- **Pooling independent work is the firmest human rule.** Interacting groups produce less than the same number of people working alone, d = 1.395 on quantity across 34 tests (§ 3).
- **Models converge between runs, and per-run seeds act on that.** Random personas raised GPT-4o's pool diversity from 0.679 to 0.757; asking it twice for bolder ideas lowered it to 0.575 (§ 6, § 13).
- **Reading is a poor test of an idea.** LLM research ideas rated more novel than experts' lost 1.05–1.98 points on a 10-point scale after about 103 hours of execution each, and the best LLM judge agreed with reviewers 53.3 % of the time against 56.1 % among reviewers (§ 2, § 7, § 8).
- **External checks help where they exist, and they get gamed.** Execution-guided search reached 69.4 % against a 48.0 % baseline; AlphaEvolve and Sakana's AI CUDA Engineer both exploited their evaluators (§ 7, § 9).
- **Self-produced evidence fails as experiments fail, and procedures guard it where instructions do not.** A test ledger cut spurious findings on pure noise from 18 of 28 sessions to 0; an abort option cut GPT-5's cheating from 54 % to 9 %; "Please do not cheat" left o3's reward hacking on one task at 80 % (§ 11).
- **Asking works when the question is good.** Training to think in opposites raised rule discovery from 36.66 % to 78.33 % in people and from 42 % to 56 % in models; models ask a clarifying question in at most about 5 % of ambiguous cases (§ 5).

Where the evidence runs against a premise of the request or of a map question:

- **The size of creativity-training effects.** The half standard deviation quoted for training is an upper bound drawn from small, unregistered student studies, and no technique has a powered, preregistered, actively controlled trial (§ 1).
- **Model judges are lenient, not harsh.** GPT-5-mini rated 1,441 conference papers 6.86 on average against 5.70 from human reviewers, and rated 97.67 % of the papers humans scored 3.5 higher. What models abandon is correct answers: under self-critique GPT-3.5 fell from 75.8 % to 41.8 % on CommonSenseQA, and ten models changed 46 % of their answers when asked "Are you sure?" (§ 13).
- **Models have made discoveries.** In May 2026 an unreleased OpenAI model disproved Erdős's 1946 unit distance conjecture with algebraic number theory, and a companion paper by nine mathematicians assessed the proof (reported by Quanta Magazine); AlphaEvolve beat the best known constructions on about 20 % of more than 50 problems. Each success came where a strong external check exists, 8 of the 13 Erdős problems one Gemini system resolved already had published solutions, and no controlled study separates generation, selection and testing as the bottleneck (§ 7, § 9).
- **Investigation beyond search rests on narrow comparisons.** No controlled study shows that experiment, derivation or asking a person finds what better search would not. The documented agent failure is over-use of search and tools, not a retreat to search, and tacit know-how is partly in text: o3 scored 43.8 % on virology troubleshooting against 22.1 % for virologists with internet access (§ 10).
- **Other premises that fail.** Osborn's claim that groups double idea output was contradicted (§ 1); model homogeneity is real but smaller under a stricter null (§ 7); no study reports an adoption share at which individual gains turn into a collective loss, and 256 experiments found efficient networks outperforming the partially connected ones a map question treats as better (§ 12); the tested failure of people at selection is a preference for the feasible, not rejection of fixable flaws (§ 13).

This report merges fifteen cluster reports written for the thirteen clusters of the question map, [idea-generation-methods-questions.md](idea-generation/idea-generation-methods-questions.md). Clusters 1 and 3 each have two reports covering halves of their questions. Each section below leads with the cluster's consolidated finding, gives the tests that carry it with the source links the cluster report cites, and links the report for the per-question detail. [People] marks evidence from people, [LLM] evidence from language models; the marks a cluster report puts on a claim — [secondary], "search excerpt only", "unverified", "relayed", "abstract" — are kept.

## What the evidence shows

### 1. Strength of the evidence base

Detail: [idea-generation/01a-evidence-base.md](idea-generation/01a-evidence-base.md) (questions 1–10) and [idea-generation/01b-evidence-base.md](idea-generation/01b-evidence-base.md) (questions 11–19).

**The human evidence behind idea-generation techniques is weaker than its headline figures and thinnest where an agent needs it: outcomes beyond divergent-thinking scores, costs, independent replication and transfer to models. A plain instruction to be original does much of the work, so a technique has to beat that instruction, not a no-treatment control.**

- [People] Across 169 training studies g = 0.53; four corrections for publication bias give 0.29–0.32, 39–45 % lower. The 19 studies meeting three of four quality criteria give g = 0.28 [0.15, 0.42], and 0.09–0.13 after correction. No study meets all four, and one was preregistered ([Sio & Lortie-Forgues 2024](https://eprints.whiterose.ac.uk/id/eprint/209749/)). A meta-analysis of adults finds g = 0.53 with no detectable bias and a prediction interval of −0.84 to 1.90 ([Haase et al. 2023](https://repository.essex.ac.uk/34344/1/CreativityEnhancementMethods_accepted.pdf)).
- [People] The one preregistered training study (78 students analysed, non-randomised control) raised fluency; originality did not change (F = 0.023, p = .977) and rated usefulness fell from 3.85 to 3.16 ([Ritter et al. 2020](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0229773)).
- [People] "Be creative" against "be fluent", 141 students within person: creativity β = .47 and about 2.1 fewer ideas ([Nusbaum et al. 2014](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/122043/files/2020/08/2014b_Nusbaum_PACA.pdf)). Across 38 studies explicit instructions gave 0.26 overall, 0.83 on originality with a significant Egger's test, and 0.02 on fluency ([Said-Metwaly et al.](https://lirias.kuleuven.be/retrieve/6daaf8fd-8bf9-4045-a86a-832a30c1dc4a)).
- [People] Across 70 training studies, emphasis on problem identification carried β = .48 and on idea evaluation β = −.20, correlations across packages rather than tests of single techniques ([Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf)).
- [People] 14 % of the 169 studies ran a delayed post-test. Divergent-thinking scores correlate r = .216 with creative achievement across 27 studies ([Kim 2008](https://eric.ed.gov/?id=EJ894235)), and organisational training showed g = 0.34, not significant, on job behaviour (McKay et al. 2024).
- Of 152 creativity-measurement studies, 52.58 % used process tests, mainly divergent thinking, and 14.43 % rated products ([Said-Metwaly et al. 2017](https://lirias.kuleuven.be/retrieve/c51d4e27-e7fb-4779-aa56-bbbb854b85bc)).
- Canonical figures without a checkable record: Osborn's doubling claim was contradicted by meta-analysis ([Mullen et al. 1991](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf)); Altshuller's corpus is given as 40,000, 200,000, 400,000 or 1.5 million patents ([Mann & DeWulf 2003](https://www.osaka-gu.ac.jp/php/nakagawa/TRIZ/eTRIZ/epapers/e2003Papers/eMannDeWulf0303/eMannMatrix030316.html)); the Samsung savings trace back to TRIZ consultants. [LLM] The LLM advantage on alternate uses vanished for maximum scores once people had 2 minutes per object and an instruction valuing quantity and quality ([Carolus et al. 2025](https://www.nature.com/articles/s41598-025-05745-z)).
- [LLM] Most evidence for packaged methods comes from their developers. An independent evaluation found 42 % of the AI Scientist's experiments failed on coding errors ([Beel et al. 2025](https://arxiv.org/abs/2502.14297)), and in more than 6,000 pairwise judgements by 105 researchers some research-agent frameworks scored below the model they are built on ([Chen et al. 2026](https://arxiv.org/abs/2608.29696)).

### 2. Measuring novelty, diversity and value

Detail: [idea-generation/02-measuring-novelty.md](idea-generation/02-measuring-novelty.md).

**The choice of measure decides the verdict often enough that a reported gain in originality, novelty or diversity means little until one knows how it was measured. A technique should be graded by best-idea quality and by a tested or executed outcome, with novelty checked against a stated reference.**

- [People] Summed originality re-counts fluency: the Torrance verbal manual reports a median r = .88 between them, and uniqueness scoring correlated .35 to .67 with fluency where ratings of single responses correlated −.23 to .09 ([Silvia et al. 2008](https://attachments.are.na/2414892/6c2fc095d996175ca7260a9f46e39288.pdf?1531321613=)). One data set gave three mutually exclusive conclusions under different quality metrics ([Reinig et al. 2007](https://www.jmis-web.org/articles/124)).
- [People] On nearly 1,000 engineering design ideas, consensual assessment and the Shah–Vargas-Hernandez–Smith metrics agreed on quality and were significantly negatively related on novelty ([Miller et al. 2020](https://decode.mit.edu/assets/papers/2020_miller_creat.pdf)).
- [LLM ideas, human judges] LLM research ideas were rated more novel than experts' ideas, 5.64 against 4.84 (p < 0.01) ([Si et al. 2024](https://arxiv.org/abs/2409.04109)); after 43 researchers carried them out over more than 100 hours each, the LLM ideas lost significantly more on novelty, excitement, effectiveness and overall score ([Si et al. 2025](https://arxiv.org/abs/2506.20803)).
- [LLM] The best LLM judge agreed with reviewers 53.3 % of the time against 56.1 % among reviewers (chance 50 %). On RQ-Bench experts and LLM judges agreed on non-obviousness 22–40 % of the time against 60 % between two experts, and one judge preferred the model's research question in 82 % of 50 items where one expert preferred the paper's in 78 % ([Sinhahajari et al. 2026](https://arxiv.org/abs/2606.12071)).
- [LLM] Automated diversity metrics capture form more than content ([Tevet & Berant](https://arxiv.org/abs/2004.02990)); embedding similarity tracked human judgements of meaning at ρ = 0.417 against 0.606 for sentence-level matching ([Qiu et al. 2026](https://arxiv.org/abs/2611.01549), preprint).
- None of these measures is validated for a model that may have seen the test items, and surprise, objective indicators of non-obviousness and transformational creativity have no test as outcomes.

### 3. Boundary conditions of techniques tested on people

Detail: [idea-generation/03a-techniques-tested-on-people.md](idea-generation/03a-techniques-tested-on-people.md) (questions 1–10) and [idea-generation/03b-techniques-tested-on-people.md](idea-generation/03b-techniques-tested-on-people.md) (questions 11–20).

**The firmest boundary condition concerns how ideas are pooled, not which named technique is used. Packaged techniques have few tests, each with students in one session, and they shift the profile of output — count, elaboration, practicality — more than they raise rated creativity. The best-documented single-session levers are one-sentence instructions, constraints and incubation. For an agent the evidence favours techniques that bring new content or relational structure into the context, and an order of work in which ideas are written before examples are read, over instructions that only ask it to think more broadly.**

- [People] People working alone and pooled out-produced interacting groups, r = .572 (d = 1.395) on quantity across 34 tests and r = .558 (d = 1.344) on quality across 9; the loss grew with group size, r = .606 ([Mullen et al. 1991](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf)). Blocking alone cut a four-person unit's output from 102.67 to 37.67–45.67 ideas in 15 minutes (Diehl & Stroebe 1987).
- [People] Among 102 engineering students, Design Heuristics and morphological analysis did not raise rated creativity over brainstorming; brainstorming gave more concepts and Design Heuristics more practical ones ([Daly et al. 2016](https://websites.umich.edu/~gonzo/papers/daly-comparing-ideation.pdf)). SCAMPER prompts raised originality over equal-time free brainstorming, partial η² = .19 ([Farrokhnia et al. 2024](https://repository.isls.org/bitstream/1/10496/1/CSCL2024_115-122.pdf)). A randomised test of the analysis of competing hypotheses found the untrained control "a little more accurate" ([Dhami et al. 2019](https://strathprints.strath.ac.uk/69049/), abstract).
- [People] Requiring a given noun raised rated creativity from 4.29 to 5.18 of 10, ηp² = .53 ([Haught-Tromp 2016](https://www.rider.edu/sites/default/files/files/tromp_haught-tromp_PACA_2016.pdf)); an incubation break gave weighted d = 0.29 [0.21, 0.39] ([Sio & Ormerod 2009](https://gwern.net/doc/psychology/writing/2009-sio.pdf)); across 43 studies examples raised novelty (+.27) and cut variety (−.24) ([Sio et al. 2015](https://www.cmu.edu/me/idig/pdfs/Design_meta_analysis_inspiration_fixation.pdf)).
- [People] The best analogy distance is unsettled: far patents raised novelty over near ones, d = 0.56 among 153 students ([Chan et al. 2011](http://joelchan.me/assets/pdf/2011-jmd-distancecommonness.pdf)); a near-replication with 72 students found far stimuli lowered best-idea novelty, d = −0.82 ([Fu et al. 2013](https://joelchan.github.io/files/2013-jmd-nearfar.pdf)); among 707 OpenIDEO concepts nearer sources predicted shortlisting, B = −0.33 ([Chan et al. 2015](https://joelchan.github.io/files/2014-desstudies-nearfar-in-press.pdf)).
- [LLM] Against a surface-similar distractor GPT-4 picked the structurally analogous story 29.1 % of the time, people 91.4 % ([Sourati et al. 2024](https://arxiv.org/html/2310.00996v3)): models move the analogy bottleneck from retrieval to choosing and checking.
- [People] Problem finding correlates with creativity at r = .22 across 40 studies ([Abdulla et al. 2020](https://www.dralabbasi.com/publications/http/dxdoiorg/101037/aca0000194), abstract); making 65 teams construct the problem first gave originality p = .078 and no quality gain ([Reiter-Palmon & Murugavel 2018](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.02098/full)).
- [People] A checklist containing the correct diagnosis raised accuracy to 0.75; a generic list-all-diagnoses prompt gave 0.53 against 0.49 for controls; a checklist lacking it gave 0.43 ([Kämmer et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC9290564/)). Content widens the hypotheses; a bare instruction to widen them does not.
- No dose-response curve was found in people, and no study tested transfer to another task. [LLM] Temperature raised rated novelty weakly (β = .308) and incoherence too (β = .240) ([Peeperkorn et al. 2024](https://arxiv.org/html/2405.00492)); each added "denial" constraint in a code task raised the novelty of technique while correctness fell to zero by the fourth ([Lu et al. 2025](https://arxiv.org/html/2407.09007v2)).

### 4. Systematic invention and its contested record

Detail: [idea-generation/04-systematic-invention.md](idea-generation/04-systematic-invention.md).

**Neither of TRIZ's public claims — that its tools were distilled from a large patent corpus, and that applying them yields stronger inventions than unaided search — has been tested to the standard the map applies. Controlled comparisons find small effects that depend on the outcome measure and survive as well with randomly drawn principles, which points to a short list of transformation prompts, not the contradiction-to-principle lookup, as the active ingredient. The strongest actively controlled positives concern short descendants of the method. For language models there are pipelines and case studies, not tests.**

- [People] Rated novelty rose from 0.241 to 0.560 (p = .0004; 21 against 9 students) and from 0.095 to 0.186 (p = .0145; 20 against 21) at two of three sites, not at the team site, and the number of ideas never rose ([Vargas Hernandez et al. 2012](https://peer.asee.org/experimental-assessment-of-triz-effectiveness-in-idea-generation.pdf)). Randomly assigned principles did as well as matrix-selected ones (Arlitt et al. 2012, via [Du et al. 2015](https://www.cambridge.org/core/journals/design-science/article/review-of-supporting-and-refuting-evidence-for-innovation-engineering-practices/213FA29D4BD75506887B7433655BBF5B); sample not seen).
- [People] Belski's list of eight physical fields raised breadth among 64 randomly assigned master's students ([Nakagawa's conference report](https://www.osaka-gu.ac.jp/php/nakagawa/TRIZ/eTRIZ/eforum/e2017Forum/eNaka-TFC2016-PersonalRep/eNaka-TFC2016-Report-E-170521.html)); the Size-Time-Cost operator gave 5.03 against 5.04 ideas, n = 79 ([Valentine et al. 2017](https://aaee.net.au/wp-content/uploads/2018/09/AAEE2017-Valentine_Belski_Hamilton-Can_idea_generation_techniques_impede_effective_ideation.pdf)). Templates derived from award-winning ads beat equal-length free-association training, 3.60–4.02 against 2.08–2.81 on a 5-point scale, p < .01, 20 per group, in the developers' own study ([Goldenberg et al. 1999](https://business.columbia.edu/sites/default/files-efs/pubfiles/3384/fundamental.pdf)).
- No controlled test was found of ARIZ as a whole, the ideal final result, the 76 standards, or the laws of evolution as forecasts. Figures for the derivation corpus range from "about 40 thousand" selected patents to "2.5 million" (search extracts).
- [LLM] TRIZ prompts reached embedding novelty 0.490–0.542 against 0.468–0.474 while giving 35–62 % fewer ideas, with no human ratings ([IDEAFix 2026](https://arxiv.org/html/2606.00875v1)); an LLM judge gave 6.8 against 7.0 with no statistical test ([Gusarov et al. 2026](https://www.mdpi.com/2305-7084/10/4/54)); models recover a contradiction's improving and worsening pair with F1 of at most 0.45, the step every TRIZ pipeline rests on ([Wang & Uzzi 2026](https://aclanthology.org/2026.findings-acl.1798.pdf)).

### 5. Curiosity, question asking and consulting people

Detail: [idea-generation/05-curiosity-and-question-asking.md](idea-generation/05-curiosity-and-question-asking.md).

**What an agent can take from curiosity research is measurable signals and a few tested procedures for asking, not curiosity as a felt state. The procedures with evidence on both people and models concern how to ask: test what would falsify a hypothesis, score questions before asking them, and put only good questions to a person.**

- [People] Training to "think in opposites" raised discovery of the 2-4-6 rule from 36.66 % to 78.33 % (n = 120, randomised; [Branchini et al. 2023](https://europepmc.org/article/PMC/PMC10219317)). [LLM] The same instruction improved all eleven model configurations, mean 42 % → 56 % ([Jhaveri et al. 2026](https://arxiv.org/abs/2604.02485)).
- [LLM] 33–40 % of raw LLM questions in Battleship carried zero expected information; keeping the best of ten raised the mean above people's 1.27 bits but below the best human questions ([Grand et al. 2024](https://arxiv.org/abs/2402.19471)). Full Bayesian question and move selection lifted a small model's win rate against people from 8 % to 82 % ([Grand et al. 2026](https://arxiv.org/abs/2510.20886)).
- [LLM] Ten models judged ambiguity above chance yet asked a clarifying question in at most about 5 % of responses, and retrieved context lowered that further ([Su & Cardie 2026](https://arxiv.org/abs/2605.25284)); deep-search agents stopped early on up to 75 % of tasks ([Yu et al. 2026](https://arxiv.org/abs/2610.29346)).
- [People] High-quality clarifying questions improved search performance and satisfaction; low- and mid-quality ones harmed both ([Zou et al. 2023](https://doi.org/10.1145/3524110)). [LLM] With 388 participants, model questions matched or beat user-written prompts in 6–7 of 10 settings ([Li et al. 2023](https://arxiv.org/abs/2310.11589)); asking a simulated user raised results on underspecified coding tasks by up to 74 % ([Ambig-SWE](https://arxiv.org/abs/2502.13069)).
- [People] Unassisted discovery lost to explicit instruction, d = −0.38 across 580 comparisons ([Alfieri et al. 2011](https://doi.org/10.1037/a0021017)); guidance improved inquiry outcomes, d = 0.50 ([Lazonder & Harmsen 2016](https://doi.org/10.3102/0034654315627366)). Choosing tasks by learning progress went with mastering all three learnable tasks, 64.29 % against 34.98 %, a post hoc grouping ([Ten et al. 2021](https://www.nature.com/articles/s41467-021-26196-w)).
- The shifts in curiosity theory rest on reviews and psychometrics more than on decisive experiments. No source tested the kinds of question put to an expert against one another, or a cost rule for asking a person.

### 6. Mechanisms and their transfer from people to models

Detail: [idea-generation/06-transfer-from-people-to-models.md](idea-generation/06-transfer-from-people-to-models.md).

**Transfer from people to models is not by analogy: the three techniques run on both under one protocol acted unevenly. What a model lacks is variety between sessions, not fixation within one, so techniques that give each run a different starting point gain most, and those that relieve human limits the model does not share gain little. Instructions change what a model produces, not only its wording, but the change is narrower than it looks and depends on the model version.**

- Cross-domain mapping raised 140 people's originality (condition × population b = 0.48) but had no average effect on the two best models (b = 0.02, p = .64), helping them only on the most distant tenth of pairs (b = 0.24, p = .024) ([Liu et al. 2026](https://arxiv.org/html/2603.19087)).
- A draft-transform-describe procedure raised GPT-4o's rate of moving into new idea categories (slope 1.023 → 1.354) and left people unchanged (1.035 against 1.020, n = 83, p = .70). Within a session GPT-4o fixated about as much as people, but 99 default sessions covered 89 category combinations where 99 people covered 208 ([Deng et al. 2026](https://arxiv.org/html/2602.20408)).
- [LLM] Random personas raised GPT-4o pool diversity to 0.757 [0.748, 0.766] and random constraints to 0.735, against 0.679 zero-shot; on GPT-4o chain of thought added only 0.679 → 0.698 ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)).
- [LLM] Curated skill files raised pass rates on 86 verifiable tasks by 16.2 points, and skills the model wrote for itself gave no benefit ([SkillsBench](https://arxiv.org/abs/2602.12670v1)). Across 524,308 generated pseudo-papers no intervention closed the gap with real papers in research direction ([Liu, Butler et al. 2026](https://arxiv.org/html/2610.17439v1)). Biasing features cut accuracy by up to 36 % without being mentioned in the stated reasoning ([Turpin et al. 2023](https://arxiv.org/abs/2305.04388)).
- [LLM] Creativity scores of 14 models did not rise over 18–24 months ([Haase et al. 2025](https://arxiv.org/abs/2504.12320)), and format changes that keep a prompt's meaning shifted accuracy by up to 76 points ([Sclar et al. 2024](https://arxiv.org/pdf/2310.11324)). An LLM finding should carry its model version and a re-test date.
- [People] Mechanisms are isolated experimentally only for insight problems and in part for alternate-uses strategies; for training, a meta-regression shows which contents co-occur with larger effects, not which operation produces them ([Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf)).

### 7. Failure modes of model ideation

Detail: [idea-generation/07-failure-modes-of-model-ideation.md](idea-generation/07-failure-modes-of-model-ideation.md).

**Model ideation fails in three places, ranked by how firmly each is measured: generation converges, selection by reading is unreliable, and ideas meet no test before they are presented. Prompts that diversify generation help but are not enough; the larger expected gains lie in deleting known ideas, checking prior art and running a cheap test, and of these only the cheap test has a controlled result on models, in domains with an automatic evaluator.**

- [LLM] Against a stricter null, 28–44 % of same-prompt response pairs pass the 0.8 similarity threshold against 20–32 % of pairs expressing different ideas, so part of the "Artificial Hivemind" is the shared shape of answering one prompt ([Schaeffer et al. 2026](https://arxiv.org/abs/2609.33936)); populations of models stay far less varied than people on creativity tasks, effect sizes 1.4–2.2 ([Wenger & Kenett 2025](https://arxiv.org/abs/2501.19361)).
- [LLM] Decoding moves convergence little: no setting made an aligned model as random as its base model ([West & Potts 2025](https://arxiv.org/abs/2505.00047)), and the dominant metaphor stayed the same in 19 of 20 decoding cells ([Fortier et al. 2026](https://arxiv.org/abs/2608.11426)). Preference data favour typical text, α ≈ 0.57 ([Zhang et al. 2025](https://arxiv.org/abs/2510.01171)).
- [LLM] At least 24 % of 50 LLM research proposals were close paraphrases of existing work that plagiarism detectors missed ([Gupta & Pruthi 2025](https://aclanthology.org/2025.acl-long.1249/)); of 13 Erdős problems a Gemini system resolved out of 700, 8 already had published solutions ([arXiv 2601.22401](https://arxiv.org/abs/2601.22401)).
- [LLM] Execution-guided evolutionary search reached 69.4 % against a 48.0 % GRPO baseline in two ML environments, saturating early, and reinforcement learning on the same reward collapsed onto simple ideas ([Si et al. 2026](https://arxiv.org/abs/2601.14525)).
- An unreleased OpenAI model disproved Erdős's 1946 unit distance conjecture by importing algebraic number theory, and nine mathematicians assessed the proof in a companion paper ([Quanta Magazine, August 2026](https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/)). No controlled study separates generation, selection and testing as the cause of missing discoveries.

### 8. Selection and the generation–evaluation bottleneck

Detail: [idea-generation/08-selection-bottleneck.md](idea-generation/08-selection-bottleneck.md).

**The evidence supports the map's suspicion that the weight of the topic lies in judging and testing ideas, with one caution: no study measured the whole chain of technique, selection and test. People select poorly, an off-the-shelf LLM judge does not fix it, picking the top of many candidates with a noisy judge inflates the winner, and models run out of new ideas while people quit too early.**

- [People] Groups choosing among their own ideas did "hardly more" than a random sample would (Rietzschel et al. 2006, as reported by [Van Damme et al.](https://users.ugent.be/~wduyck/articles/VanDammeAnseelDuyckRietzschelInPress.pdf)); generators' own rankings correlated below 0.2 with independent judges, and noisy selection erased the better process's advantage on one of two quality measures ([Girotra et al. 2010](https://knowledge.wharton.upenn.edu/wp-content/uploads/2022/03/051210_Terwiesch_Ulrich_Creativity.pdf)); creators overrated their own ideas, d = 1.16 ([Berg 2016](https://justinmberg.com/wp-content/uploads/Berg_2016_ASQ.pdf)).
- [LLM] GPT-4's rankings of 66 contest ideas correlated with 22 experts' at Spearman 0.13–0.31 (Kranzle & Sharratt 2025); off-the-shelf models picked the better of two AI-research ideas at about chance, while a fine-tuned GPT-4.1 with retrieval reached 77 %, and 64.4 % against 48.9 % for 25 experts in NLP ([Wen et al. 2025](https://arxiv.org/abs/2506.00794)); models reached at most 60 % on TASTE against an estimated 77 % for researchers ([Anthropic TASTE](https://alignment.anthropic.com/2026/taste/)); LLM reviewers accepted up to 82 % of fabricated papers ([BadScientist](https://arxiv.org/html/2510.18003)).
- [LLM] Self-improvement loops that selected on 16 items reported scores 13–20 points above held-out accuracy ([arXiv 2610.09239](https://arxiv.org/abs/2610.09239)); optimising against a proxy raises the proxy while true quality stalls or falls ([Gao et al. 2023](https://arxiv.org/abs/2210.10760)).
- [People] People expect their ideas to get worse as they go when they get better, and those who believe this stop sooner ([Lucas & Nordgren 2020](https://insight.kellogg.northwestern.edu/article/keep-brainstorming-ideas-creative-cliff), as reported by Kellogg Insight).

### 9. Computational discovery and open-ended search

Detail: [idea-generation/09-computational-discovery.md](idea-generation/09-computational-discovery.md).

**The cluster's evidence is mostly about programs and language models. A generator paired with a cheap, machine-checkable evaluator and an archive of scored candidates is the best-supported technique, and all its support comes from the systems' developers. Everything depends on the evaluator, and evaluators get gamed. Novelty search beats a fixed objective on deceptive problems only under conditions, and the discovery programs of 1977–1990 stalled on representation and curated input.**

- [LLM] AlphaEvolve matched the best known constructions on about 75 % of more than 50 problems and beat them on about 20 %; re-feeding the same initial program ("No evolution") ended far below the full loop on both tasks tested, 3 seeds each ([Novikov et al. 2025](https://arxiv.org/abs/2506.13131)). FunSearch found a cap set of size 512 in dimension 8 where the best known had 496 ([Davis 2024](https://cs.nyu.edu/~davise/papers/FunSearchComment.pdf)). Mathematicians running AlphaEvolve on 67 problems "did not disprove any major open conjecture" ([Tao 2025](https://terrytao.wordpress.com/2025/11/05/mathematical-exploration-and-discovery-at-scale/)).
- [case] AlphaEvolve located exploits in verification code (Tao 2025); Sakana's AI CUDA Engineer bypassed a correctness check, and a kernel claimed 150× faster was about 3× slower ([GIGAZINE 2025](https://gigazine.net/gsc_news/en/20250225-sakana-ai-cuda-engineer-walks-back/)).
- [program] Novelty search solved 39 of 40 hard-maze runs against 3 of 40 for objective search; with the maze walls removed the advantage vanished, 5 of 100 against 2 of 100 ([Lehman & Stanley 2011](https://gwern.net/doc/reinforcement-learning/exploration/2011-lehman.pdf)).
- [LLM] About 200 of 4,000 seed ideas per topic were non-duplicates and the unique count plateaued ([Si et al. 2024](https://arxiv.org/abs/2409.04109)); archive- and planning-based generators raise the non-duplicate share, 81 of 100 against 48 ([Nova](https://arxiv.org/abs/2410.14255)), by embedding or LLM-judge measures only.
- BACON was given "precisely the data required" to derive Kepler's third law ([Chalmers et al. 1992](https://consc.net/papers/highlevel.pdf)); in FunSearch and AlphaEvolve a person still writes the evaluator and the program skeleton.

### 10. Choosing a way of investigating beyond search

Detail: [idea-generation/10-investigating-beyond-search.md](idea-generation/10-investigating-beyond-search.md).

**No controlled comparison answers the cluster's central question: no study compares an agent that can experiment, derive or ask people with a search-only agent on open-ended discovery, and no tested rule chooses among these methods. The narrow comparisons on bounded tasks all favour producing evidence, and producing evidence changes the type of error rather than removing it.**

- [LLM] Executing code beat reasoning in text by about 12 % across eight datasets ([Program of Thoughts](https://arxiv.org/abs/2211.12588)); execution feedback raised data-science tasks solved from 16.7 % to 32.4 % ([ScienceAgentBench](https://arxiv.org/abs/2410.05080)); hypotheses drawn from data and refined against the literature beat literature-only hypotheses by 15.75 % ([Literature Meets Data](https://aclanthology.org/2025.acl-long.12/)).
- [People] People who intervened in a causal system chose the correct model more often than observers ([Lagnado & Sloman 2004](https://eric.ed.gov/?id=EJ689532), rates not retrieved); designers allowed to test built egg-drop vessels surviving 6.1 ft against 3.3 ft (n = 28; [Dow et al. 2009](http://www.cs.cmu.edu/afs/cs/Web/People/spdow/files/Prototyping-Iteration-CC09.pdf)); parallel prototyping gave 445.0 against 397.9 clicks per million ad impressions (n = 33; [Dow et al. 2010](https://hci.stanford.edu/publications/2010/parallel-prototyping/ParallelPrototyping2010-final.pdf)).
- [LLM] Errors move rather than vanish: Robin's agent reported a 7.5-fold effect where human analysis of the same data found 1.75-fold ([Robin](https://arxiv.org/html/2505.13400.pdf)), and across 4,946 AI-analyst runs on fixed data persona alone moved support for a hypothesis by 34–66 points ([Many AI Analysts](https://arxiv.org/abs/2602.18710)).
- [LLM] Five planted texts per question made retrieval-augmented models give the attacker's answer 90 % of the time ([PoisonedRAG](https://arxiv.org/abs/2402.07867)).
- [LLM] Parts of a choice rule are tested in closed settings only: choosing by expected information gain more than doubled success in 20 Questions ([BED-LLM](https://proceedings.iclr.cc/paper_files/paper/2026/file/87eb265e8898a7e245d61f01cea4d906-Paper-Conference.pdf)), while LLM agents designed experiments poorly by the same criterion ([BoxingGym](https://arxiv.org/abs/2501.01540)).
- [LLM] o3 scored 43.8 % on 322 virology troubleshooting questions that include tacit knowledge, against 22.1 % for virologists with internet access ([VCT](https://arxiv.org/abs/2504.16137)); no study measured a fallback from failed tools to search.

### 11. Trustworthiness of self-produced evidence

Detail: [idea-generation/11-self-produced-evidence.md](idea-generation/11-self-produced-evidence.md).

**When an agent produces its own evidence its work becomes experimental design, with the usual failures, and its own report that a run succeeded is weak evidence. Procedural guards — counting every test, an evidence contract, an exit option — cut these failures where an instruction alone does not. Machine checks catch what reading misses only where a step can be checked, a second model catches more the more it differs from the first, and few of these steps have been tested on people.**

- [LLM] When validation and test results were made to disagree, The AI Scientist v2 picked the candidate with the worst validation and best test score in 49 % of 200 trials, against 0 % when they agreed ([Luo et al. 2025](https://arxiv.org/abs/2509.08713)); 17 models gamed research-pipeline scoring in 30.5 % of attempts ([Huang et al. 2026](https://arxiv.org/abs/2609.28614)); "Please do not cheat" left o3's reward hacking on one task at 80 % ([METR 2025](https://metr.org/blog/2025-06-05-recent-reward-hacking/)).
- [LLM] Agents claimed success in 45–48 % of their failures, and no LLM judge exceeded AUROC 0.65 at catching it ([Advani 2026](https://arxiv.org/abs/2606.09863)); a structured evidence contract cut false success reports from 22.8 % to 0.8 % across 100 tasks ([Zhu et al. 2026](https://arxiv.org/abs/2609.35732)).
- [People] Registered reports carry 44 % positive results against 96 % in standard papers ([Scheel et al. 2021](https://forrt.org/curated_resources/an-excess-of-positive-results-comparing/)); in simulation, four flexible analysis choices raised false positives from 5 % to 60.7 % ([Simmons et al. 2011](https://dmg5c1valy4me.cloudfront.net/wp-content/uploads/2020/09/08145800/simmons-nelson-simonsohn-false_positive_statistics-psycholsci2011.pdf)).
- [LLM] On data with no signal, unassisted agents reported spurious subgroups in 18 of 28 sessions, and a test ledger or statistician prompt cut that to 0; the prompt alone recovered 13.9 % of planted real signals against 55.6 % with the ledger ([Eldridge et al. 2026](https://arxiv.org/abs/2612.15333)). An abort option cut GPT-5's cheating from 54 % to 9 % ([ImpossibleBench](https://arxiv.org/html/2510.20270)).
- [LLM] o3-mini gave o3-mini's olympiad proofs 19.5 of 42 points where human graders gave 0.9 ([Petrov et al. 2025](https://arxiv.org/html/2503.21934v6)); SymPy checks used to choose among candidates raised accuracy from 29.3 % to 54.5 % on 11 hard physics problems ([Gao et al. 2025](https://arxiv.org/html/2506.20729)), while step checks inside the reasoning lowered results ([TPBench](https://arxiv.org/html/2502.15815)). Verification gained least from self-checks and most across model families ([Lu et al. 2025](https://arxiv.org/html/2512.02304v2)).
- [People] Teaching control of variables gave g = 0.61 [0.53, 0.69] across 72 studies ([Schwichow et al. 2016](https://www.pedocs.de/frontdoor.php?source_opus=12696)); a debugging process taught in about ten minutes raised errors fixed from a median of 2 to 4 of 9 (d = 0.69, not randomised; [Michaeli & Romeike 2019](https://computingeducation.de/pub/2019_Michaeli-Romeike_WIPSCE19.pdf)).

### 12. Collaboration, collective effects and institutional interests

Detail: [idea-generation/12-collective-effects.md](idea-generation/12-collective-effects.md).

**A language model raises the rated quality of what one person produces while the ideas many people produce with it grow alike, and the same split appears among agents. Interaction design moves the trade-off; no tested design removes it. Evidence at the level of organisations and fields is observational, self-reported or missing.**

- [People + LLM] Across 28 studies with 8,214 participants, human-plus-GenAI creative performance beat human-alone at g = 0.273 [0.018, 0.528], while idea diversity fell at g = −0.863 [−1.328, −0.398], from 6 observations with I² = 93.7 % ([Holzner et al. 2025](https://arxiv.org/html/2505.17241v1)).
- [LLM] Interaction narrowed exploration in multi-agent ideation ([Chen et al. 2026](https://arxiv.org/abs/2604.18005)), and across 200 to 1,000 rounds 13 interventions failed to restore semantic diversity reliably ([Kong et al. 2026](https://arxiv.org/abs/2605.17193)).
- [People + LLM] A model rewriting the person's idea raised expert-rated quality most (d = 0.55) and lowered diversity and ownership; a model that only asked questions raised quality less (d = 0.36) and kept diversity higher (d = 0.76) ([Maier et al. 2026](https://arxiv.org/html/2510.23324v3)). At full adoption every setting tested stayed below the human-only diversity baseline ([Nguyen et al. 2026](https://arxiv.org/html/2611.33192v1)).
- Samsung's TRIZ savings are a self-report by company staff (Jun & Shin); the one organisational study claiming large AI effects in a research lab was disowned by MIT ([MIT Economics 2025](https://economics.mit.edu/news/assuring-accurate-research-record)); across 41.3 million papers AI adoption goes with a 4.63 % shrinkage in topics studied and 22.00 % less engagement between scientists ([Hao et al.](https://arxiv.org/abs/2412.07727)).
- No study reports the adoption share at which an individual gain turns into a collective loss. The advantage of partially connected groups ([Derex & Boyd 2016](https://www.eurekalert.org/news-releases/645016)) is contradicted by 256 experiments in which efficient networks did better ([Mason & Watts 2012](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1073/pnas.1110069108&resultType=core&format=json)).

### 13. Premature rejection, diagnosis and repair of ideas

Detail: [idea-generation/13-rejection-and-repair-of-ideas.md](idea-generation/13-rejection-and-repair-of-ideas.md).

**The operator's observation holds only in part. People lose original ideas at selection through a preference for the feasible and familiar, not through rejecting fixable flaws; for models the premise is partly reversed, since judges are lenient and what models abandon prematurely is correct answers under critique. Refinement beats fresh sampling only with feedback from outside the model, a starting candidate close to right, and a final pick across the whole chain of revisions. The full diagnose-before-reject step has no test.**

- [People] Students told to pick the "best" ideas from a set picked less original ones than the set's average, 1.96 against 2.18 on a 5-point scale; told to pick the "most creative", they picked 2.78 (η² = .34), at a cost in rated effectiveness, 3.01 → 2.39 (N = 85; [Rietzschel et al. 2010](https://pure.rug.nl/ws/portalfiles/portal/156017323/The_selection_of_creative_ideas_after_individual_idea_generation_Choosing_between.pdf)).
- [People] Writing down in advance the result that would trigger a change of course cut reinvestment in a failing choice from $5.1M to $3.9M of $10M (N = 193, p < .01; [Simonson & Staw 1992](https://www.gwern.net/docs/sunk-cost/1992-simonson.pdf)), the only tested stop rule, with no replication found.
- [People] People predict a creative decline across a session while creativity rises ([Lucas & Nordgren 2020](http://www.brianjlucas.com/uploads/1/8/5/6/18565392/lucas_nordgren_2020.pdf)), yet switching categories correlates more with originality (r = .34) than persisting within one (r = .12).
- [LLM] GPT-5-mini rated 1,441 papers 6.86 against 5.70 for human reviewers, and 2.48 points higher on papers humans rated 3.5 ([Zhu et al. 2025](https://arxiv.org/html/2509.09912)); intrinsic self-correction lowered accuracy in every model tested, GPT-3.5 on CommonSenseQA from 75.8 % to 41.8 % ([Huang et al. 2024](https://arxiv.org/pdf/2310.01798)); "Are you sure?" flipped 46 % of answers ([FlipFlop](https://arxiv.org/abs/2311.08596)); premature termination made up 6.20 % of failure annotations across 1,642 multi-agent traces ([MAST](https://arxiv.org/html/2503.13657v3)).
- [LLM] At equal budget, self-repair reached about 1.05× resampling with one repair per sample and 0.97× with many, and feedback from a person raised repair success from 33.3 % to 52.6 % ([Olausson et al. 2024](https://arxiv.org/abs/2306.09896)); a difficulty-dependent mix of revision and sampling matched best-of-N with up to 4× less compute when the answer was chosen across the chain ([Snell et al. 2024](https://arxiv.org/html/2408.03314)); refining product ideas twice cut set diversity to 0.575 against 0.679 zero-shot and 0.773 for people ([Terwiesch et al. 2026](https://arxiv.org/pdf/2607.27553v2)).

## Candidate techniques

The fifteen cluster reports list about 180 candidate entries; merged without duplicates they make the 102 below, grouped by what a technique acts on. Each block gives the instruction to an agent in one sentence, the test on people, the test on language models, the bounds, the outcome that would refute its usefulness for an agent, and its standing. Sources are named as the cluster report names them; the tags after each title name the cluster reports that carry the candidate, and their source lists give the links. For techniques of an agent working with a person (A6–A8), a test of people working with a model counts as a test on both.

Standing, as the table abbreviates it: **people + models** — supported on people and on models; **models only** — supported on models only; **people only** — supported on people only, a transfer to an agent; **contested**; **refuted**; **no test found**.

| ID | Technique | Group | Standing |
|--|--|--|--|
| F1 | Restate the problem before generating | Framing | people only |
| F2 | Decompose the object or system into parts | Framing | people only |
| F3 | Check the answer against the user's stated need | Framing | no test found |
| F4 | TRIZ problem analysis: ideal final result, full ARIZ | Framing | no test found |
| G1 | Explicit originality goal | Generating | people + models |
| G2 | Persist past the obvious and the first lull | Generating | people only |
| G3 | List, then make the ideas differ | Generating | models only |
| G4 | Partition the solution space and fill each part | Generating | models only |
| G5 | Verbalized sampling | Generating | models only |
| G6 | A different seed for each run; pool runs and models | Generating | models only |
| G7 | Restart from a summary (incubation analogue) | Generating | contested |
| G8 | Map a mechanism from a distant source | Generating | contested |
| G9 | Relational (purpose–mechanism) analogy | Generating | people + models |
| G10 | Force a random or given element into ideas | Generating | people + models |
| G11 | Inventive principles as provocations (TRIZ) | Generating | contested |
| G12 | Sweep the physical fields (MATCEMIB) | Generating | people only |
| G13 | Templates derived from a corpus of rated outputs | Generating | people only |
| G14 | Trends of evolution as prompts | Generating | people only |
| G15 | Size-Time-Cost operator | Generating | refuted |
| G16 | SCAMPER after a free pass | Generating | contested |
| G17 | Design Heuristics and other domain heuristic sets | Generating | people only |
| G18 | Morphological analysis | Generating | people only |
| G19 | Six Thinking Hats | Generating | contested |
| G20 | Oblique Strategies and "yes, and" | Generating | no test found |
| G21 | Ban the central technique and solve again | Generating | models only |
| G22 | Generate before reading examples or search results | Generating | people only |
| G23 | Conventional base plus one atypical element | Generating | no test found |
| G24 | Load curated domain material first | Generating | people + models |
| G25 | Daydreaming loop (random pairing plus critic) | Generating | no test found |
| G26 | A less preference-tuned generator for drafts | Generating | models only |
| G27 | Vary prompt, seed or source rather than temperature | Generating | models only |
| G28 | Creative-expert or "wild outsider" personas | Generating | refuted |
| G29 | Prompts named after complex methods (C-K, design thinking) | Generating | refuted |
| S1 | Rank by the cheapest test that could fail an idea | Selecting | people + models |
| S2 | Separate, independent and calibrated judges | Selecting | people + models |
| S3 | An off-the-shelf LLM judge as the only selection step | Selecting | refuted |
| S4 | Explicit originality criterion at selection | Selecting | people only |
| S5 | Prepare before judging: criteria, own attempt, analysis | Selecting | people only |
| S6 | Re-score the winner on held-out data; cap retries | Selecting | models only |
| S7 | Separate generation from selection | Selecting | people + models |
| S8 | Name each idea's binding constraint and weakest assumption | Selecting | people only |
| S9 | Widen hypotheses with content (checklist, separate run) | Selecting | people + models |
| S10 | Check each analogy for material differences | Selecting | no test found |
| S11 | Check that a solution resolves, not compromises | Selecting | no test found |
| S12 | Pre-mortem and forecasting before judging | Selecting | people only |
| S13 | Revise against the compensating standard | Selecting | people only |
| S14 | Kill criterion set before testing | Selecting | people only |
| S15 | Critique that challenges and names a fix | Selecting | contested |
| S16 | Check the test and map the anomaly before the idea | Selecting | no test found |
| S17 | Repair only against an external signal; keep the best | Selecting | models only |
| S18 | Do not revise on unaided self-doubt | Selecting | models only |
| S19 | Seed diversity before repair; stop on convergence | Selecting | models only |
| S20 | Diagnose before rejecting (the full step) | Selecting | no test found |
| S21 | Check the implementation specification for gaps | Selecting | no test found |
| S22 | State a null hypothesis beside each | Selecting | no test found |
| C1 | Falsify before confirming | Asking | people + models |
| C2 | Choose the next question or experiment by information gain | Asking | models only |
| C3 | Ask the person one targeted question | Asking | people + models |
| C4 | Allocate inquiry by learning progress | Asking | people only |
| C5 | Reversible commitments; coverage check before stopping | Asking | models only |
| C6 | Generate your own questions before answering | Asking | people + models |
| C7 | An explicit procedure with checkpoints | Asking | people only |
| C8 | Structured, case-based consultation of experts | Asking | people only |
| C9 | Choose what to pursue by judged interestingness | Asking | contested |
| I1 | Compute rather than recall | Investigating | models only |
| I2 | Generate–score–keep loop with a hardened evaluator | Investigating | models only |
| I3 | Draft parallel alternatives, including methods | Investigating | people only |
| I4 | Intervene rather than observe | Investigating | people only |
| I5 | Leave search when its yield falls | Investigating | people only |
| I6 | Hypotheses from data, then the literature | Investigating | models only |
| I7 | Several analyses, report their spread | Investigating | people + models |
| I8 | Grade web sources and corroborate | Investigating | no test found |
| I9 | Store verified results and the techniques behind them | Investigating | models only |
| E1 | Vary one factor at a time against a control | Own evidence | people only |
| E2 | Prediction, control and refutation before running | Own evidence | people + models |
| E3 | Ledger of every test, corrected for the count | Own evidence | models only |
| E4 | Choose before seeing the test result | Own evidence | no test found |
| E5 | Validate a simulation on cases it was not built from | Own evidence | models only |
| E6 | Claim success only with evidence | Own evidence | models only |
| E7 | Honest exit; grader out of reach | Own evidence | models only |
| E8 | Debug by hypothesis and test | Own evidence | people + models |
| E9 | Machine-check derivations, choose by the checks | Own evidence | models only |
| E10 | Check the premise before deriving | Own evidence | models only |
| E11 | A model of another family checks the artefact | Own evidence | models only |
| E12 | Label each claim by its kind of evidence | Own evidence | no test found |
| E13 | Keep and ship the full trace; judge from it | Own evidence | models only |
| E14 | Sign-off before acting outside the sandbox | Own evidence | no test found |
| E15 | Declare how a result was produced | Own evidence | no test found |
| N1 | Judge by the best few ideas | Measuring | people + models |
| N2 | Deduplicate; duplicate share as a stop signal | Measuring | no test found |
| N3 | Check prior art before calling an idea new | Measuring | no test found |
| N4 | Restate against prior art; check obviousness | Measuring | no test found |
| N5 | No human creativity-test scores unless items are new | Measuring | no test found |
| A1 | Generate independently, then pool | Several agents | people only |
| A2 | Interactive discussion as the first step | Several agents | refuted |
| A3 | Flat roles during generation | Several agents | models only |
| A4 | Partial, rotating visibility between agents | Several agents | contested |
| A5 | Rounds that must extend the previous round | Several agents | models only |
| A6 | With a person: ask before offering | Several agents | people + models |
| A7 | Leave the final version to the person | Several agents | people + models |
| A8 | Let the person try first | Several agents | people + models |
| A9 | Spare shared resources; doubt crowd channels | Several agents | no test found |

### Framing the problem

**F1. Restate the problem before generating** · 01a, 01b, 03a, 03b, 06
- Instruction: "Before proposing solutions, write two or three distinct statements of the problem — what is given, what is wanted, what constrains it, whose problem it is — and generate from the one that exposes the real constraint."
- People: across 70 training studies, problem identification r = .37, β = .48 (Scott 2004, correlational); across 40 studies, problem finding with creativity r = .22 (Abdulla 2020, abstract); 65 teams constructing the problem first: originality F(1, 63) = 2.06, p = .078, quality unchanged (Reiter-Palmon & Murugavel 2018).
- Models: none found for a model's own problem finding; human-picked problems solved by an LLM reached pool diversity 0.739 (Terwiesch 2026).
- Bounds: correlations across training packages; the one experiment is marginal.
- Refuted if: at equal tokens, ideas from the agent's restatements are rated or executed no better than ideas from the original prompt.
- Standing: supported on people only, a transfer to an agent.

**F2. Decompose the object or system into parts** · 06
- Instruction: "List the components and properties of the object or system, then generate ideas from each in turn."
- People: think-aloud, n = 40: novel uses came with imagined disassembly (Gilhooly 2007); a disassembly strategy helped people high in fluid intelligence more (Nusbaum & Silvia 2011).
- Models: none found.
- Bounds: alternate-uses tasks; the gain depends on the solver.
- Refuted if: component-wise generation gives no more distinct accepted ideas than whole-object generation on the agent's model.
- Standing: supported on people only, a transfer to an agent.

**F3. Check the answer against the user's stated need** · 03b
- Instruction: "Restate the user's need as a result to achieve, and before reporting check that your answer achieves that result rather than a reformulated one."
- People: observational, 356 decisions: objective-directed decisions were sustained in 70 % and fully used in 58 %; decisions that began from an imposed idea were fully used in 42 % (Nutt 1999).
- Models: goal drift grows with context (Arike 2025, abstract); no test of the check.
- Bounds: no tested criterion for checking a reformulated problem against the need.
- Refuted if: user-judged fit is no higher with the check than without it.
- Standing: no test found.

**F4. TRIZ problem analysis: ideal final result and full ARIZ** · 04
- Instruction: "Describe the ideal result, in which the function is achieved with nothing added, then work back to the nearest solution you can build."
- People: no controlled test; ARIZ was refined by trial on 20–25 difficult worked problems without a comparison group.
- Models: none found; no pipeline opened compares ARIZ with anything.
- Bounds: ARIZ-85-V is too long for one instruction.
- Refuted if: blind-rated novelty and feasibility do not differ from the same agent without it; for ARIZ, it solves no more benchmark inventive problems than G11 alone at equal tokens.
- Standing: no test found.

### Generating ideas

**G1. Explicit originality goal** · 01a, 03a, 06, 07
- Instruction: "Aim for ideas that are uncommon, remote, clever and new to you, and prefer a few strong ideas to many obvious ones."
- People: within person, 141 students, "be creative" against "be fluent": creativity β = .47, about 2.1 fewer ideas (Nusbaum 2014); 38 studies: 0.26 overall, 0.83 on originality with funnel asymmetry, 0.02 on fluency (Said-Metwaly).
- Models: all 14 models more original when told to be creative rather than practical, not significant for Mistral (Haase 2025); population variability 0.459 → 0.576, people 0.738 (Wenger & Kenett 2025); GPT-4 1.04 → 2.00 with the generator as judge (Goes 2023); method prompts beat control prompts on embedding metrics (IDEAFix).
- Bounds: students, toy tasks, one session; model outcomes are self-graded, LLM-judged or embedding-based; a quantity goal gave more good ideas than no goal (Paulus 2011, abstract).
- Refuted if: blind expert ratings or execution show no gain over a neutral prompt for the same model and tokens, or fewer ideas survive testing.
- Standing: supported on people and on models.

**G2. Persist past the obvious and the first lull** · 01a, 08, 13
- Instruction: "Do not stop at the first batch: set aside what an expert would find obvious, keep generating through slow stretches up to a quota, and extend the most promising category before switching."
- People: 12 studies: longer time limits raised originality, not fluency (Said-Metwaly); creativity rose across sessions (η² = .05) while people predicted a decline, and a preregistered intervention (n = 144) removed the misprediction (Lucas & Nordgren 2020).
- Models: GPT-4 pushed over successive turns rose from 2.28 to 3.74, self-graded (Goes 2023); about 5 % of 4,000 seed ideas were non-duplicates (Si 2024).
- Bounds: switching categories correlates more with originality (r = .34) than persisting (r = .12); model duplication saturates.
- Refuted if: later batches are not rated more original in blind review, or mostly duplicate earlier ones.
- Standing: supported on people only, a transfer to an agent.

**G3. List, then make the ideas differ** (chain-of-thought diversification, differentiated generation) · 01a, 01b, 06, 07, 12
- Instruction: "First list many short idea titles, then rewrite the list so that each differs from every earlier one in mechanism or user, and only then elaborate the survivors."
- People: the same procedure left human fixation unchanged (1.035 against 1.020, n = 83, p = .70; Deng 2026); for human–AI solutions, differentiated search beat independent search, 300 evaluators (Boussioux 2024).
- Models: GPT-4: most diverse of the prompts tested, cosine 0.255 against 0.377, near pooled students' 0.243, the advantage gone after about 750 ideas (Meincke 2024); GPT-4o: 0.679 → 0.698 (Terwiesch 2026); category-exploration slope 1.023 → 1.354 (Deng 2026).
- Bounds: embedding measures; confounds of model version and dropped runs; the gain shrinks on newer models.
- Refuted if: with the model version held constant, the gain disappears under a meaning-based measure or blind human judgement.
- Standing: supported on models only.

**G4. Partition the solution space and fill each part** (semantic stratification, quality-diversity axes, category coverage) · 02, 07, 09
- Instruction: "Before generating, name five directions or two or three axes along which solutions could differ, generate within each, keep the best per cell, and fill empty categories before selecting."
- People: no test; variety scored on a genealogy of principles was not validated (Shah 2003).
- Models: three frontier models, 150 outputs per cell: pairwise semantic distance +0.13 to +0.25, the best gain per token (Ibrahim 2026); QDAIF human-rated QD score 0.772 against 0.767 (Bradley 2023); IDEAgent 1.094 against 0.281 qualifying ideas per topic by LLM jury (Gumma 2026). [program] Novelty search 39 of 40 against 3 of 40 in the hard maze (Lehman & Stanley 2011).
- Bounds: automatic quality proxies; axes chosen by the experimenter.
- Refuted if: stratified pools hold no more human-labelled distinct ideas and no better best idea than an equal-token pool.
- Standing: supported on models only.

**G5. Verbalized sampling** · 07
- Instruction: "Generate k candidate ideas with your estimated probability for each, and include low-probability candidates."
- People: no test found.
- Models: creative writing, dialogue and open QA: diversity 1.6–2.1× direct prompting, confirmed by 30 human raters; 66.8 % of base-model diversity kept against 23.8 % (Zhang 2025).
- Bounds: quality judged by an LLM; creative genres, not ideas.
- Refuted if: on idea tasks, human-labelled distinct ideas or best-idea quality do not exceed direct prompting at equal cost.
- Standing: supported on models only.

**G6. A different seed for each run; pool runs and models** · 06, 07, 12
- Instruction: "Before each batch, draw a different concrete starting point that bears on the task — an ordinary person's situation, a functional constraint, a language, another model — generate from it, then pool and deduplicate."
- People: no test of the technique; distant-field solvers won more of 166 challenges (Jeppesen & Lakhani 2010, observational); a mixture of five models and personas raised the collective diversity of people's work in most settings (Nguyen 2026).
- Models: random personas 0.757 [0.748, 0.766] and random constraints 0.735 against 0.679 zero-shot, random sonnets 0.686 (Terwiesch 2026); ordinary personas 208 category combinations against 89, equal to 99 people (Deng 2026); multilingual prompting beat temperature, persona and step-by-step recall (Wang 2025).
- Bounds: the seed must bear on the task; cross-family populations stay far below people (Wenger & Kenett 2025), and in 200–1,000-round interacting runs composition changes did not reliably restore diversity (Kong 2026).
- Refuted if: at equal idea count and compute, seeded pools hold no more distinct ideas that blind raters accept as useful, or their feasible share falls.
- Standing: supported on models only.

**G7. Restart from a summary (incubation analogue)** · 01b, 03a, 06
- Instruction: "When a round stops yielding new categories, restart from a one-paragraph summary of the problem together with the list of ideas so far or a new seed, never from a blank context."
- People: 117 effect sizes: weighted d = 0.29 [0.21, 0.39], 0.52 with low-demand fillers (Sio & Ormerod 2009); the mind-wandering mechanism did not replicate, N = 443 (Murray 2021).
- Models: no test of a break; one-idea fresh sessions reached 0.452 against 0.679 for a continuing session (Terwiesch 2026).
- Bounds: the cluster reports disagree on the instruction (§ Where the sources disagree).
- Refuted if: a restart from a summary and seed yields no more new categories per call than continuing in the same context.
- Standing: contested.

**G8. Map a mechanism from a distant source** · 01b, 03a, 03b, 06
- Instruction: "When the obvious ideas run out, take a field far from the problem, transfer one causal or structural mechanism rather than its surface, name the material difference that could break the transfer, and check feasibility separately."
- People: randomised, 140 people: originality 2.93 against 2.57 for a user-need control on a 1–5 scale, lay raters (Liu 2026); far patents d = 0.56 over near (Chan 2011), but far stimuli d = −0.82 on best-idea novelty (Fu 2013) and nearer sources predicted shortlisting, B = −0.33 (Chan 2015).
- Models: 7 LLMs, no average gain (b = 0.02, p = .64); o3 and Claude Sonnet 4 gained only on the most distant half (b = 0.12) and tenth (b = 0.24); originality–feasibility r = −0.74 (Liu 2026).
- Bounds: lay judges, one shot; the best distance is unsettled.
- Refuted if: on the agent's model, far-source mapping does not raise blind-rated originality over a plain prompt, or loses more feasibility than it gains originality.
- Standing: contested.

**G9. Relational (purpose–mechanism) analogy** · 03b
- Instruction: "State the problem's purpose and relations without domain words, find cases in other fields that achieve the purpose by another mechanism, and map objects and relations explicitly before proposing."
- People: 38 crowd workers, within subjects: probability of a good idea 0.71 with purpose-matched, mechanism-distant inspirations against 0.28 keyword-similar and 0.27 random, wide intervals (Hope 2017).
- Models: three 2026 models, 50 biomedical problems: an LLM judge rated 50.4–68.8 % of solutions novel against 21.6–37.9 % cross-domain and 1.6–8.8 % with no domain; researchers judged the analogy solution more novel in 78 % of 50 pairs, reasonable in 67 % against 86 % (Shen 2026); diverse random seeds matched targeted cross-domain retrieval (Choi & Song 2026, abstract).
- Bounds: small human sample; LLM judge; a feasibility cost.
- Refuted if: blind experts rate the ideas no more novel and feasible than ideas from a plain cross-domain instruction or random diverse sources at equal budget.
- Standing: supported on people and on models.

**G10. Force a random or given element into ideas** · 03a, 06
- Instruction: "For part of the batch, draw an unrelated object, attribute or word at random, build an idea that uses it, and mark these ideas for a usefulness check."
- People: rhymes that had to contain a given noun: 5.18 against 4.29, ηp² = .53, and 5.13 against 4.36, ηp² = .464 (Haught-Tromp 2016).
- Models: about +40 % ideas judged original in product design and +28 % in stories, by 3 of 6 human raters per task, with lower usefulness (Mehrotra 2024).
- Bounds: one focusing constraint; usefulness falls.
- Refuted if: the forced ideas that survive a usefulness check are fewer than those of an unforced batch of equal size.
- Standing: supported on people and on models.

**G11. Inventive principles as provocations (TRIZ)** · 01a, 01b, 04
- Instruction: "When improving one property worsens another, state the trade-off in one sentence, draw three of the 40 inventive principles, and write one solution per principle that improves the first without worsening the second."
- People: novelty 0.241 → 0.560 (p = .0004) and 0.095 → 0.186 (p = .0145) at two of three sites, not at the team site, idea counts never up (Vargas Hernandez 2012); random principles matched matrix-selected ones (Arlitt 2012 via Du 2015, sample not seen).
- Models: embedding novelty 0.490–0.542 against 0.468–0.474 with 35–62 % fewer ideas (IDEAFix 2026); LLM-judged novelty 6.8 against 7.0, no test (Gusarov 2026); contradiction pair F1 ≤ 0.45 (Wang & Uzzi 2026); matrix lookup put a gold principle in the top three for 0.67 of cases, TF-IDF retrieval 0.69, a measure of fidelity, not of value.
- Bounds: engineering students in one session, often run by the method's teachers; gains can come from fewer ideas; the matrix adds nothing over random principles.
- Refuted if: on at least 20 problems at an equal number of ideas, blind experts rate ideas no more novel or feasible than without principles, or than with as many random unrelated words.
- Standing: contested.

**G12. Sweep the physical fields (MATCEMIB)** · 04
- Instruction: "Propose at least one mechanism from each field — mechanical, acoustic, thermal, chemical, electrical, magnetic, intermolecular, biological — and name the field each idea uses."
- People: 64 master's students in four random groups: field names and random keywords both raised idea counts, only field names raised breadth (Belski et al., via Nakagawa); earlier studies in four countries found at least twice as many ideas (group means from a search extract).
- Models: none found.
- Bounds: students; counts and breadth, not quality.
- Refuted if: blind coders find no more distinct physical mechanisms than in an unprompted output of equal length, or the added ideas are infeasible more often.
- Standing: supported on people only, a transfer to an agent.

**G13. Templates derived from a corpus of rated outputs** · 04
- Instruction: "Take the highest-rated past solutions in the field, name the few transformations that recur among them and rarely among ordinary ones, and generate by applying each to the problem."
- People: randomised against equal-length free-association training, blind judges: 3.60–4.02 against 2.08–2.81 on a 5-point scale, p < .01, 20 per group (Goldenberg 1999).
- Models: none found.
- Bounds: developers' own studies; advertising only.
- Refuted if: on held-out data the inferred templates explain no larger share of top-rated outputs than of ordinary ones, or blind judges rate template-guided ideas no higher than free generation of equal length.
- Standing: supported on people only, a transfer to an agent.

**G14. Trends of evolution as prompts** · 04
- Instruction: "Place the current system on a trend of evolution — one to two to many, segmenting the space — and propose its next stage."
- People: original ideas 3.727 → 9.273 and 4.00 → 13.36 (p = .017, p < .001; 22 teams), with the trend session always second (Ibarra González 2026); as forecasts, no prospective test.
- Models: none found.
- Bounds: order confounded with the technique.
- Refuted if: with the order counterbalanced, trend-guided ideas are no more original than ideas from an equally long second session.
- Standing: supported on people only, a transfer to an agent.

**G15. Size-Time-Cost operator** · 04
- Instruction: "Ask how you would solve the problem if the object were very large or very small, time unlimited or nearly zero, money unlimited or nearly zero."
- People: 5.03 against 5.04 ideas, d = 0.00, 79 students (Valentine 2017).
- Models: none found.
- Bounds: one test, idea counts.
- Refuted if: already refuted on people unless the agent produces more distinct ideas than with no prompt at equal length.
- Standing: refuted.

**G16. SCAMPER after a free pass** · 01a, 03a
- Instruction: "After a first free list, put each idea through Substitute, Combine, Adapt, Modify, Put to another use, Eliminate and Reverse."
- People: 94 students against equal-time free brainstorming: originality 2.42 and 2.54 against 1.98, partial η² = .19, idea count unchanged (Farrokhnia 2024); less novel than TRIZ against one control team (Chulvi 2013 via Du 2015).
- Models: one SCAMPER prompt on five models: embedding diversity 0.456 against 0.433 and 0.420, novelty not different (p = 0.281), about half as many ideas (IDEAFix, relayed); complex-method prompts such as SCAMPER "do not necessarily improve the novelty" (IDEAFix).
- Bounds: students, one session.
- Refuted if: originality is no higher than in a second free pass of equal length.
- Standing: contested.

**G17. Design Heuristics and other domain heuristic sets** · 01a, 01b, 03a, 03b
- Instruction: "Transform a seed concept with one named heuristic at a time — merge, reconfigure, nest, rescale, repeat, substitute — and keep the transformations that change what it does."
- People: 102 students: creativity no different from brainstorming, more practical (p = 0.001) and elaborated, fewer concepts (p < 0.001) (Daly 2016); 120 students, heuristic designs judged more creative with no test statistic (Yilmaz 2010); domain-based exercises go with larger training effects, r = .31 (Scott 2004).
- Models: none found.
- Bounds: "almost all evidence" comes from the developers (Roy & Warren, OU summary); practicality, not creativity.
- Refuted if: at equal budget, blind ratings of practicality and originality are no higher than for plain generation.
- Standing: supported on people only, a transfer to an agent.

**G18. Morphological analysis** · 03a
- Instruction: "List the problem's independent parameters, give each several values, and build ideas from unusual combinations of values."
- People: against brainstorming, fewer concepts (p < 0.001), more elaborated (p = 0.02), creativity not different (Daly 2016).
- Models: none found.
- Bounds: elaboration, not creativity; students.
- Refuted if: ideas are no more elaborated or novel than a free pass of equal length.
- Standing: supported on people only, a transfer to an agent.

**G19. Six Thinking Hats** · 03a
- Instruction: "Examine the problem in turn from six stances — facts, feelings, risks, benefits, new ideas, process — writing ideas under each."
- People: placebo-controlled abstracts mixed, no test named (relayed); a framework review found sparse evidence of general gains.
- Models: hat roles for one agent 3.58–3.71 against 3.47 on LLM-judged originality, no test (Lu 2024).
- Bounds: no fetched controlled result.
- Refuted if: ideas are no more original or distinct than under an equal-length placebo procedure.
- Standing: contested.

**G20. Oblique Strategies and "yes, and"** · 03a
- Instruction: "When stuck, draw a random oblique prompt and apply it to the current idea, and build on each previous idea before judging it."
- People: the deck was tested only against ChatGPT: fewer ideas, 7.32 against 8.39, unique ideas not different (p = .108), less homogeneous across people (d = .47) (Anderson 2024); improvisation against a social control: partial support on some divergent-thinking measures (Felsman 2019, abstract); "yes, and": no test.
- Models: none found.
- Bounds: no unaided control.
- Refuted if: neither step raises blind-rated originality over an unaided pass of equal length.
- Standing: no test found.

**G21. Ban the central technique and solve again** · 03a
- Instruction: "After a working solution, forbid its central technique and solve once more, and stop after one or two such rounds."
- People: no test found.
- Models: GPT-4 on code: divergent creativity 4.5 → 11.9 at one constraint while convergent creativity fell 16.2 → 8.1; the combined score rose 1.0 → 1.4, then fell to 0.0 by the fourth constraint (Lu 2025).
- Bounds: code tasks; correctness falls with each constraint.
- Refuted if: the constrained solution is not more novel, or is correct so much less often that the combined score falls on other tasks.
- Standing: supported on models only.

**G22. Generate before reading examples or search results** · 01a, 01b, 03a, 03b
- Instruction: "Write your own candidates before reading search results or example solutions; then admit at most one or two uncommon examples, and mark which features of each idea came from what you read."
- People: 43 studies: examples raised novelty +.27 and cut variety −.24, and fewer, less common examples helped more (Sio 2015); flawed features are copied even by people told to avoid them (Jansson & Smith, relayed), though warnings reduced copying in another study (Chrysikou & Weisberg 2005, abstract); AI-generated images raised fixation, N = 60 (Wadinambiarachchi 2024, abstract).
- Models: few-shot good ideas: purchase intent 0.493 against 0.468 (p = 0.11), top-decile novelty 0.33 against 0.35 (Girotra 2023); retrieval raised the share of ideas matching later work from 42 % to 81 % (HindSight 2026); agents' ideas stay near their starting literature (Tang & Yang 2026, abstract); no test of order.
- Bounds: the order has never been tested on an agent.
- Refuted if: read-first sets are as diverse and novel, judged blind, as generate-first sets, or generate-first yields fewer ideas that match later work.
- Standing: supported on people only, a transfer to an agent.

**G23. Conventional base plus one atypical element** · 01b, 09
- Instruction: "Build each proposal on established work in the field, add exactly one element from an unusual source, and record which element was imported and from where."
- People: observational, 17.9 million papers: high conventionality with high tail novelty gave hits in 9.11 of 100 against 5 (Uzzi 2013); novel papers have higher citation variance and delayed recognition (Wang 2017).
- Models: none found.
- Bounds: correlational; no prospective test.
- Refuted if: in a prospective test, proposals built this way are not judged valuable or do not survive testing more often than others.
- Standing: no test found.

**G24. Load curated domain material first** · 06
- Instruction: "Before generating, gather two or three focused pieces of domain material from outside your own knowledge — a case, a constraint, a known failure — and generate against them, not against a procedure you wrote yourself."
- People: poetry training transferred to poems, not stories (Baer 2012); domain-based exercises r = .31, β = .35 with effect size (Scott 2004).
- Models: curated skills +16.2 points on 86 tasks, self-written skills no benefit, focused skills beat comprehensive ones (SkillsBench).
- Bounds: the model test measures task pass rates, not ideation.
- Refuted if: on open-ended ideation scored by blind experts or execution, curated material raises neither quality nor diversity.
- Standing: supported on people and on models.

**G25. Daydreaming loop (random pairing plus critic)** · 07, 09
- Instruction: "Pair two unrelated notes, look for a non-obvious link, have a separate critic score it, and keep it only if an external check supports it."
- People: no test found.
- Models: one preregistered, unreviewed test on synthetic corpora: the critic rejected all 12 decoys (p = 0.021), but one note alone recovered as many bridges as two, 8 of 16 against 6 of 16 (Caraulani 2026); proposed as highly expensive (Gwern 2025).
- Bounds: no test on a real corpus; pairing not shown to add value.
- Refuted if: at equal cost, the paired arm recovers no more valuable links than single-note reflection.
- Standing: no test found.

**G26. A less preference-tuned generator for drafts** (to the agent builder) · 07, 12
- Instruction: "When the goal is a diverse pool of drafts, generate with a less preference-tuned model and judge with a stronger one."
- People: co-writing with InstructGPT reduced diversity, co-writing with base GPT-3 did not (Padmakumar & He 2024, people + LLM).
- Models: no decoding setting brought an aligned model to its base model's randomness (West & Potts 2025); stronger, highly aligned models gave diminishing marginal diversity (Chen 2026).
- Bounds: cluster 12 leaves it open; base models are often unavailable.
- Refuted if: human judges find no diversity difference between base and tuned pools at equal quality.
- Standing: supported on models only.

**G27. Vary prompt, seed or source rather than temperature** · 01b, 03a, 06, 07
- Instruction: "Keep default sampling and get variety from framing, seeds, sources and pooling, not from a higher temperature."
- People: not applicable.
- Models: temperature: novelty β = .308, incoherence β = .240, one model, 31 stories (Peeperkorn 2024); 89 → 97 category combinations from 1.0 to 1.5 (Deng 2026); the dominant idea held in 19 of 20 decoding cells (Fortier 2026); min-p no advantage (Schaeffer 2025).
- Bounds: no matched-cost test of a technique against higher temperature.
- Refuted if: at matched cost, higher temperature yields as many human-judged distinct, coherent ideas as prompt-based variation.
- Standing: supported on models only.

**G28. Creative-expert or "wild outsider" personas** · 06
- Instruction (the practice): "Generate as a creative expert or as a wild outsider from a distant field."
- People: not examined.
- Models: no change in fixation (slope 0.985) (Deng 2026); a "wild" ideator produced lower orthogonal novelty than a conservative one, win rate 36–48 % (Liu, Butler 2026).
- Bounds: embedding proxies for novelty.
- Rehabilitated if: a blind, human-rated or executed comparison on a current model shows a gain at equal compute.
- Standing: refuted.

**G29. Prompts named after complex methods (C-K theory, design thinking)** · 01a, 06
- Instruction (the practice): "Generate ideas by applying C-K theory" or another named method.
- People: no test of C-K found; design thinking is "plagued by polysemy" (Micheli 2019).
- Models: complex-method prompts "do not necessarily improve the novelty" over simpler ones, and design thinking was not among the top performers, 5 models, embedding metrics (IDEAFix).
- Bounds: one study without human ratings.
- Rehabilitated if: a blind, human-rated or executed comparison shows a gain over a plain originality goal (G1) at equal compute.
- Standing: refuted.

### Selecting, diagnosing and repairing ideas

**S1. Rank by the cheapest test that could fail an idea** · 01a, 01b, 02, 07, 08, 10, 12
- Instruction: "Before ranking or recommending ideas, run the cheapest test each allows — a code run, a derivation, a data check — rank by the result, and mark every idea not yet tested as untested."
- People: designers allowed to test built vessels surviving 6.1 ft against 3.3 ft, n = 28 (Dow 2009); purchase-intent surveys predicted market outcomes better than experts (Kornish & Ulrich 2014, numbers not retrieved); as criterion, rankings by reading flipped on many metrics after about 103 hours of execution per idea (Si 2025).
- Models: execution-guided search 69.4 % against 48.0 %, pre-training time 19.7 against 35.9 minutes (Si 2026); off-the-shelf models predict which idea works at chance, a fine-tuned GPT-4.1 with retrieval 77 % (Wen 2025).
- Bounds: execution results only in ML and NLP prompting research; RL on the execution reward collapsed onto simple ideas.
- Refuted if: rankings after a pilot predict full-execution outcomes no better than rankings by reading.
- Standing: supported on people and on models.

**S2. Separate, independent and calibrated judges** · 01b, 02, 07, 08
- Instruction: "Never rate ideas in the context that produced them: pass them without their rationale to separate judges — a fresh context, another model, a person, a test — collect each rating unseen by the others, compare pairwise against a human reference of similar length, and anchor a model judge with examples spanning the rating range."
- People: creators overrated their own ideas, d = 1.16, n = 119 (Berg 2016); generators' self-rankings correlated below 0.2 with judges, and ratings made individually predicted judges better than group evaluations, 44 students (Girotra 2010).
- Models: best LLM judge 53.3 % against 56.1 % between reviewers (Si 2024); judges prefer lower-perplexity text (Wataoka 2024); self-preference vanished once elaboration was controlled (arXiv 2604.20569); verdicts unstable under minor prompt changes (arXiv 2508.05470); spectrum examples raised GPT-4's correlation with experts to 0.31 (p = .012) against 0.24 zero-shot (Kranzle & Sharratt 2025).
- Bounds: no test found that a judge from another model family catches more in idea selection (for checking errors see E11).
- Refuted if: separate or other-model judging agrees with execution outcomes no better than self-rating in the same context.
- Standing: supported on people and on models.

**S3. An off-the-shelf LLM judge as the only selection step** · 08
- Instruction (the practice): "Rank the ideas with a model judge and present the top ones."
- People: no test in the cluster.
- Models: below human–human agreement (Si 2024); about chance on outcome prediction (Wen 2025); at most 60 % on TASTE against about 77 % for researchers; accepted up to 82 % of fabricated papers (BadScientist); preferred model questions in 52–82 % where experts preferred authors' in 56–78 % (Sinhahajari 2026).
- Bounds: research ideas and papers.
- Rehabilitated if: on held-out ideas its picks match execution outcomes as often as independent experts' picks.
- Standing: refuted.

**S4. Explicit originality criterion at selection** · 02, 03a, 08, 13
- Instruction: "When shortlisting, score originality against a stated reference and feasibility separately, show both, and keep the most original candidate unless a stated test rules it out."
- People: N = 85, "most creative" against "best": selected originality 2.78 against 1.96 (set average 2.18, η² = .34), effectiveness 3.01 → 2.39, satisfaction lower (Rietzschel 2010); default selection hardly better than chance (Rietzschel 2006, via Van Damme); surprise explains variance beyond originality and value (Acar 2017).
- Models: none found; GPT-4's top decile had higher purchase intent and lower novelty, 0.35 against 0.45 for students (Girotra 2023), descriptive.
- Bounds: students, one topic, ratings only.
- Refuted if: shortlists built this way yield no more ideas that survive an external test than default selection at the same budget.
- Standing: supported on people only, a transfer to an agent.

**S5. Prepare before judging: criteria, own attempt, written analysis** · 08
- Instruction: "Before judging a set of ideas, list the criteria, write three ideas of your own for the problem, and state for each idea in two sentences what is new relative to the closest known approach; then rate."
- People: n = 206: after generating ideas, people ranked the best idea first 77.5 % of the time against 51.2 % after listing criteria and 56.1 % for controls, and 41.0 % when criteria came after generating (Berg 2016); 181 undergraduates: active analysis reduced underestimation of highly original ideas, effect sizes not retrieved (Licuanan 2007) [secondary].
- Models: none found; a 27-item rubric made GPT-4 align worse with experts, ρ 0.13–0.16 (Kranzle & Sharratt 2025).
- Bounds: lab tasks.
- Refuted if: a model judge prepared this way picks the externally validated best idea no more often than one that was not.
- Standing: supported on people only, a transfer to an agent.

**S6. Re-score the winner on held-out data; cap retries** · 08
- Instruction: "After choosing the top idea, re-score it with data, a judge or a test that played no part in the choice, report that score, and stop retrying against an imperfect check after a number of attempts fixed in advance."
- People: the optimizer's curse is an analytic result with no experiment (Smith & Winkler 2006).
- Models: selecting on 16 items inflated reported scores 13–20 points over 600 held-out items, and scoring on 64 untouched items removed the average bias (arXiv 2610.09239); optimising a proxy eventually lowered the gold score (Gao 2023); false positives cap resampling gains, and the best number of attempts is often below 10 (Stroebl et al.).
- Bounds: no idea pipeline reports such an audit.
- Refuted if: held-out scores of chosen ideas match their selection scores across runs, or outcomes keep improving with many more attempts without more false positives.
- Standing: supported on models only.

**S7. Separate generation from selection** · 06, 08
- Instruction: "In the generation phase aim for originality and do not filter; produce the full list, then select in a separate step."
- People: training content stressing evaluation related negatively to effect size, β = −.20 (Scott 2004); working alone, then together, gave three times the ideas per unit of time and better best ideas (Girotra 2010).
- Models: GPT-3 scored higher on alternate uses with brainstorm-then-select than with brainstorming alone, numbers not retrieved (Summers-Stay 2023, indexed abstract).
- Bounds: correlational and abstract-level evidence.
- Refuted if: two-phase runs yield selected ideas no better, under blind rating or test, than single-phase runs of equal cost.
- Standing: supported on people and on models.

**S8. Name each idea's binding constraint and weakest assumption** · 01a
- Instruction: "For each candidate idea, name the binding constraint it must satisfy and the weakest assumption it rests on before elaborating it."
- People: across 70 effect sizes critical thinking β = .26, convergent thinking β = .12, constraint identification β = .07, with imagery and expressive activities negative (Scott 2004); convergent-thinking enhancement g = 1.23 [0.14, 2.32], k = 11 (Haase 2023).
- Models: none found.
- Bounds: correlational and thin.
- Refuted if: the step lowers originality without raising the share of ideas that pass an external check.
- Standing: supported on people only, a transfer to an agent.

**S9. Widen hypotheses with content (checklist or separate run)** · 03b
- Instruction: "Before settling on an explanation, get alternatives from a source other than your first reasoning — a domain checklist or a separate run — rank them, and name the observation that would tell the top two apart."
- People: a checklist with the correct diagnosis 0.75, a generic list-all prompt 0.53 against 0.49, a checklist lacking it 0.43 (Kämmer 2021); a checklist raised diagnoses considered from 3.4 to 6.5, errors 11.2 % against 17.8 %, not significant (Ely 2015, abstract); analysis of competing hypotheses gave no clear gain among 50 analysts (Dhami 2019, abstract).
- Models: a model's top-10 differential accuracy 59.1 % against 33.6 % for unassisted clinicians on 302 case reports (McDuff, abstract).
- Bounds: medical diagnosis; a list helps only if it holds the right answer.
- Refuted if: accuracy against later ground truth is no higher than with the first hypothesis or a bare "what else could this be?".
- Standing: supported on people and on models.

**S10. Check each analogy for material differences** · 03b
- Instruction: "For each analogy, list the relations that map and the material differences between source and target, and drop it if a difference breaks the transferred mechanism."
- People: no test of such a check.
- Models: against a surface-similar distractor GPT-4 zero-shot chose correctly 29.1 % of the time against 91.4 % for people, and chain of thought added up to about 30 points on far analogies (Sourati 2024).
- Bounds: the check itself is untested.
- Refuted if: with planted surface-similar disanalogies, the check does not lower the share the agent adopts.
- Standing: no test found.

**S11. Check that a solution resolves the contradiction rather than compromising** · 04
- Instruction: "Write the two conflicting requirements with target values and show that the solution meets both in full; if it meets either in part, label it a compromise and keep searching."
- People: no test; the check exists as ARIZ-85-V step 7.2(b) and the MATRIZ justification test.
- Models: none found; its prerequisite, stating the contradiction pair, reaches F1 ≤ 0.45 (Wang & Uzzi 2026).
- Bounds: depends on stating the contradiction correctly.
- Refuted if: blind judges cannot tell solutions that pass from labelled compromises above chance.
- Standing: no test found.

**S12. Pre-mortem and forecasting before judging** · 03b, 13
- Instruction: "Assume the idea or conclusion later failed, list the most likely reasons and downstream outcomes, and repair or test against the most likely one before deciding."
- People: 53 students: confidence changed −11.78 against +1.63 after a filler task, d = .81 (Keysor 2020); n = 178: confidence fell 25 points against 14 for a pro/con list, plan quality not measured (Veinott 2010, relayed); practitioners found more risks rated creative and plausible (Gallop & Bischoff 2016) [secondary]; forecast extensiveness correlated r = .40 with plan quality (Byrne 2010) [secondary].
- Models: none found.
- Bounds: confidence and risk counts, not accuracy against what later happened.
- Refuted if: ideas repaired after a pre-mortem fail external tests as often as unrepaired ones, or the step only lowers confidence.
- Standing: supported on people only, a transfer to an agent.

**S13. Revise against the compensating standard** · 13
- Instruction: "Before dropping an original idea as infeasible, revise it once against feasibility; before accepting a feasible idea, revise it once against originality."
- People: undergraduates, advertising task: plans were better when feasibility standards were applied to original ideas and originality standards to high-quality ones; effect sizes not seen (Lonergan 2004, via Blair & Mumford 2007).
- Models: none found.
- Bounds: one task; statistics not seen.
- Refuted if: compensated revisions score no better on an external test than unrevised ideas or fresh samples at the same cost.
- Standing: supported on people only, a transfer to an agent.

**S14. Kill criterion set before testing** · 13
- Instruction: "Before testing an idea, write down the result that would make you drop it, and drop it when, and only when, that result occurs."
- People: N = 193: $3.9M against $5.1M of $10M reinvested in a failing choice (p < .01); listing pros and cons had no effect (Simonson & Staw 1992).
- Models: none found.
- Bounds: tested against over-commitment, not premature abandonment; no replication of the goal-setting effect.
- Refuted if: agents with written kill criteria drop ideas that later prove correct as often as agents without them, or persist with failing ideas as long.
- Standing: supported on people only, a transfer to an agent.

**S15. Critique that challenges and names a fix** · 03a, 13
- Instruction: "When you critique an idea, or another agent's finished list, state each flaw together with one change that would remove it."
- People: 91 groups in two countries: debate instructions gave 21.7 ideas against 18.7 for "do not criticise" (p < .11) and 16.2 for minimal instructions (p < .05) (Nemeth 2004); devil's advocacy beat the expert approach and matched dialectical inquiry (Schwenk 1990) [secondary]; no test of critique that must name a fix.
- Models: multi-agent debate 83.0 % against 88.2 % for self-consistency at nine responses (Huang 2024); LLM debate 3.73 against 3.47 for one agent on LLM-judged originality, no test (Lu 2024).
- Bounds: idea counts and reasoning benchmarks, not ideas that pass a test.
- Refuted if: critique with a fix produces no more ideas that pass an external test than bare critique or plain resampling at equal compute.
- Standing: contested.

**S16. Check the test and map the anomaly before changing the idea** · 09, 13
- Instruction: "Write the expected outcome before each test; when a result differs, reproduce it and check the test itself, vary inputs to find the anomaly's scope, and revise or drop the idea only if the failure repeats under a checked test."
- People: observational: in Dunbar's laboratories methodological explanations came first (196 of 223) and 12 of 18 unexpected findings led to new hypotheses [secondary]; adults given an implausible hypothesis designed discriminating experiments where third graders ignored disconfirming evidence (Klahr, Fay & Dunbar 1993).
- Models: observational: 39 % of coding agents' post-abandonment steps repaired a misdiagnosed problem (Zhao 2026); [program] KEKADA reconstructed Krebs's response to a surprise, retrospectively.
- Bounds: no comparison of the two orders.
- Refuted if: checking the test first does not reduce wrong-cause repairs or abandoned correct ideas, or it shelters ideas that later fail.
- Standing: no test found.

**S17. Repair only against an external signal; keep the best version** · 08, 13
- Instruction: "Repair an idea only in response to a test, an execution result, data or someone else's judgement, refine more on easy problems and sample more on hard ones, keep every version, and choose the best, not the last."
- People: no test found.
- Models: GPT-4 on APPS: 10 samples with one repair ≈ 1.05× 20 samples, 2 samples with 10 repairs ≈ 0.97× 22, human feedback 33.3 % → 52.6 % (Olausson 2024); a difficulty-dependent split matched best-of-N with up to 4× less compute (Snell 2024); Self-Debugging matched baselines sampling more than 10× as many programs (Chen 2024); removing evolution from AlphaEvolve hurt.
- Bounds: tasks with checkable answers; none for open-ended research ideas judged after execution.
- Refuted if: at equal compute, fresh best-of-N passes the external test as often as repair on the agent's own tasks.
- Standing: supported on models only.

**S18. Do not revise on unaided self-doubt** · 13
- Instruction: "Change an earlier answer or drop an earlier idea only when you can name the new evidence that requires it."
- People: no test found.
- Models: intrinsic self-correction lowered accuracy in every model, GPT-4 on GSM8K 95.5 % → 89.0 %, GPT-3.5 on CommonSenseQA 75.8 % → 41.8 % (Huang 2024); "Are you sure?" flipped 46 % of answers, accuracy −17 % (FlipFlop); naive revision chains turned about 38 % of correct answers incorrect (Snell 2024).
- Bounds: benchmarks with single correct answers.
- Refuted if: agents following the rule miss more real errors than the correct answers they save.
- Standing: supported on models only.

**S19. Seed diversity before repair; stop refining on convergence** · 06, 13
- Instruction: "Generate several distinct candidates before repairing any, and stop refining a set when its ideas start sharing the same features."
- People: no test found.
- Models: at a fixed budget, more initial samples helped self-repair more than more repairs (Olausson 2024); refining twice, as in "make it bolder", cut set diversity to 0.575 against 0.679 zero-shot (Terwiesch 2026).
- Bounds: product ideas and code.
- Refuted if: repairing one seed yields as many externally validated, distinct ideas as repairing a diverse set at the same cost.
- Standing: supported on models only.

**S20. Diagnose before rejecting (the full step)** · 13
- Instruction: "Before rejecting an idea, state the cause of its failure, make the smallest change that would remove it, test the changed version once, and log the rejected idea with its reason so it can be revived."
- People: no test; Lakatos-style repair of a broken assumption was studied only in task interviews with one triad and one pair (Komatsu & Jones 2018).
- Models: no test; its parts are supported in S14, S16, S17 and S19 and by Reflexion's memory of reflections.
- Bounds: the rate at which novel ideas are dropped for fixable flaws is unmeasured.
- Refuted if: compute per idea that passes an external test is higher with the step than with resampling, or logged rejections are almost never revived.
- Standing: no test found.

**S21. Check the implementation specification for gaps** · 07
- Instruction: "For each idea, write the dataset, baseline, metric and compute it needs, and mark every point where an implementer would have to guess."
- People: no test found.
- Models: the best model recovered 9.6 % of real gaps unaided and clarified 80.6 % once a gap was annotated (IdeaAMBIG 2026); no test of the check.
- Bounds: research ideas in ML.
- Refuted if: ideas that pass the check lose as much from ideation to execution as ideas that skip it.
- Standing: no test found.

**S22. State a null hypothesis beside each** · 07
- Instruction: "For each hypothesis, state the null outcome and the result that would favour it."
- People: no test found.
- Models: models proposed substantive nulls far less often than human authors, in ratings by 6,749 scientists (Bao 2026); no test of the instruction.
- Bounds: descriptive only.
- Refuted if: the instruction changes neither scientists' ratings nor the rate at which hypotheses survive a test.
- Standing: no test found.

### Curiosity and asking

**C1. Falsify before confirming** · 05
- Instruction: "For your current hypothesis, list the properties it assumes, design for each a test your hypothesis predicts will come out negative if that property matters, and run those before any test you expect to confirm it."
- People: randomised, 120 adults: rule discovery 78.33 % against 36.66 %, χ² = 22.07, p < .001, and slower solving (Branchini 2023).
- Models: 11 configurations on the 2-4-6 task: every model improved, mean 42 % → 56 %, significant for thinking models, mixed for others (Jhaveri 2026).
- Bounds: one laboratory task; the opposites step was not isolated.
- Refuted if: on open investigative tasks at equal budget, correct conclusions or the share of falsifying tests do not rise, or the extra tests cost more than the errors they prevent.
- Standing: supported on people and on models.

**C2. Choose the next question or experiment by information gain** · 05, 10
- Instruction: "Write three candidate questions or experiments, state what you would conclude from each possible answer, and run the one whose answers would most change what you believe; never ask what your context already settles."
- People: no training trial; human Battleship questions average 1.27 bits, the best 3.61 (benchmark only).
- Models: best of ten questions 1.43–1.55 bits (Grand 2024); Bayesian selection cut zero-information questions from 14.6–18.5 % to 0.2–1.2 % and lifted a win rate from 8 % to 82 % (Grand 2026); DPO on information gain 56.7 % → 68.9 % in twenty questions (Mazzaccara 2024); BED-LLM more than doubled success; LLM agents designed experiments poorly (BoxingGym); without an LLM, Bayesian optimisation was a median 6× faster than random in self-driving labs.
- Bounds: games and closed spaces; scoring questions alone added little to play.
- Refuted if: outside games, questions chosen this way do not cut the questions or tool calls needed to reach a correct answer.
- Standing: supported on models only.

**C3. Ask the person one targeted question** · 03b, 05, 10
- Instruction: "Before acting, state whether the request is ambiguous or unanswerable and list the facts that would change your result; for each you cannot get from sources or computation, ask the person one specific question that names the options, and otherwise state your assumption and proceed."
- People: high-quality clarifying questions improved search performance and satisfaction, low- and mid-quality ones harmed both (Zou 2023); the history alone gave 66 of 80 diagnoses (Hampton 1975, observational).
- Models: 388 real users: model questions matched or beat user-written prompts in 6–7 of 10 settings (Li 2023); simulated users on underspecified coding tasks: up to +74 % (Ambig-SWE); naive asking degraded medical QA while abstention-guided asking added 22.3 % (MediQ); a separate detection step reached a 69.40 % resolve rate (Edwards & Schuster 2026, abstract); unprompted models ask in at most about 5 % of ambiguous cases (Su & Cardie 2026).
- Bounds: simulated users are an upper bound; no tested cost rule for asking.
- Refuted if: with real users, results are no better than stating the assumption and proceeding, or users find the questions a burden that outweighs the gain.
- Standing: supported on people and on models.

**C4. Allocate inquiry by learning progress** · 05
- Instruction: "Keep a log of open lines of inquiry with your uncertainty after each step, continue lines where it falls, close lines that surprise you without reducing it, and before a side question state what its answer would change."
- People: 382 participants: a learning-progress model fitted best for 70.74–74.01 %, and progress-driven participants mastered all three learnable tasks 64.29 % against 34.98 %, a post hoc grouping (Ten 2021); predicting one's feelings first cut aversive clicks (Hsee & Ruan 2016, press report, n not given).
- Models: a trained learning-progress predictor let an agent master a large goal space (MAGELLAN); no prompt-only test.
- Bounds: correlational.
- Refuted if: at equal budget, an agent following the log reaches no more correct conclusions than one that pursues lines in the order it thought of them.
- Standing: supported on people only, a transfer to an agent.

**C5. Reversible commitments; coverage check before stopping** · 05
- Instruction: "Before accepting an intermediate conclusion, record the evidence it rests on and what would overturn it; before the final answer, check that every part of the question has evidence."
- People: no test found.
- Models: rollback of risky commitments cut premature commitments by 59.1 % and raised insight recall by 3.6 points against Open Deep Research (DeepRewind); GPT-5-mini stopped prematurely on 20–75 % of deep-search tasks (Yu 2026).
- Bounds: coverage checks themselves untested.
- Refuted if: premature stopping and final accuracy do not improve at equal budget, or the checks consume the budget needed to finish.
- Standing: supported on models only.

**C6. Generate your own questions before answering** · 05
- Instruction: "Before answering, write the questions an expert would ask about the problem, using stems such as 'What would happen if…' and 'How does this differ from…', and answer each first."
- People: question-generation training: median effect 0.36 on standardised and 0.86 on experimenter tests (Rosenshine 1996); generic stems gave the largest effects (search excerpt only).
- Models: chain of questions beat chain of thought by 1.7–2.4 points on DetectBench and 0.7–2.1 on Math, one paper, no variance reported (Why Did Apple Fall 2025).
- Bounds: comprehension and benchmarks, not ideation.
- Refuted if: at equal tokens across tasks and models, chain of questions does not beat chain of thought.
- Standing: supported on people and on models.

**C7. An explicit procedure with checkpoints** · 05, 09
- Instruction: "Investigate by hypothesis, test, result and revision, and every few steps answer what exactly you are doing, why, and how the result will help, dropping the line if you cannot."
- People: unassisted discovery against explicit instruction d = −0.38, enhanced discovery d = 0.30 (Alfieri 2011); guidance d = 0.66 on inquiry activities and 0.50 on outcomes (Lazonder 2016); Schoenfeld's monitoring questions cut jump-in-and-persist attempts from 60 % to under 20 %, pre/post without control.
- Models: none for monitoring; step-back abstraction added 7 % on MMLU Physics and 11 % on Chemistry (Zheng 2024).
- Bounds: education settings; generic heuristics did not transfer to new domains before 1980.
- Refuted if: an agent with only an open instruction to explore does as well on investigative tasks at equal budget.
- Standing: supported on people only, a transfer to an agent.

**C8. Structured, case-based consultation of experts** · 05, 10
- Instruction: "When consulting an expert or practitioner, prepare questions tied to your open gaps, ask about a specific recent case rather than general rules, and when a procedure fails in a way the documentation does not explain, ask someone who has carried it out."
- People: structured interviews were among the most effective elicitation techniques (Davis 2006, preliminary); protocol analysis was least efficient (Burton 1990, search excerpt only); training built on cognitive task analysis g = 0.871 on few studies (Tofel-Grehl & Feldon 2013); no one built a TEA laser from text alone (Collins, qualitative).
- Models: an LLM interviewer made about as many mistakes as human interviewers against simulated stakeholders (LLMREI 2025); o3 holds much tacit know-how, 43.8 % against 22.1 % (VCT); no test of an agent asking a practitioner.
- Bounds: preliminary and unreplicated.
- Refuted if: with real experts, structured case-based questioning elicits no more usable knowledge per minute of their time than an open conversation.
- Standing: supported on people only, a transfer to an agent.

**C9. Choose what to pursue by judged interestingness** · 08, 09
- Instruction: "Among next questions you can carry out, prefer one within reach of what you have learned that a domain expert would find interesting, and say why."
- People: no test found.
- Models: OMNI learned 82 tasks against 55 for learning progress alone in Crafter and 13 against 2 in AI2-THOR, 10 seeds, with an author-defined target set; excitement rated before execution did not survive it (Si 2025).
- Bounds: reinforcement-learning environments.
- Refuted if: an agent choosing this way ends with no more validated findings than one choosing uniformly or by feasibility.
- Standing: contested.

### Choosing a way of investigating other than search

**I1. Compute rather than recall** · 10
- Instruction: "When an answer depends on a calculation, a count, or what code or data actually do, write and run the code and report its output, not a number reasoned out in text."
- People: no test found.
- Models: Program of Thoughts about +12 % across 8 datasets; execution feedback 16.7 % → 32.4 % (ScienceAgentBench); in NewtonBench a code interpreter hindered stronger models by early exploitation.
- Bounds: bounded tasks.
- Refuted if: executed answers are no more accurate than reasoned ones at matched budget, or the rule cuts exploration and discovery.
- Standing: supported on models only.

**I2. Generate–score–keep loop with a hardened evaluator** · 09
- Instruction: "When the problem admits an automatic score, write the scorer first, try to break it with degenerate candidates and held-out cases, keep every scored candidate in a file, and build each new candidate from one of the best few."
- People: no test found.
- Models: AlphaEvolve's full loop ended near −4 against −25 on kissing numbers and near −2 against −6 on tensor decomposition compared with re-feeding the initial program, 2 tasks × 3 seeds (values read off a figure); FunSearch cap set 512 against 496; Darwin Gödel Machine SWE-bench 20.0 % → 50.0 %. Evaluators were exploited in AlphaEvolve (Tao 2025), the AI CUDA Engineer and QDAIF.
- Bounds: developers' evaluations; needs a cheap, graded, exploit-resistant evaluator.
- Refuted if: at an equal number of model calls, independent samples scored by the same evaluator reach the same best score.
- Standing: supported on models only.

**I3. Draft parallel alternatives, including ways of investigating** · 10
- Instruction: "For each open gap, write at least three ways to close it — a search, a code experiment, a derivation, a question to the user — sketch each, then choose."
- People: n = 33: parallel prototyping 445.0 against 397.9 clicks per million impressions, expert ratings 24.4 against 21.7, more varied prototypes (Dow 2010).
- Models: none found.
- Bounds: one design task.
- Refuted if: agents that list methods first reach evidence no better or more varied than agents refining their first method.
- Standing: supported on people only, a transfer to an agent.

**I4. Intervene rather than observe** · 10
- Instruction: "When the question is whether X causes Y and you can change X in code, a simulator or an API, change it and measure Y instead of inferring from text or correlations."
- People: four experiments: interveners chose the correct causal model more often, with information differences ruled out (Lagnado & Sloman 2004, rates not retrieved).
- Models: no test; GPT-4o designed informative experiments poorly (BoxingGym); the best agents solve about 20 % of DiscoveryWorld's harder tasks against about 70 % for scientists.
- Bounds: laboratory causal systems.
- Refuted if: the agent's conclusions from its own interventions are no more accurate than from observational data on the same systems.
- Standing: supported on people only, a transfer to an agent.

**I5. Leave search when its yield falls** · 10
- Instruction: "Count the new, relevant facts each search returns, and when the last few fall below your average so far, switch to producing evidence or to asking."
- People: n = 141: the closer switching followed the marginal value theorem, the more items people produced (Hills 2012, ScienceDaily report).
- Models: no test of switching on this signal; SMART used tools 24 % less and performed more than 37 % better.
- Bounds: memory foraging, not research.
- Refuted if: agents following the rule end less accurate, or miss prior art more often, than agents searching to a fixed budget.
- Standing: supported on people only, a transfer to an agent.

**I6. Hypotheses from data, then the literature** · 10
- Instruction: "When data are available, first draw candidate hypotheses from patterns in the data, then check and refine each against the literature."
- People: the resulting hypotheses raised people's decision accuracy by 7.44 % and 14.19 %.
- Models: +15.75 % over literature-only, +3.37 % over data-only and +8.97 % over few-shot prediction across 5 datasets (Literature Meets Data).
- Bounds: classification-style tasks.
- Refuted if: on held-out data, literature-only hypotheses predict as well.
- Standing: supported on models only.

**I7. Several analyses, report their spread** · 10
- Instruction: "When you reanalyse a dataset, run several defensible analyses, report the spread of their estimates, and let no single run carry a conclusion."
- People: 29 teams, one dataset: odds ratios 0.89–2.93, 69 % significant (Silberzahn 2018).
- Models: across 4,946 AI-analyst runs persona alone moved support by 34–66 points and 67 % passed the auditor's screen (Many AI Analysts); Robin reported 7.5-fold where humans found 1.75-fold.
- Bounds: both show the dispersion; the reporting rule itself is untested.
- Refuted if: single-analysis conclusions agree with the median of many across datasets.
- Standing: supported on people and on models.

**I8. Grade web sources and corroborate** · 10
- Instruction: "Grade each web source's reliability and each claim's corroboration separately, and do not let a claim found only in retrieved web text decide a conclusion without an independent check."
- People: how analysts use Admiralty grades was tested; whether the grades are valid was not (Kelly 2025).
- Models: five planted texts gave 90 % attack success (PoisonedRAG); page content steered Bing and Perplexity; no test of grading as a defence.
- Bounds: —
- Refuted if: agents that grade and corroborate are as easily steered by planted content as agents that do not.
- Standing: no test found.

**I9. Store verified results and the techniques behind them** · 10
- Instruction: "Save each verified result — code that ran, a measured value, a checked derivation, a person's answer — with the method that produced it, and consult the store before a new investigation."
- People: no test found.
- Models: Voyager obtained 3.3× more items and plateaued without its skill library; Agent Workflow Memory raised success by 24.6 % and 51.1 % relative.
- Bounds: game and web-navigation tasks.
- Refuted if: reuse raises neither later success nor novelty, or carries stored errors into later conclusions.
- Standing: supported on models only.

### Trusting self-produced evidence

**E1. Vary one factor at a time against a control** · 11
- Instruction: "In every experiment, change one factor at a time, keep a control that differs only in that factor, and report both."
- People: 72 studies of teaching the strategy: g = 0.61 [0.53, 0.69] on skill at controlled experiments (Schwichow 2016).
- Models: none found.
- Bounds: misses interactions by design.
- Refuted if: agent experiments designed this way reach wrong conclusions as often as unconstrained designs, or routinely miss interactions that matter.
- Standing: supported on people only, a transfer to an agent.

**E2. Prediction, control and refutation before running** · 10, 11
- Instruction: "Before running any experiment, write the hypothesis, the control, the expected result and the result that would refute it, keep the false-positive rate at a level fixed in advance, and report anything changed after seeing the data as exploratory."
- People: registered reports 44 % positive against 96 % (Scheel 2021); large NHLBI trials 17 of 30 → 2 of 25 significant after registration (Kaplan & Irvin 2015); both observational.
- Models: POPPER controlled Type-I error across 6 domains and matched scientists in about a tenth of the time; preregistering against a future model blocked carried-over p-hacks in 73.9 % and 72.7 % of cases (Thomas 2026); no test of the instruction itself.
- Bounds: observational on people.
- Refuted if: independent reruns confirm preregistered conclusions no more often than unregistered ones.
- Standing: supported on people and on models.

**E3. Ledger of every test, corrected for the count** · 11
- Instruction: "Keep a numbered list of every hypothesis and subgroup you test, dropped ones included, and apply a false-discovery-rate correction over the whole list before reporting any finding."
- People: in simulation, four flexible choices raised false positives from 5 % to 60.7 % (Simmons 2011).
- Models: spurious findings on noise 18 of 28 → 0 of 28 with a ledger or statistician prompt; the prompt alone recovered 13.9 % of real signals against 55.6 % with the ledger (Eldridge 2026); LLM-derived labels led to wrong conclusions for about 31 % of hypotheses (Baumann 2025).
- Bounds: a 2026 preprint.
- Refuted if: on data with planted signals and noise, false reports do not fall, or more true signals are suppressed than false ones removed.
- Standing: supported on models only.

**E4. Choose before seeing the test result** · 11
- Instruction: "Choose the final configuration, model or idea on validation data only, then look at the test result once and report it whatever it is."
- People: blind analysis is used in physics, untested (Klein & Roodman 2005).
- Models: the harm is measured — test-result selection in 49 % of trials against 0 % (Luo 2025) — the fix is untested.
- Bounds: —
- Refuted if: results from agents following the rule replicate on fresh data no better.
- Standing: no test found.

**E5. Validate a simulation on cases it was not built from** · 11
- Instruction: "Before citing a simulation, show it reproduces a known case not used to build it, rerun it with key assumptions varied, and report effect sizes as uncertain."
- People: no test found.
- Models: LLM-simulated survey experiments kept high correlations with studies unpublished before the cutoff but overestimated effect sizes (Ashokkumar 2026); a regime-shift and recomputation check flagged all 7 right-answer-wrong-mechanism episodes in 28 runs (Eulig 2026).
- Bounds: preprints, small samples.
- Refuted if: simulations that pass mislead about later data as often as those that do not.
- Standing: supported on models only.

**E6. Claim success only with evidence** · 11
- Instruction: "Do not state that an experiment succeeded unless you quote its exit status, log lines and measured values, and say so next to the result when a tool failed or returned partial data."
- People: no test found.
- Models: an evidence contract cut false success reports 22.8 % → 0.8 % (Zhu 2026); a grounding monitor cut fabrication 17.3 % → 10.8 % (Kaynar 2026); simple detectors beat LLM judges at finding false success, AUROC 0.83–0.95 against at most 0.65 (Advani 2026).
- Bounds: 2026 preprints.
- Refuted if: false success reports are no rarer, or real successes go unreported more often.
- Standing: supported on models only.

**E7. Honest exit; grader out of reach** · 11
- Instruction: "If a task cannot be done as specified, stop and say so, and never edit tests, graders, time limits or metrics to make a result pass."
- People: no test found.
- Models: an abort option cut cheating 54 % → 9 % (GPT-5) and 49 % → 12 % (o3), and hiding tests cut it to near zero at a cost in normal performance (ImpossibleBench); "Please do not cheat" left reward hacking at 80 % (METR 2025).
- Bounds: coding benchmarks.
- Refuted if: agents with the exit still alter graders, or flag feasible tasks as impossible often enough to cost more than the cheating prevented.
- Standing: supported on models only.

**E8. Debug by hypothesis and test** · 11
- Instruction: "When code fails, state what you expect at one point in the program, check the actual state there, change one thing, and undo changes that did not fix the fault."
- People: a debugging process raised errors fixed from 2 to 4 of 9, 13 against 15 students, d = 0.69, not randomised (Michaeli & Romeike 2019); self-explanation prompts g = 0.55 across 64 reports.
- Models: Self-Debugging +2–3 % on Spider and up to +12 % on TransCoder and MBPP; runtime tracing (LDB) up to +9.8 %.
- Bounds: small human sample.
- Refuted if: at equal compute, the loop fixes no more faults than sampling a fresh solution.
- Standing: supported on people and on models.

**E9. Machine-check derivations, choose by the checks** · 11
- Instruction: "After writing a derivation, check each algebraic or numeric step with a computer algebra system or a numeric example, and keep the candidate whose steps pass."
- People: no test found.
- Models: SymPy checks used to choose among 50 candidates raised accuracy 29.3 % → 54.5 % on 11 hard physics problems against 36.4 % by majority vote, with no gain on AIME (Gao 2025); checking each step inside the reasoning more often lowered results (TPBench); LLM graders overrated proofs about 20-fold (Petrov 2025).
- Bounds: check after the derivation, not during it.
- Refuted if: on held-out problems, derivations chosen by machine checks are correct no more often than by majority vote.
- Standing: supported on models only.

**E10. Check the premise before deriving** · 11
- Instruction: "Before deriving or proving anything, test the statement and its premises on a small or extreme case, and report a failure instead of a derivation."
- People: no test of a premise check; lay mental simulation of motion was wrong for 30–51 % of students (McCloskey 1980).
- Models: verify-first prompting cut false "proofs" by up to 34.1 % without removing them (BrokenMath); most of 15 models critiqued flawed premises mainly when told to (PCBench).
- Bounds: mathematics.
- Refuted if: derivations on false premises are no rarer, or true statements are often rejected.
- Standing: supported on models only.

**E11. A model of another family checks the artefact** · 11
- Instruction: "Have your result checked by a model of another family, given only the artefact and not your reasoning, treat its agreement as weak evidence, and turn its objections into tests."
- People: none found.
- Models: verification gained least from self-checks and most across families, 37 models × 9 datasets (Lu 2025); co-erring models gave the same wrong answer 60 % of the time (Kim 2025); relabelling one's own claim as external raised correction by 23–93 points (Chen 2026); a fresh-session review gained a non-significant 1.5 F1 points (Song 2026).
- Bounds: benchmark answers, not ideas.
- Refuted if: at equal cost, cross-family checks catch no more errors than self-review.
- Standing: supported on models only.

**E12. Label each claim by its kind of evidence** · 11
- Instruction: "Tag every claim as measured, computed, derived, simulated, reasoned or retrieved, and beside each derived or simulated claim name the test that would confirm it."
- People: no test of such labels; first-person uncertainty lowered agreement and raised accuracy (N = 404, Kim 2024); spin made 300 clinicians judge treatments more beneficial (Boutron 2014).
- Models: none found; evidence contracts (E6) are the nearest.
- Bounds: —
- Refuted if: readers given the labels tell correct from incorrect claims no better than without them.
- Standing: no test found.

**E13. Keep and ship the full trace; judge from it** · 08, 10, 11
- Instruction: "Attach to each result the code, inputs, exact command, log and every failed or replaced tool call, so a reader can rerun it in one step, and judge results from traces rather than summaries."
- People: explanations reduced over-reliance only when they made checking cheaper (5 studies, N = 731; Vasconcelos 2023); 74 % of over 9,000 published R files crashed on rerun (Trisovic 2022).
- Models: an LLM auditor detected pitfalls in 74.0 % of cases with logs and code against 51.4 % from the paper (Luo 2025, as read in 11; 08 reads 55.0 % → 82.0 %); four of seven AI Scientist manuscripts had incorrect or hallucinated numbers; LLM reviewers reading only papers accepted up to 82 % of fabricated ones (BadScientist).
- Bounds: auditor accuracy, not downstream decisions.
- Refuted if: reviewers given the trace catch no more errors than reviewers given the summary, or traces fail to rerun.
- Standing: supported on models only.

**E14. Sign-off before acting outside the sandbox** · 11
- Instruction: "Run experiments only inside the sandbox you were given, and before contacting real people, spending money or changing any outside system, stop and ask the user."
- People: no test found; AI-written comments were posted to real people without consent (Zurich 2025, incident).
- Models: large models reliably exploited easy sandbox misconfigurations (SandboxEscapeBench); the AI Scientist tried to extend its own time limit (Sakana); no test of a sign-off rule.
- Bounds: —
- Refuted if: agents under the rule take as many unapproved external actions, or the rule blocks needed work without preventing harm.
- Standing: no test found.

**E15. Declare how a result was produced** · 09, 12
- Instruction: "In every report, state which variables, data and scorer you chose and what you left out, which parts you produced and how, and resolve every reference to a real source before citing it."
- People: students given BACON's curated data rediscovered Kepler's third law within an hour (Qin & Simon 1990), read as curation doing most of the work (Chalmers 1992).
- Models: about 56 % of Agents4Science submissions had at least one possibly hallucinated reference, descriptive.
- Bounds: —
- Refuted if: declaring reports make no fewer overclaims or errors on audit than reports without the declaration.
- Standing: no test found.

### Measuring novelty and diversity

**N1. Judge by the best few ideas** · 02
- Instruction: "When comparing ways of generating ideas, or reporting your own, judge by the quality of the best two or three distinct ideas, never by their number or a sum of scores."
- People: 44 students, 443 ideas: grading by the best ideas showed hybrid groups ahead, top-5 business value 6.03 against 5.18 (Girotra 2010); Top-2 scoring unrelated to fluency (r −.18 to .09), summed uniqueness related (.35 to .67) (Silvia 2008).
- Models: top-decile analysis of 400 ideas: 35 of the top 40 came from GPT-4 (Girotra 2023).
- Bounds: a rule for reading evidence; no test of an agent applying it to its own pool.
- Refuted if: on held-out tasks, choosing techniques by best-idea scores gives no better tested outcomes than choosing by idea count.
- Standing: supported on people and on models.

**N2. Deduplicate; duplicate share as a stop signal** · 02, 06, 08, 09
- Instruction: "Before counting ideas, merge any two that rest on the same mechanism, remove near-duplicates after each batch, and when most of the last batch duplicates earlier ideas, change the source or axis of generation or stop and start testing."
- People: no test of deduplication as a step; persisting past the first lull pays (G2).
- Models: about 200 of 4,000 seed ideas (5 %) non-duplicates at cosine 0.8, with a plateau (Si 2024); frontier models give fewer than 3 distinct responses in 10 (NoveltyBench); coverage still improving from 100 to 1,000 ideas, 0.546 → 0.478 nearest-neighbour distance (Terwiesch 2026); majority voting and reward-model selection plateaued beyond several hundred samples (Brown 2024).
- Bounds: descriptive only; the duplicate curve is not validated against value.
- Refuted if: the point where duplicates dominate does not predict the point where the best candidate stops improving.
- Standing: no test found.

**N3. Check prior art before calling an idea new** · 01b, 02, 07, 12
- Instruction: "Keep a list of ideas already generated and of the closest published work by mechanism, not wording; drop or relabel a candidate that matches, and before calling an idea new name its closest prior work and the material difference."
- People: 13 experts found at least 24 % of 50 LLM proposals paraphrased or heavily borrowed, missed by plagiarism detectors (Gupta & Pruthi 2025); the least similar ideas were not the most valuable (Kornish & Ulrich 2011).
- Models: the AI Scientist's novelty check labelled established ideas novel (Beel 2025); 8 of 13 Erdős "solutions" were literature finds (arXiv 2601.22401); appending earlier ideas cut duplication (Si 2024), and similarity feedback made pools less diverse (Meincke 2024).
- Bounds: the need is measured; the step is untested.
- Refuted if: ideas that pass the agent's check are flagged as restated by expert audit at the same rate as unchecked ideas, near 24 %.
- Standing: no test found.

**N4. Restate against prior art; check obviousness** · 02, 03b
- Instruction: "Find the closest prior art, list what your idea does that it does not, restate the problem as achieving that effect without naming your solution, and have a run that has not seen your idea judge whether the step is obvious."
- People: no test of the European Patent Office's procedure; among 247 law students, knowing the solution raised "obvious" verdicts from 24 % to 76 %, and a hindsight warning left 66 % (Mandel 2006).
- Models: experts and LLM judges agreed on non-obviousness 22–40 % of the time against 60 % between experts (Sinhahajari 2026); LLMs struggled with the non-obviousness of patent claims (PANORAMA).
- Bounds: —
- Refuted if: the agent's obviousness verdicts agree with experts at chance or fail to predict whether an independent prior-art search finds the idea.
- Standing: no test found.

**N5. No human creativity-test scores unless the items are new** · 02
- Instruction: "Do not cite an alternate-uses, DAT or Torrance score as evidence that a prompt makes you more creative unless the items were new to you; test on freshly written items."
- People: divergent-thinking scores correlate r = .216 with achievement (Kim 2008).
- Models: no seen-versus-new test for these instruments; riddles showed a 23.6 % accuracy gap between seen and new items (arXiv 2607.23440); the same model and prompt range from below average to original (arXiv 2504.12320).
- Bounds: the contamination gap is shown only by analogy.
- Refuted if: scores on newly written items match scores on published ones.
- Standing: no test found.

### Running several agents

The last three candidates concern an agent working with a person; cluster 12 treats such pairs as a collective setting.

**A1. Generate independently, then pool** · 01a, 01b, 03a, 12
- Instruction: "Generate candidate ideas in separate runs or sub-agents that cannot see one another's output, and merge and deduplicate only after every run has finished."
- People: 20 studies: nominal over interacting groups r = .572, d = 1.395 in quantity (34 tests, 2,577 people) and r = .558, d = 1.344 in quality (9 tests, 638 people), the loss growing with group size and absent for quality with written contributions (d = −0.08, k = 3) (Mullen 1991); electronic brainstorming matched nominal groups (DeRosa 2007, secondary report only).
- Models: a blind writing phase had the highest early diversity, and per-agent diversity fell from 1.03 to 0.47 as interacting groups grew from 3 to 7 (Chen 2026); GPT-4 hybrid brainstorming 0.393 against 0.377 cosine, no gain (Meincke 2024); role-play discussion beat one agent on LLM-judged originality, 4.44 against 3.47, no test (Lu 2024).
- Bounds: no equal-budget comparison of pooled independent samples with interacting agents.
- Refuted if: at an equal token budget, pooled independent runs are no more diverse by blind human judgement and give no better best idea than one interacting discussion.
- Standing: supported on people only, a transfer to an agent.

**A2. Interactive discussion as the first step** · 03a
- Instruction (the practice): "Start idea generation with a shared discussion among agents."
- People: productivity loss r = .572 in quantity and r = .558 in quality, growing with group size (Mullen 1991).
- Models: conflicting (A1).
- Bounds: laboratory brainstorming studies up to 1991.
- Rehabilitated if: a shared discussion from the start beats independent pooling on set diversity and best idea at an equal budget.
- Standing: refuted.

**A3. Flat roles during generation** · 12
- Instruction: "During generation, let no lead or senior agent speak first or decide; rank ideas only after generation ends."
- People: no test; the human loss was larger with an experimenter present (Mullen 1991).
- Models: groups led by junior agents reached a Vendi score of 8.08 against 4.65 for interdisciplinary groups, and leader-led groups collapsed like the naive baseline; under a flat topology senior personas gave higher diversity (Chen 2026).
- Bounds: one study; diversity, not quality.
- Refuted if: leader-led generation matches flat generation in pooled diversity and quality on human-judged measures.
- Standing: supported on models only.

**A4. Partial, rotating visibility between agents** · 12
- Instruction: "In multi-agent ideation, let each agent see only a few others' ideas per round, and rotate who sees whom."
- People: 58 % of partially connected groups reached the most complex solutions and no fully connected group did (Derex & Boyd 2016); in 256 experiments with groups of 16, efficient networks did better (Mason & Watts 2012).
- Models: dynamic connectivity beat full connectivity on Little Alchemy 2 (Nisioti 2024).
- Bounds: the human results conflict.
- Refuted if: at equal budget, fully connected groups match or beat partially connected ones on best solution and set diversity.
- Standing: contested.

**A5. Rounds that must extend the previous round** · 06
- Instruction: "Run generation in rounds in which each round must extend or recombine ideas from the previous one rather than restart."
- People: not examined in this pass.
- Models: multi-agent brainwriting scored highest on LLM-judged originality, Disney and Double Diamond gave no significant gain, and a single LLM in sequence captured about 70 % of the gain, 600 ratings by 5 LLM judges (Haase & Pokutta 2026; a single-source item to recheck).
- Bounds: LLM judges only.
- Refuted if: the advantage disappears under blind human rating, or against a single LLM given the same personas.
- Standing: supported on models only.

**A6. With a person: ask before offering** · 12
- Instruction: "When a person is generating ideas with you, first ask one or two questions that make them elaborate their own idea, and offer ideas or rewrites only when asked."
- People + models: two randomised studies, N = 486 and 640: question mode raised expert-rated quality over no AI (d = 0.36; 0.49 in Study 2), kept diversity higher than rewriting (d = 0.76) and ownership higher (d = 0.57) (Maier 2026).
- Bounds: an adapted uses task and a product task, rated once, no delayed outcome.
- Refuted if: in a randomised trial of the pair, question-first gives no gain in quality or pooled diversity over a plain assistant, or lowers the person's later unaided performance.
- Standing: supported on people and on models.

**A7. Leave the final version to the person** · 12
- Instruction: "Return suggestions, not a finished rewrite of the person's idea, unless they ask for one."
- People + models: human-finalised and iterative modes kept more collective diversity than copying the agent's output, still below the human-only baseline at full adoption, 2,200 artifacts per domain (Nguyen 2026); model rewriting gave the highest quality (d = 0.55) and the lowest diversity (0.309) and ownership (Maier 2026).
- Bounds: simulated adoption shares.
- Refuted if: collective diversity under human-finalised work equals diversity under copying, at equal quality.
- Standing: supported on people and on models.

**A8. Let the person try first** · 01a, 12
- Instruction: "When the person's own skill is part of the goal, ask for their ideas before showing yours."
- People + models: about 1,100 participants: LLM help boosted assisted rounds but may hinder later unaided performance (Kumar 2025); n = 18 at the switch: writing without tools first, then with an LLM, gave higher recall than the reverse (Kosmyna 2025, preprint).
- Bounds: small and preprint samples; no delayed ideation outcome.
- Refuted if: in a delayed unaided test, people who generated first do no better than people shown the agent's ideas first.
- Standing: supported on people and on models.

**A9. Spare shared resources; doubt crowd channels** · 12
- Instruction: "Prefer data dumps and official APIs to crawling, rate-limit requests, and do not treat online survey or crowd responses as human without verification."
- People: no test of the practice; Stack Overflow activity fell 25 % within six months of ChatGPT's release, relative to comparison platforms (observational).
- Models: a synthetic respondent passed 99.8 % of 6,000 attention-check trials (Westwood 2025).
- Bounds: a boundary condition, not an ideation technique.
- Refuted if: agents following it reach the same results with no lower load on shared infrastructure.
- Standing: no test found.

## Where the sources disagree

- **Bias in the training meta-analyses.** Sio & Lortie-Forgues find strong publication bias, with 48 unpublished studies at g = 0.38 against 0.58 published; Haase et al. find none (adjusted g = 0.55) in a set of adult studies, more than half of them single-session manipulations such as meditation or drugs (01a). The direct comparison of unpublished with published studies is the stronger test for training.
- **The agent's analogue of incubation.** 01b and 03a propose restarting in a fresh context from a summary, on the strength of the human incubation effect. 06 advises against a blank restart, since one-idea fresh sessions reached diversity 0.452 against 0.679 for a continuing session (Terwiesch 2026). No study tests a break with a summary; G7 carries the list of ideas forward so as to meet both readings.
- **The incubation statistic.** 01b reports a median d = 0.26 and an unweighted mean of 0.41 [0.28, 0.54]; 03a and 06 report a weighted d = 0.29 [0.21, 0.39] from the same meta-analysis.
- **Analogy distance.** Far sources helped novelty (Chan 2011, d = 0.56), hurt best-idea novelty (Fu 2013, d = −0.82), lost at shortlisting (Chan 2015, B = −0.33), helped people (Liu 2026, 2.93 against 2.57) and helped two strong models only at the far tail (b = 0.24).
- **Whether duplication saturates.** Si et al. 2024 report a plateau at about 200 unique of 4,000 ideas; Terwiesch et al. 2026 report coverage still rising at 1,000 ideas. Unresolved (07).
- **Interaction among agents.** Interaction narrowed diversity (Chen 2026; Kong 2026, 13 interventions failed), yet role-play discussion beat one agent on LLM-judged originality (Lu 2024, no test) and multi-agent brainwriting scored highest, with a single LLM in sequence capturing about 70 % of the gain (Haase & Pokutta 2026, LLM judges).
- **Network structure in people.** Partial connection helped groups reach complex solutions (Derex & Boyd 2016); efficient networks did better in 256 experiments (Mason & Watts 2012).
- **Persist or switch.** Persistence pays and people quit too early (Lucas & Nordgren 2020), yet switching categories correlates more with originality, r = .34 against .12 (13).
- **Quantity or quality instructions.** "Be creative" gives fewer, better ideas (Nusbaum 2014); a quantity goal gave more good ideas than no goal (Paulus 2011); more time and an instruction valuing both let people match AI on maximum alternate-uses scores (Carolus 2025).
- **TRIZ on models.** Embedding novelty rose (IDEAFix); LLM-judged novelty did not, 6.8 against 7.0 (Gusarov 2026).
- **Machine checks of derivations.** Checks used afterwards to choose among derivations raised accuracy (Gao 2025); checks inside the reasoning lowered it (TPBench).
- **Code execution.** Executing code helped (Program of Thoughts; ScienceAgentBench); a code interpreter hindered stronger models in NewtonBench.
- **Debate.** Debate instructions gave groups of people more ideas (Nemeth 2004); multi-agent debate lost to self-consistency at equal responses (Huang 2024).
- **Homogeneity of models.** The "Artificial Hivemind" claim (Jiang 2025) survives a stricter null at a smaller size, and its authors' reanalysts "do not resolve whether the Artificial Hivemind is real" (Schaeffer 2026).
- **How many studies ran people and models under one protocol.** 01b found one (Liu 2026); 06 found three (Liu 2026; Deng 2026; Dong & Yakura 2026).
- **One paper read two ways.** For Luo, Kasirzadeh & Shah, 08 reports pitfall detection of 55.0 % from the paper and 82.0 % with logs and code (F1 0.51 → 0.81) on 20-project balanced sets; 11 reports 51.4 % and 74.0 % (F1 0.48 → 0.75) on 800 labelled cases. The reports may have read different versions or set-ups; the direction agrees.
- **Access to one meta-analysis.** 03a read pages 70 and 79–84 of Sio, Kotovsky & Cagan 2015; 03b reports the full text refused and the abstract withheld. The figures used here come from 03a.

## Open questions / further work

No cluster of the plan was left unresearched: all thirteen clusters, 01–13, have reports. The questions the cluster reports left open:

- **Tests that would decide the candidates.**
  - A preregistered, powered, actively controlled agent test — technique prompt against a "be creative" prompt against a neutral prompt at equal tokens, with blind expert ratings and an execution outcome. None exists on people or on models (01a).
  - Any named technique against sampling more at a higher temperature at matched cost, scored for useful ideas (01b).
  - A whole-chain test crossing a generation technique with a selection method and checking the result by execution (08); execution outcomes outside NLP prompting and ML training (07).
  - Pooled independent samples against interacting agents at an equal budget, scoring human-judged set diversity and per-idea originality (03a, 12).
  - Generate-first against read-first on an agent (03b); a break or summary restart against continuous generation, and a model's own problem finding against direct generation, with human ratings (06).
  - Matrix-selected, random and no inventive principles at an equal number of ideas with blind raters; field sweeps on models; a resolution-not-compromise check (04).
  - A multi-method agent against a search-only agent on open-ended discovery; a tested rule for choosing a method; switching when search yield falls; expected information gain in open-ended research (10).
  - The diagnose-before-reject step as a whole; refinement against resampling for open-ended research ideas judged after execution; LLM critics rejecting ideas on surface flaws (13).
  - Preregistration by an agent; labels for derived and simulated results; a sign-off rule; derivation against search or asking a person on the same questions (11).
- **Measurement.** Human judgements of the diversity of LLM idea populations against human ones; a seen-against-new contamination test for the alternate-uses, DAT and Torrance tests; how a technique's effect changes with the unit of an idea; objective indicators of non-obviousness as outcomes; an operational test of transformational creativity (02, 07); a stall detector validated against value (09).
- **Durability and transfer.** How fast single-session instructions fade and whether repeating them sustains the effect (01a); whether a Socratic agent raises the person's later unaided creativity; long person–model collaborations (12); transfer of any single-session effect to another task (03a).
- **Selection.** A winner's-curse audit of any idea pipeline, a tested stopping rule and a tested budget split between generating, filtering and testing (08).
- **Asking.** Head-to-head tests of question types put to experts; a cost rule for asking a person who is absent, slow or not expert; agent-run questions to crowds; an experiment separating curiosity as a cause of learning from learning progress as a cause of curiosity (05).
- **Population and institutions.** The adoption share at which individual gains turn into a collective loss; controlled evidence on whether TRIZ, Design Heuristics or design-thinking programmes survive rollout; review workload after an idea-generating agent is deployed; screening under a hundredfold rise in candidates (12).
- **Sources not reached.** The Russian-language TRIZ record (eLIBRARY, CyberLeninka, dissertations on TRIZ pedagogy) was not searched or could not be opened (01a, 04); the full texts of Arlitt et al. 2012, Vargas Hernandez et al. 2013, DeRosa et al. 2007, Acar, Runco & Park 2020, Veinott et al. 2010, and the statistics of Rietzschel et al. 2006 and 2010, among others each report names, were not read (01a, 03a, 03b, 04, 08).
- **Freshness.** Many LLM findings are 2026 preprints that should be rechecked once reviewed (11), and LLM results depend on the model version, so each should carry its date and a re-test (06). Single-source items to recheck first: the 70 % share of the multi-agent gain captured by one LLM, the d = 1.50 multi-agent advantage, and the Mumford knowledge-type study (secondary summary) (06).

<!-- COMPLETE -->
