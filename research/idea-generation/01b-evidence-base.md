# Strength of the evidence base — questions 11–19

Outline:

1. Scope and labels
2. Consolidated finding
3. Q11 — Why divergent-thinking tasks remain the standard outcome
4. Q12 — Cost per useful idea, and harms
5. Q13 — Often-cited findings and their last independent check
6. Q14 — Evidence from developers, and what independent evaluation changed
7. Q15 — Methods the training literature rarely uses
8. Q16 — Which criterion should serve as "the test behind" a technique
9. Q17 — Separable techniques or packages
10. Q18 — The question map as a case of idea generation
11. Q19 — A common protocol for people and models
12. Test register
13. Open questions / further work
14. Sources
15. Candidate techniques

## 1. Scope and labels

This report covers questions 11–19 of the cluster "Strength of the evidence base" in the question map `idea-generation-methods-questions.md`. Questions 1–10 of the same cluster are covered in a separate report. Research date: 2026-12-12. All searches were in English. The Russian-language TRIZ literature belongs to the cluster "Systematic invention and its contested record" and was not searched here.

Labels used throughout:

- **[People]**: a test on people.
- **[LM]**: a test on language models.
- **[Obs]**: observational or correlational data, with no manipulation.
- **[Developer]**: evidence produced by the method's developers, certifiers, consultants or vendors.

"Unverified" marks a claim that this run saw only in a search excerpt, because the page itself could not be opened.

## 2. Consolidated finding

The evidence behind idea-generation techniques is thinnest exactly where an agent needs it: outcomes beyond divergent-thinking scores, costs, independent replication, and transfer from people to models. Five findings carry the cluster.

1. **The field's default outcome is cheap and narrow.** In a systematic review of 152 creativity-measurement studies, 52.58% used the process approach, mainly divergent-thinking tests, and 14.43% rated products ([Said-Metwaly et al. 2017](https://lirias.kuleuven.be/retrieve/c51d4e27-e7fb-4779-aa56-bbbb854b85bc)). Product rating by experts, called the "gold standard", is "expensive and time-consuming". Research on language-model creativity took over the same human tests (AUT, RAT, TTCT), and those tests carry a training-data contamination risk ([Qiu & Hu 2025](https://arxiv.org/html/2510.12110)).
2. **Rated novelty does not survive harder criteria.**
   - LLM research ideas were rated more novel than expert ideas before execution (p < 0.05). After roughly 103 hours of execution per idea, their scores fell by 1.05–1.98 points on a 1–10 scale, while the human ideas' scores changed by −0.63 to +0.08 ([Si, Hashimoto & Yang 2025](https://arxiv.org/html/2506.20803)).
   - LLM judges preferred model-generated research questions in 52–82% of comparisons. Two experts preferred the questions that authors actually pursued in 56–78% ([Sinhahajari et al. 2026](https://arxiv.org/html/2606.12071)).
   - Experts judged 24% of 50 LLM research proposals to be paraphrased from, or heavily borrowed from, existing work ([Gupta & Pruthi 2025](https://aclanthology.org/2025.acl-long.1249/)).
   - No technique this cluster touches has an execution outcome from a controlled comparison.
3. **Several canonical figures rest on no checkable record.**
   - Osborn's claim that groups produce twice as many ideas was contradicted by meta-analysis ([Mullen, Johnson & Salas 1991](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf)).
   - Altshuller's patent corpus is given as 40,000, 200,000, 400,000 or 1.5 million patents. A team that rebuilt the contradiction matrix found that missing data on its make-up made a comparison impossible ([Mann & DeWulf 2003](https://www.osaka-gu.ac.jp/php/nakagawa/TRIZ/eTRIZ/epapers/e2003Papers/eMannDeWulf0303/eMannMatrix030316.html)).
   - The Samsung savings figures trace back to TRIZ consultants.
   - Of the newer claims, the published evidence for LLM homogeneity ("Artificial Hivemind") is disputed ([Schaeffer et al. 2026](https://arxiv.org/abs/2609.33936)). The LLM advantage on the Alternate Uses Task held for mean scores. For maximum scores it disappeared once people got 2 minutes per object and an instruction that valued quantity as well as quality ([Carolus, Koch & Feng 2025](https://www.nature.com/articles/s41598-025-05745-z)).
4. **Most evidence for packaged methods comes from their developers.** This holds for card decks, TRIZ consulting outcomes and AI-scientist systems. The independent evaluations found are weaker in their verdicts:
   - 42% of the AI Scientist's experiments failed on coding errors ([Beel, Kan & Baumgart 2025](https://arxiv.org/abs/2502.14297)).
   - Some research-agent frameworks score below the models they are built on ([Chen et al. 2026](https://arxiv.org/abs/2608.29696)).
5. **Only one study found ran the same intervention on people and on models under one protocol** ([Liu et al. 2026](https://arxiv.org/html/2603.19087v2)). Mapping a distant source domain onto a product raised human originality to 2.93 against 2.57 in the control condition (1–5 scale), but gave no average gain across seven LLMs. A transfer from people to models therefore needs a test of its own; arguing by analogy is not enough.

## 3. Q11 — Why divergent-thinking tasks remain the standard outcome

**Finding.** Two causes have support: scoring cost and the habit of the field. Divergent-thinking (DT) tests are cheaper to score, and their scoring can be automated. Product rating needs experts, costs more, and yields scores that compare only within one sample. No source found in this pass measures the stake of test publishers or gifted-education programmes, so that explanation remains a hypothesis with no evidence for or against it. The choice of outcome matters, because it decides verdicts: whether a model "beats people" depends on the details of the DT protocol.

Evidence:

- **Prevalence [Obs].** [Said-Metwaly, Kyndt & Van den Noortgate (2017)](https://lirias.kuleuven.be/retrieve/c51d4e27-e7fb-4779-aa56-bbbb854b85bc) screened 2,064 papers up to December 2016 and included 152. The approaches they used:

  | Approach | Share of the 152 studies |
  |--|--|
  | Process (mainly DT tests) | 52.58% |
  | Person | 28.87% |
  | Product | 14.43% |
  | Press | 4.12% |

  The authors write that "divergent thinking tests have been most widely used for measuring creative processes".
- **Cost of the alternative.** The Consensual Assessment Technique is the product-based "gold standard", with reported inter-rater reliabilities of .72–.96. The same review says that "gathering appropriate experts to evaluate creative products may be both expensive and time-consuming". CAT scores are comparable only within the sample being judged, so no agreed norms can be built ([Said-Metwaly et al. 2017](https://lirias.kuleuven.be/retrieve/c51d4e27-e7fb-4779-aa56-bbbb854b85bc)).
- **The outcome persists despite known weaknesses.** In the same review:
  - Originality and fluency scores correlate .79–.86, which raises doubt about whether originality measures anything beyond fluency.
  - DT tests cover only ideation, one of four phases of the creative process (problem analysis, ideation, evaluation, implementation).
  - Evidence on predictive validity for real achievement is mixed.
- **It shapes what counts as creativity in people.** A review of embodied-creativity research notes that these studies equate creativity with AUT or RAT scores, and calls such methods "simply not sufficient" for studying the development of creative skill ([Malinin 2019, Frontiers in Psychology](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.02372/full)).
- **It shapes what counts as creativity in models [LM].**
  - Psychological tests applied to LLMs include the AUT, the RAT and the TTCT. Because "these creativity tests are widely available, they risk training data contamination". GPT-3 "could produce responses that directly replicated content from psychological journals and test manuals" (Stevenson et al. 2022, as cited by [Qiu & Hu 2025](https://arxiv.org/html/2510.12110)).
  - The same authors argue, as their own claim rather than a cited finding, that tests designed for people lack empirical validation for machines.
- **The verdict depends on the protocol [People + LM].** [Carolus, Koch & Feng (2025)](https://www.nature.com/articles/s41598-025-05745-z) ran an independent replication of Koivisto & Grassini (2023).
  - Design: 100 people (50 per approach) and 93 chatbot sessions (ChatGPT 3.5 and 4, CopyAI, Bard). Two approaches were compared. The original gave 30 s per object with a quality-only instruction. The modified version gave 2 min per object and said that quality and quantity both matter. Scoring combined automated semantic distance (SemDis) with human raters.
  - Result for mean scores: AI was higher under both approaches.
  - Result for maximum scores: AI was higher only under the original approach. Under the modified one, people's maxima rose and no significant difference remained (best human vs best AI semantic distance 1.11 vs 1.20; best subjective rating 5 vs 5).
  - Bounds: there was no preregistration, and the study used a single task family.

**Implication for the table.** Each row should state the outcome type behind its evidence (DT score, rated product, executed outcome) and should not merge them. "Creativity" in LLM benchmarks is mostly a DT construct with a contamination risk.

## 4. Q12 — Cost per useful idea, and harms

**Finding.**

- Few studies count costs. Two of those found price raw ideas or papers: [Girotra et al. 2023](https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf) and [Beel et al. 2025](https://arxiv.org/abs/2502.14297). One reports a pipeline yield, but without a control group: [Abramov et al. 2019](https://link.springer.com/chapter/10.1007/978-3-030-32497-1_4).
- No study was found that measures the cost per *useful* idea of a named technique against sampling more at a higher temperature with the same number of tokens. That comparison is **no test found**.
- Harms are documented one at a time: fixation, incoherence, lower feasibility, plagiarised "novelty" and hallucinated results.

**Costs:**

| Study | Cost or yield reported | Bounds |
|--|--|--|
| [Girotra, Meincke, Terwiesch & Ulrich 2023](https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf) [People vs LM] | One person working with GPT-4 produced about 800 ideas per hour, against about 20 per hour for a person alone. At USD 500 per hour of human time this is about USD 0.63 per idea vs about USD 25. The API fee was about USD 20 per 800 ideas, and the authors put the gain at "about 40 times more productive". | Cost per *raw* idea, not per useful idea. One task: products under USD 50 for college students. |
| Same study, quality | Purchase intent from about 20 mTurk raters per idea: 200 student ideas 0.404, 100 GPT-4 ideas 0.468, 100 GPT-4 ideas with examples 0.493 (humans vs GPT p < 0.001; the two GPT conditions p = 0.11). 35 of the 40 top-decile ideas (87.5%) came from GPT-4. | Purchase intent stands in for value; the authors cite Kornish & Ulrich (2014) for it as the best single predictor. |
| [Beel, Kan & Baumgart 2025](https://arxiv.org/abs/2502.14297) [LM, independent] | The AI Scientist produced a full paper for USD 6–15, with about 3.5 hours of human involvement. 42% of experiments failed on coding errors, and some manuscripts contained hallucinated numbers. | One research domain (information retrieval). |
| [Si, Hashimoto & Yang 2025](https://arxiv.org/html/2506.20803) [People executing LM and human ideas] | Executing one idea took 112.6 hours on average for human ideas and 93.7 hours for AI ideas. Executors were paid USD 20 per hour plus a USD 600 completion bonus. | Ideas restricted to prompting research that could be executed within three months. |
| [Abramov, Medvedev & Rychagov 2019](https://link.springer.com/chapter/10.1007/978-3-030-32497-1_4) [People, Developer] | 138 TRIZ consulting projects (1994–2018) delivered 1,125 feasible solutions; 192 were selected for development; 70 could be traced; 32 reached launched products (23.2% of projects). | The authors ran the projects themselves. There was no control group; the baseline was a published industry figure (Stevens & Burley 1997). |
| [Vargas Hernandez, Schmidt & Okudan Kremer 2012](https://peer.asee.org/experimental-assessment-of-triz-effectiveness-in-idea-generation.pdf) [People] | TRIZ raised novelty and variety but *reduced* the number of ideas, against control groups. | Engineering students at three universities; sample sizes not read in this pass. |

The creativity-training meta-analysis by [Scott, Leritz & Mumford (2004)](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf) coded training length as a moderator: days in the course β = .26, minutes in the course β = −.39. It reports no cost per useful idea.

**Harms:**

- **Fixation [People].** [Wadinambiarachchi et al. (2024, CHI)](https://arxiv.org/abs/2403.11164) ran a between-participants experiment with N = 60 on a visual ideation task. Compared with a baseline, support from an AI image generator led to higher fixation on an initial example and to fewer ideas, with less variety and lower originality. Bounds: novices, one task.
- **Incoherence from temperature [LM].** In a narrative-generation task, temperature "is weakly correlated with novelty, and unsurprisingly, moderately correlated with incoherence", with no relation to cohesion or typicality ([Peeperkorn et al. 2024](https://arxiv.org/abs/2405.00492)). Raising temperature therefore buys little novelty and costs coherence.
- **Lower feasibility [People + LM].**
  - Across ideas from people and from seven LLMs, rated originality correlated r = −0.74 with feasibility ([Liu et al. 2026](https://arxiv.org/html/2603.19087v2)).
  - LLM research ideas were "judged slightly weaker on feasibility" than expert ideas ([Si, Yang & Hashimoto 2024](https://arxiv.org/abs/2409.04109)).
- **Imported prior work presented as new [LM].**
  - Experts judged 24% of 50 LLM research proposals to be paraphrased or heavily borrowed, and automated plagiarism detectors were "inadequate" at catching them ([Gupta & Pruthi 2025](https://aclanthology.org/2025.acl-long.1249/)).
  - The AI Scientist's novelty check labelled established ideas, such as micro-batching for SGD, as novel ([Beel et al. 2025](https://arxiv.org/abs/2502.14297)).
- **Overconfidence in rated novelty.** For models, the novelty mirage of LLM judges ([Sinhahajari et al. 2026](https://arxiv.org/html/2606.12071)) and the ideation–execution drop (Q16) are the measured form of this harm. For people, this pass found no direct test of overconfidence in one's own ideas' novelty.

**Implication for an agent.** The cost that matters is per idea that survives a check, not per idea generated. Generation is close to free: about USD 20 of API fees per 800 ideas in 2023. Checking is not: about 100 hours to execute a research idea, plus prior-art review. A technique that raises fluency mostly raises the checking bill.

## 5. Q13 — Often-cited findings and their last independent check

**Finding.**

- Osborn's claim was checked, and refuted, decades ago.
- Altshuller's corpus claim and the Samsung figure were never checked independently, and the record needed to check them is not public.
- Incubation holds as a pooled effect, but its best-known mechanism (mind wandering) failed conceptual replication.
- Positive-mood and "outside the box" effects have no independent preregistered replication in this pass.
- Of the LLM claims, "more novel than experts" reversed after execution, "homogenised output" is disputed on method, and "better than people on the AUT" holds for means but not for maxima.

| Claim | Origin | Last independent check found | Result |
|--|--|--|--|
| Brainstorming groups produce twice as many ideas as individuals | Osborn 1957, p. 229, as quoted by [Mullen et al. 1991](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf) | Meta-analysis, [Mullen, Johnson & Salas 1991](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf) [People] | Brainstorming groups are "significantly less productive than nominal groups, in terms of both quantity and quality". The loss grows with group size, with an experimenter present, and with spoken rather than written contributions. Unverified: a secondary account attributes to Sutton & Hargadon (1996) the observation that only the 1957 edition makes the claim; their article returned HTTP 403. |
| The 40 principles were distilled from a large patent corpus | Altshuller; size given as 40,000 and 200,000 ([Apte, IIT Bombay](https://www.ee.iitb.ac.in/~apte/CV_PRA_TRIZ_INTRO.htm)), and as "more than 400.000" patents, 1.5 million cumulatively ([Souchkov 2005](http://www.xtriz.com/publications/MadeWithTRIZ.pdf)) | None. [Mann & DeWulf 2003](https://www.osaka-gu.ac.jp/php/nakagawa/TRIZ/eTRIZ/epapers/e2003Papers/eMannDeWulf0303/eMannMatrix030316.html) rebuilt the matrix but wrote that "lack of data concerning the detailed make-up of the classical Matrix makes it impossible" to judge whether the new one is better | Not reproducible from public data. [Wikipedia's TRIZ article](https://en.wikipedia.org/wiki/TRIZ) tags the principles' statistical basis "[citation needed]". |
| Samsung's savings from TRIZ | €1.5 billion "officially stated" in 2004, with no citation, in a TRIZ consultant's overview ([Souchkov 2005](http://www.xtriz.com/publications/MadeWithTRIZ.pdf)); over USD 100 million from one DVD pick-up project (Forbes, cited by [Wikipedia](https://en.wikipedia.org/wiki/TRIZ)) | None. No Samsung primary document found. Unverified: a TRIZ Journal editors' note gives 120 billion won (USD 91.2 million); the page returned HTTP 500 | The figures disagree by an order of magnitude, and every one traced comes from TRIZ promoters or the press. |
| Incubation improves problem solving | Wallas 1926; meta-analysis by [Sio & Ormerod 2009](https://gwern.net/doc/psychology/writing/2009-sio.pdf) | The mind-wandering mechanism of Baird et al. 2012: conceptual replication by [Murray, Liang, Brosowsky & Seli 2021](https://www.attentionandlearninglab.com/papers/2021-murray.pdf) [People] | Pooled effect: 117 studies, 3,606 participants, median n = 25 per study; median d = 0.26; unweighted mean d = 0.41 (95% CI 0.28–0.54); divergent-thinking tasks benefited more. The mechanism: across 2 studies (N = 443), "no evidence" that mind wandering during incubation helps divergent thinking (exclusion criteria preregistered). |
| Positive mood raises creativity | Meta-analysis by [Baas, De Dreu & Nijstad 2008](https://eric.ed.gov/?id=EJ823734) | None found in this pass | 102 effect sizes: positive mood vs neutral r = 0.15; negative vs neutral r = −0.03. No bias-corrected reanalysis or registered replication found. |
| Sitting or walking "outside the box" raises creativity | Leung et al. 2012; the walking study had 102 students ([table in Malinin 2019](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.02372/full)) | None with a readable result. A 2024 thesis attempt at UPEI returned HTTP 403 | The review: such studies "typically suffer from small sample sizes and lack of replication". |
| LLM research ideas are more novel than experts' | [Si, Yang & Hashimoto 2024](https://arxiv.org/abs/2409.04109): over 100 NLP researchers, blind review, p < 0.05 | Execution by the same group ([Si et al. 2025](https://arxiv.org/html/2506.20803)); independent: [Gupta & Pruthi 2025](https://aclanthology.org/2025.acl-long.1249/), [Sinhahajari et al. 2026](https://arxiv.org/html/2606.12071) | After execution, AI ideas fell more on every metric (FDR-corrected p = 0.001–0.025). 24% of LLM proposals were borrowed. Experts preferred real author questions over generated ones. |
| LLMs produce homogeneous output | Jiang et al. 2025 ([NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/file/754d5a526a5ee5a47220664a0eb92751-Paper-Datasets_and_Benchmarks_Track.pdf)) | [Schaeffer et al. 2026](https://arxiv.org/abs/2609.33936) (v2, 6 Dec 2026) | Against a stricter null (same prompt, different ideas), 20–32% of pairs with different ideas already exceed the 0.8 similarity threshold, against 28–44% of same-prompt pairs. The original paper collected no human baseline, and simple prompting reduces measured homogeneity. "We do not resolve whether the Artificial Hivemind is real." |
| LLMs beat people on the AUT | Koivisto & Grassini 2023 | [Carolus, Koch & Feng 2025](https://www.nature.com/articles/s41598-025-05745-z) | Means: replicated. Maxima: no human–AI difference once people had 2 min per object and a quantity-and-quality instruction. |

## 6. Q14 — Evidence from developers, and what independent evaluation changed

**Finding.** For card-based methods, TRIZ outcome figures and packaged innovation programmes, nearly all the evidence comes from developers, certifiers or consultants. For AI-scientist systems, the independent evaluations found report failure rates and judging errors that the developers' accounts do not. No controlled test of a design-thinking programme was found.

- **Card decks, Design Heuristics included [Developer].** A summary of Roy & Warren's (2019) review of 155 card decks states that "almost all evidence on the value of these tools comes from the academics, designers or consultants who developed them", and that "more work needs to be done in evaluating these tools in independent, scientific trials" ([Open University design blog](https://www.open.ac.uk/blogs/design/155-card-based-design-tools/)). No independent controlled replication of the 77-card Design Heuristics deck was found in this pass. The samples of the developers' own trials belong to the cluster "Boundary conditions of techniques tested on people".
- **TRIZ.**
  - The largest outcome dataset found comes from consultants reporting on their own 138 projects, with no control group. Their claim of a "5–12×" or "at least ten times" more efficient innovation process rests on a historical benchmark, not on a concurrent comparison ([Abramov et al. 2019](https://link.springer.com/chapter/10.1007/978-3-030-32497-1_4)) [Developer].
  - The Samsung and patent-corpus figures also trace to promoters (Q13).
  - The academic controlled studies found are classroom experiments with engineering students. They show TRIZ raising novelty and variety while cutting the number of ideas ([Vargas Hernandez et al. 2012](https://peer.asee.org/experimental-assessment-of-triz-effectiveness-in-idea-generation.pdf)) [People].
- **Packaged innovation programmes.** Innovation Engineering is a programme with tiered certification; from about 2010 to 2013 it was a primary tool of the US NIST Manufacturing Extension Partnership. It "does not provide peer-reviewed sources or adequate data to substantiate its approach". An academic compilation of test-versus-control studies on the advice it teaches found "a mix of supporting and refuting evidence" ([Du, Miller, MacDonald & Gormley 2015](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/213FA29D4BD75506887B7433655BBF5B/S2053470115000050a.pdf/div-class-title-review-of-supporting-and-refuting-evidence-for-innovation-engineering-practices-div.pdf)).
- **Design thinking.** A systematic review finds the construct "plagued by polysemy and thus threatened by 'construct collapse'", with "substantial differences between promoters and critics" on its outcomes ([Micheli et al. 2019](https://wrap.warwick.ac.uk/id/eprint/110066/)). **No controlled test found.**
- **AI-scientist systems** — what independent evaluation changed:
  - Sakana framed its system as doing research autonomously. The independent evaluation by [Beel, Kan & Baumgart (2025)](https://arxiv.org/abs/2502.14297) found:
    - 42% of experiments failed on coding errors;
    - established concepts were labelled novel;
    - manuscripts had a median of five citations, only five of 34 from 2020 or later;
    - some manuscripts contained hallucinated numerical results.

    The authors liken the output to a rushed undergraduate paper. Bounds: one research domain.
  - An independent arena with 105 researchers and more than 6,000 double-blind pairwise judgements compared 14 LLMs and 5 research-agent architectures. "Some frameworks improve on their backbone models, while others offer little benefit or underperform them" ([Chen et al. 2026](https://arxiv.org/abs/2608.29696)).
  - In the "more novel than experts" line, the execution follow-up was run by the original group, which deserves credit for publishing a result against its own headline. The independent checks (Gupta & Pruthi; Sinhahajari et al.) both point the same way, against the pre-execution novelty claim.

## 7. Q15 — Methods the training literature rarely uses

**Finding.** Historical case analysis, in vivo observation, bibliometrics and ablation each exist, but they answer different questions from the controlled DT experiment the training literature is built on. Each has a documented weakness that keeps it out of the "does technique X work" literature:

- in vivo observation is slow and covers few sites;
- historical records lose the analogies that mattered;
- bibliometrics are correlational;
- agent ablations are usually scored by LLM judges.

The explanation of *why* they are rare is partly this run's inference from those weaknesses. No source was found that surveys the training literature's choice of methods.

- **In vivo observation [Obs, People].** Dunbar coded every analogy in 16 laboratory meetings, 4 in each of 4 molecular-biology labs, with two independent coders ([Dunbar, "How scientists think"](https://sites.cc.gatech.edu/classes/AY2013/cs7601_spring/papers/Dunbar.pdf)).
  - 99 analogies, a mean of 6.1 per meeting (range 2–14).
  - 40 were "within organism", 57 "other organism", and only 2 non-biological.
  - By goal: 45 to explain, 23 to formulate a hypothesis, 21 to design an experiment, 10 to fix an experiment.
  - The distant analogies were used to explain things, not to generate hypotheses.
  - In interviews after the meetings, scientists "rarely remembered the analogies", and Dunbar argues that notebooks and historical records will not show them.

  This contradicts the distant-analogy picture taken from history (Rutherford, Kekulé), and shows why historical case analysis misleads: the record keeps the memorable explanation, not the working analogy.
- **Bibliometric analysis [Obs].** Across 17.9 million Web of Science papers, papers combining highly conventional combinations of prior work with an intrusion of atypical ones "were twice as likely to be highly cited" (top 5% of citations). Teams were 37.7% more likely than solo authors to insert such combinations ([Uzzi, Mukherjee, Stringer & Jones 2013](https://gwern.net/doc/psychology/novelty/2013-uzzi.pdf)). The outcome is citation, and the design is correlational: it cannot show that *aiming* for atypical combinations raises impact.
- **Ablation of agent pipelines [LM].** Agent papers do ablate their components, but usually score the ablations with LLM metrics.
  - Nova ranked ideas with a Claude-3.5-Sonnet Swiss tournament and decided novelty by an LLM check against the top 10 retrieved papers.
  - Without its planning step, unique ideas stopped rising after step 2 (42.4 at step 2, 44.1 at step 3).
  - Ten human experts rated only the final comparison, in which Nova supplied 37.5% of the top-4 ideas ([Hu et al. 2024](https://arxiv.org/html/2410.14255v2)).
  - Given the gap between LLM judges and experts (Q16), ablations scored by LLMs are weak evidence about which component matters.
- **Patent-citation analysis of method claims.** No study was found that used patent data to test whether TRIZ users' patents differ from others'. **No test found.**

## 8. Q16 — Which criterion should serve as "the test behind" a technique

**Finding.**

- Rated novelty is cheap, and it is the criterion most open to error. It reversed under execution, and LLM judges disagree with experts on it.
- An executed outcome is the strongest criterion, but it costs about 100 hours per research idea, so it exists for very few comparisons.
- Survival of an attempt at refutation (a prior-art check) catches false novelty but says nothing about value.
- None of the techniques this cluster touches has an execution outcome from a controlled comparison of technique against no technique. The existing execution data compare *sources* of ideas (LLM against human), not techniques.
- The table should therefore grade each row by its strongest criterion, and should treat a pre-execution LLM-judged novelty score as the weakest grade.

| Criterion | Evidence of what it misses | Cost |
|--|--|--|
| Rated novelty, by experts | LLM ideas were rated more novel before execution (p < 0.05) ([Si et al. 2024](https://arxiv.org/abs/2409.04109)). After execution they fell more than human ideas: novelty −1.049 vs −0.010; excitement −1.760 vs +0.078; effectiveness −1.879 vs −0.052; overall −1.976 vs −0.628. Execution and ideation scores "showed weak correlations in most cases" ([Si et al. 2025](https://arxiv.org/html/2506.20803); 43 executed ideas, 58 reviewers, 181 reviews). Experts also disagree with each other: 54–60% agreement on non-obviousness ([Sinhahajari et al. 2026](https://arxiv.org/html/2606.12071)). | Low |
| Rated novelty, by LLM judges | On RQ-Bench (1,434 research questions from 746 papers), Gemini-3.1-pro preferred gpt-5.5's generated question over the author's in 82% of cases, while the two experts preferred the author's question in 78% and 56%. Expert–judge agreement was 22–40%, against 54–60% between the experts ([Sinhahajari et al. 2026](https://arxiv.org/html/2606.12071); bounds: two experts, 50 items, computer science only). | Very low |
| Executed outcome | The strongest criterion. In [Si et al. 2025](https://arxiv.org/html/2506.20803), raw per-idea execution scores did not differ significantly between conditions, so the test has low power at n = 43; it was limited to prompting ideas. Off-the-shelf frontier models (e.g. o3) predict which of two ideas performs better "no better than random". A fine-tuned GPT-4.1 system reached 64.4% against experts' 48.9% in NLP, on 1,585 test pairs scored against benchmark results ([Wen et al. 2025](https://arxiv.org/abs/2506.00794)). | About 103 hours per idea |
| Survival of refutation (a prior-art check) | Catches borrowed "novelty": 24% of LLM proposals ([Gupta & Pruthi 2025](https://aclanthology.org/2025.acl-long.1249/)). Automated checks fail at it ([Beel et al. 2025](https://arxiv.org/abs/2502.14297)). Says nothing about whether an idea works. | Expert time |
| Market proxy (purchase intent) | The authors cite Kornish & Ulrich (2014) for purchase intent from about 15 target-market raters being the best single predictor of value ([Girotra et al. 2023](https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf)). It applies to consumer products, not to research ideas. | Low |

## 9. Q17 — Separable techniques or packages

**Finding.** The table's model of one row per technique runs against how the evidence was produced:

- In people, training programmes are packages. The effect of a "technique" comes from cross-study correlations between what programmes emphasised and how well they worked, not from dismantling trials.
- Programmes built on a coherent model did better than ad hoc assemblies of techniques.
- In models, the measured effects are non-additive: a component's value depends on other components, on the model and on the task.
- No dismantling study, one that removes one technique from a package with a matched control, was found for people. The LLM ablations found are scored by LLMs.

Evidence:

- **[People]** [Scott, Leritz & Mumford (2004)](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf) note that one review identified 172 techniques used in training and another identified about 70 in college courses.
  - Across 70 studies, the content most associated with effect size was problem identification (r = .37, β = .48), then idea generation (r = .21, β = .18) and conceptual combination (r = .16, β = .14). Idea evaluation had β = −.20 once the other processes were accounted for.
  - Among techniques: critical thinking (r = .22, β = .26), convergent thinking (r = .17, β = .12) and constraint identification (r = .15, β = .07) had the largest positive relations. Brainstorming (r = .09, β = −.03) and analogies (r = .06, β = .12) added little; imagery (r = −.21) and expressive activities (r = −.27) were negative.
  - Course design: "general model applied" correlated r = .39 (β = .46). The authors describe "application of model based approaches in course design, as opposed to an ad hoc assembly of techniques".
  - These are correlations across studies, so they cannot separate one technique from the others it was taught with.
- **[People + LM]** The same intervention behaves differently depending on its context ([Liu et al. 2026](https://arxiv.org/html/2603.19087v2)). Cross-domain mapping helped people on average, and helped LLMs on average not at all. For o3 and Claude-Sonnet-4 it helped only with the most distant sources: b = 0.02 (p = .64) across all pairs, b = 0.12 (p = .029) for the most distant half, b = 0.24 (p = .024) for the most distant 10%.
- **[People + LM]** Time and instructions interact with the human–AI comparison ([Carolus et al. 2025](https://www.nature.com/articles/s41598-025-05745-z)).
- **[LM]** In Nova, the gain from retrieval depended on planning: without planning, unique ideas plateaued after step 2 ([Hu et al. 2024](https://arxiv.org/html/2410.14255v2)). In an independent arena, wrapping a model in an agent framework sometimes lowered expert-preferred quality ([Chen et al. 2026](https://arxiv.org/abs/2608.29696)).

**Implication.** The table needs room for package rows and sequence rows, such as "restate the problem, then map an analogy, then check prior art", and an interaction note per row ("works for X, not for Y"). It should not assume that the rows add up.

## 10. Q18 — The question map as a case of idea generation

**Finding.** Yes: generating research questions is idea generation, and the strongest evidence in this cluster is about exactly that task.

- **What the evidence shows.** LLM judges rate model-generated research questions as novel, while experts prefer the questions authors actually pursued. Experts described the generated questions as narrow or "source-bound", a flaw "LLM judges often miss unless explicitly tested" ([Sinhahajari et al. 2026](https://arxiv.org/html/2606.12071)).
- **What this implies for the map** (this run's inference, not a tested claim):
  - The map labels a question "cross-validated" when several of its nine generation methods surfaced it. That label is weaker evidence than it looks: if the methods ran on one model family, recurrence may reflect shared priors rather than independent discovery.
  - The homogeneity literature that would settle this is itself contested ([Schaeffer et al. 2026](https://arxiv.org/abs/2609.33936)).
- **Should the inquiry run a small experiment of its own?** The case for one is direct:
  - only one study has tested an intervention on people and models under one protocol;
  - its result for models differed from its result for people ([Liu et al. 2026](https://arxiv.org/html/2603.19087v2));
  - results on models vary by model.

  A citation from the literature cannot show whether a technique works on the agent that will use it.
- **A minimal design, taken from the studies above:**
  - two conditions on the same agent and the same set of problems — for instance, a distant-domain mapping instruction against a user-need control, as in Liu et al.;
  - several runs per problem;
  - ratings blind to condition;
  - a prior-art check on every idea rated novel, as Gupta & Pruthi did;
  - where possible, a cheap execution check.

## 11. Q19 — A common protocol for people and models

**Finding.**

- **Has any study run both through one protocol?** One study found tested an intervention on people and on models under one protocol, with one set of raters: [Liu et al. 2026](https://arxiv.org/html/2603.19087v2). Its result supports giving each transfer from people to models its own experiment.
- **Elements of a common protocol**, each already shown workable by at least one study:
  - one task set rated blind by the same raters;
  - a stated and matched human baseline, covering time, instructions and stake;
  - several model sessions;
  - preregistered rating;
  - an outcome resolved later — execution, benchmark results, or forecast resolution.

Evidence:

- **One intervention, both populations [People + LM].** [Liu et al. 2026](https://arxiv.org/html/2603.19087v2):
  - Design: people (N = 140, Prolific) and 7 LLMs (o3, Claude-Sonnet-4, gpt-4o, gemini-2.5-pro, deepseek-v3, Llama-3.3-70b, Qwen2.5-72B) each did 10 product-design challenges, randomised to cross-domain mapping or a user-need control. Lay judges rated originality, feasibility, utility and investment-worthiness, about 10 per idea, from roughly 1,000 recruited raters. The rating study was preregistered.
  - Result: human originality 2.93 vs 2.57; no significant average LLM benefit; most LLMs more original than people (Holm-adjusted p < .01). Humans transferred surface features, LLMs mostly structural ones.
  - Bounds: lay judges rather than experts, one-shot ideation, structural coding by one author, number of runs per model not reported.
- **Matched baselines matter.** Giving people more time and a quantity-and-quality instruction removed the AI advantage in maximum scores ([Carolus et al. 2025](https://www.nature.com/articles/s41598-025-05745-z)). A protocol has to fix the human condition before comparing.
- **Same raters, blind to source, with execution.** [Si et al. 2024](https://arxiv.org/abs/2409.04109) and [Si et al. 2025](https://arxiv.org/html/2506.20803) used blind expert review before and after execution. They compared sources, not techniques.
- **Tournaments scored against later ground truth.** ForecastBench collects forecasts from people and LLMs on the same questions, which resolve later: 1,000 questions, with forecasts collected on a random subset of 200. Expert forecasters outperformed the top LLM (p < 0.001) ([ForecastBench, ICLR 2025](https://arxiv.org/abs/2409.19839)). [Wen et al. 2025](https://arxiv.org/abs/2506.00794) scored pairwise idea predictions against benchmark results. Neither has yet been used to compare an idea-generation *technique* across people and models. **No test found.**

## 12. Test register

Every technique or method this part of the cluster touches, with the test behind it.

| Technique or method | Label | Design and sample | Comparison | Result | Bounds | Source |
|--|--|--|--|--|--|--|
| Interactive group brainstorming (Osborn's rules) | People | Meta-analysis of productivity-loss studies | Nominal groups | Less productive in quantity and quality; loss larger with bigger groups, an experimenter present, spoken contributions | Number of studies and pooled sizes not read in this pass | [Mullen et al. 1991](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf) |
| Incubation break | People | Meta-analysis: 117 studies, 3,606 participants | No break | Median d = 0.26; unweighted mean 0.41 (95% CI 0.28–0.54); larger for DT tasks and longer preparation | Median n = 25; the mind-wandering mechanism was not replicated (N = 443) | [Sio & Ormerod 2009](https://gwern.net/doc/psychology/writing/2009-sio.pdf); [Murray et al. 2021](https://www.attentionandlearninglab.com/papers/2021-murray.pdf) |
| Positive-mood induction | People | Meta-analysis, 102 effect sizes | Neutral mood | r = 0.15 | No bias-adjusted or registered replication found | [Baas et al. 2008](https://eric.ed.gov/?id=EJ823734) |
| Embodied "outside the box" priming | People | Single experiment, n = 102 | Inside-the-box or control | Higher originality reported | No independent replication result found | [Malinin 2019](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.02372/full) |
| TRIZ (classroom) | People | Experiments at 3 universities, engineering students (graduate and undergraduate) | Control groups | Novelty and variety up, quantity down | Students; sample sizes not read | [Vargas Hernandez et al. 2012](https://peer.asee.org/experimental-assessment-of-triz-effectiveness-in-idea-generation.pdf) |
| TRIZ (consulting outcomes) | People, Developer | 138 projects, 1994–2018 | Historical industry benchmark | 32 projects with launched products (23.2%) | No control; the authors are the consultants | [Abramov et al. 2019](https://link.springer.com/chapter/10.1007/978-3-030-32497-1_4) |
| Design Heuristics and other card decks | People, Developer | Developer trials | — | "Almost all evidence" comes from developers | No independent controlled trial found | [OU summary of Roy & Warren 2019](https://www.open.ac.uk/blogs/design/155-card-based-design-tools/) |
| Innovation Engineering (packaged programme) | People | Compilation of test-vs-control studies of its advice | — | Mixed support and refutation | The programme itself cites no peer-reviewed sources | [Du et al. 2015](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/213FA29D4BD75506887B7433655BBF5B/S2053470115000050a.pdf/div-class-title-review-of-supporting-and-refuting-evidence-for-innovation-engineering-practices-div.pdf) |
| Design-thinking programmes | — | No test found | — | Construct "plagued by polysemy" | — | [Micheli et al. 2019](https://wrap.warwick.ac.uk/id/eprint/110066/) |
| Training content: problem identification; constraint identification; brainstorming; analogies | People | Meta-regression across 70 training studies | Other programme content | r = .37 / β = .48; r = .15 / β = .07; r = .09 / β = −.03; r = .06 / β = .12 | Cross-study correlation; programmes are packages | [Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf) |
| Cross-domain mapping from a distant source | People + LM | Randomised; 140 people, 7 LLMs, 10 challenges, about 10 lay raters per idea; rating preregistered | User-need control | People 2.93 vs 2.57; LLMs no average gain; o3 and Claude-Sonnet-4 b = 0.12–0.24 for the most distant pairs | Lay judges; one-shot | [Liu et al. 2026](https://arxiv.org/html/2603.19087v2) |
| Few-shot examples of highly rated ideas | LM | 100 vs 100 GPT-4 ideas, about 20 raters each | GPT-4 without examples | Purchase intent 0.493 vs 0.468 (p = 0.11); top-decile share 20/40 vs 15/40; top-decile novelty 0.33 vs 0.35 (students 0.45) | One consumer domain | [Girotra et al. 2023](https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf) |
| Chain-of-thought "list, then make bold and different" prompt | LM | GPT-4, comparison of prompting strategies | Other prompts; human groups | Highest diversity of the prompts evaluated, close to human groups | Embedding cosine similarity; one domain | [Meincke, Mollick & Terwiesch 2024](https://arxiv.org/abs/2402.01727) |
| Higher sampling temperature | LM | Narrative generation, fixed model and prompt | Lower temperature | Weak correlation with novelty; moderate with incoherence | One task | [Peeperkorn et al. 2024](https://arxiv.org/abs/2405.00492) |
| AI-generated images as inspiration | People | Between-participants, N = 60 | Baseline | More fixation; fewer, less varied, less original ideas | Novices; one task | [Wadinambiarachchi et al. 2024](https://arxiv.org/abs/2403.11164) |
| More time plus a quantity-and-quality instruction | People vs LM | 2×2; 100 people, 93 chatbot sessions | Original procedure | Human maxima match AI; AI means still higher | Not preregistered | [Carolus et al. 2025](https://www.nature.com/articles/s41598-025-05745-z) |
| LLM research-ideation agent (a source, not a technique) | LM vs People | Blind review by over 100 NLP researchers; 43 ideas executed | Expert ideas | More novel before execution (p < 0.05); after execution AI scores fell 1.05–1.98 points, human scores changed −0.63 to +0.08 | Prompting research only | [Si et al. 2024](https://arxiv.org/abs/2409.04109); [Si et al. 2025](https://arxiv.org/html/2506.20803) |
| Automated novelty check inside an agent | LM | Independent evaluation | — | Labelled established concepts novel; 42% of experiments failed | One research domain | [Beel et al. 2025](https://arxiv.org/abs/2502.14297) |
| LLM-as-judge of novelty | LM | RQ-Bench, 1,434 questions; 2 experts × 50 items | Expert judgement | Judges prefer generated questions in 52–82%; experts prefer author questions in 56–78% | Two experts | [Sinhahajari et al. 2026](https://arxiv.org/html/2606.12071) |
| Prior-art (plagiarism) check by experts | LM | 50 LLM proposals, 13 experts | — | 24% borrowed; detectors inadequate | Convenience sample of experts | [Gupta & Pruthi 2025](https://aclanthology.org/2025.acl-long.1249/) |
| Predicting which idea works before execution | LM | 1,585 idea pairs scored against benchmark results | Human experts | Experts 48.9%; fine-tuned system 64.4% (NLP); off-the-shelf o3 at chance | AI research only | [Wen et al. 2025](https://arxiv.org/abs/2506.00794) |
| Retrieval plus iterative planning | LM | Ablation (LLM-judged); 10-expert evaluation of the final comparison | Without planning or retrieval | Plateau without planning; 37.5% of the expert top-4 ideas | Ablation not rated by humans | [Hu et al. 2024](https://arxiv.org/html/2410.14255v2) |
| Research-agent frameworks | LM | 105 researchers, more than 6,000 pairwise judgements | The backbone model | Some frameworks underperform their backbone | Computer science only | [Chen et al. 2026](https://arxiv.org/abs/2608.29696) |
| Conventional base plus atypical combination | Obs | 17.9 million papers | Other papers | Twice as likely to reach the top 5% of citations | Correlational | [Uzzi et al. 2013](https://gwern.net/doc/psychology/novelty/2013-uzzi.pdf) |
| Near and far analogy in working labs | Obs | 16 meetings in 4 labs | — | 99 analogies, 2 non-biological; distant ones used to explain | Molecular biology | [Dunbar](https://sites.cc.gatech.edu/classes/AY2013/cs7601_spring/papers/Dunbar.pdf) |
| Forecast tournament against later ground truth | People vs LM | 200 resolved questions | — | Experts beat the top LLM (p < 0.001) | Forecasting, not ideation | [ForecastBench](https://arxiv.org/abs/2409.19839) |
| A technique vs higher-temperature sampling at equal token cost | LM | **No test found** | — | — | — | — |
| Patent-outcome test of TRIZ users | People | **No test found** | — | — | — | — |
| Dismantling (component-removal) trial of a creativity package | People | **No test found** | — | — | — | — |

## 13. Open questions / further work

- **Samsung TRIZ figures.** No Samsung primary document was found. The cited 2003 SAIT talk and the TRIZ Journal note could not be opened.
- **Altshuller's corpus.** Whether his patent card files survive and could be reanalysed was not searched, since it needs Russian-language sources. It belongs to the cluster on systematic invention.
- **"Outside the box" replication.** The outcome of the 2024 UPEI replication attempt is unknown (HTTP 403).
- **Positive mood.** No bias-corrected reanalysis or registered replication of the positive-mood effect was found. Searches tried: "positive mood creativity meta-analysis publication bias … registered report".
- **Osborn's edition claim.** Sutton & Hargadon's point that only Osborn's 1957 edition makes the "twice as many" claim remains unverified.
- **The stake of test publishers and gifted-education programmes** in DT tests: no source found.
- **Cost against temperature.** A matched-cost comparison of any named technique against sampling more at a higher temperature, scored for useful ideas: none found.
- **Controlled execution outcomes.** An execution outcome for any idea-generation technique, as opposed to a source of ideas, under a controlled design: none found.
- **Design Heuristics.** An independent controlled replication of the deck: none found.
- **Human dismantling studies.** A dismantling trial of a creativity-training package: none found.
- **Overconfidence in people.** Direct tests of people's overconfidence in the novelty of their own ideas were not retrieved in this pass. They may sit in the cluster "Selection and the generation–evaluation bottleneck".

## 14. Sources

- Abramov, Medvedev & Rychagov (2019). Evaluation of the Effectiveness of Modern TRIZ Based on Practical Results in New Product Development. https://link.springer.com/chapter/10.1007/978-3-030-32497-1_4
- Apte, P. R. Introduction to TRIZ (IIT Bombay). https://www.ee.iitb.ac.in/~apte/CV_PRA_TRIZ_INTRO.htm
- Baas, De Dreu & Nijstad (2008). A meta-analysis of 25 years of mood–creativity research. https://eric.ed.gov/?id=EJ823734
- Beel, Kan & Baumgart (2025). Evaluating Sakana's AI Scientist. https://arxiv.org/abs/2502.14297
- Carolus, Koch & Feng (2025). Time-on-task and instructions help humans to keep up with AI. Scientific Reports 15:20173. https://www.nature.com/articles/s41598-025-05745-z
- Chen et al. (2026). Ideation Arena. https://arxiv.org/abs/2608.29696
- Du, Miller, MacDonald & Gormley (2015). Review of supporting and refuting evidence for Innovation Engineering practices. Design Science 1, e5. https://www.cambridge.org/core/services/aop-cambridge-core/content/view/213FA29D4BD75506887B7433655BBF5B/S2053470115000050a.pdf/div-class-title-review-of-supporting-and-refuting-evidence-for-innovation-engineering-practices-div.pdf
- Dunbar, K. How scientists think: On-line creativity and conceptual change in science. https://sites.cc.gatech.edu/classes/AY2013/cs7601_spring/papers/Dunbar.pdf
- ForecastBench (ICLR 2025). https://arxiv.org/abs/2409.19839
- Girotra, Meincke, Terwiesch & Ulrich (2023). Ideas are Dimes a Dozen. https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf
- Gupta & Pruthi (2025). All That Glitters is Not Novel. ACL 2025. https://aclanthology.org/2025.acl-long.1249/
- Hu et al. (2024). Nova. https://arxiv.org/html/2410.14255v2
- Jiang et al. (2025). Artificial Hivemind. NeurIPS 2025. https://proceedings.neurips.cc/paper_files/paper/2025/file/754d5a526a5ee5a47220664a0eb92751-Paper-Datasets_and_Benchmarks_Track.pdf
- Liu, Dubova, Conklin, Harada & Griffiths (2026). Assessing the Effect of Cross-Domain Mapping on Creativity in Humans and Large Language Models. https://arxiv.org/html/2603.19087v2
- Malinin (2019). How Radical Is Embodied Creativity? Frontiers in Psychology. https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.02372/full
- Mann & DeWulf (2003). Updating the TRIZ Contradiction Matrix. https://www.osaka-gu.ac.jp/php/nakagawa/TRIZ/eTRIZ/epapers/e2003Papers/eMannDeWulf0303/eMannMatrix030316.html
- Meincke, Mollick & Terwiesch (2024). Prompting Diverse Ideas. https://arxiv.org/abs/2402.01727
- Micheli et al. (2019). Doing Design Thinking. https://wrap.warwick.ac.uk/id/eprint/110066/
- Mullen, Johnson & Salas (1991). Productivity Loss in Brainstorming Groups. https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf
- Murray, Liang, Brosowsky & Seli (2021). What Are the Benefits of Mind Wandering to Creativity? https://www.attentionandlearninglab.com/papers/2021-murray.pdf
- Open University design blog, 155 card-based design tools (summary of Roy & Warren 2019). https://www.open.ac.uk/blogs/design/155-card-based-design-tools/
- Peeperkorn, Kouwenhoven, Brown & Jordanous (2024). Is Temperature the Creativity Parameter of LLMs? https://arxiv.org/abs/2405.00492
- Qiu & Hu (2025). Deep Associations, High Creativity. https://arxiv.org/html/2510.12110
- Said-Metwaly, Kyndt & Van den Noortgate (2017). Approaches to Measuring Creativity: A Systematic Literature Review. https://lirias.kuleuven.be/retrieve/c51d4e27-e7fb-4779-aa56-bbbb854b85bc
- Schaeffer, Miranda, Kazdan, Chudnovsky & Koyejo (2026). How Strong Is the Evidence for the Artificial Hivemind? https://arxiv.org/abs/2609.33936
- Scott, Leritz & Mumford (2004). The Effectiveness of Creativity Training. http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf
- Si, Yang & Hashimoto (2024). Can LLMs Generate Novel Research Ideas? https://arxiv.org/abs/2409.04109
- Si, Hashimoto & Yang (2025). The Ideation–Execution Gap. https://arxiv.org/html/2506.20803
- Sinhahajari, Majumder & Poria (2026). On the Limits of LLM-as-Judge for Scientific Novelty Assessment. https://arxiv.org/html/2606.12071
- Sio & Ormerod (2009). Does Incubation Enhance Problem Solving? https://gwern.net/doc/psychology/writing/2009-sio.pdf
- Souchkov (2005). Made with TRIZ. http://www.xtriz.com/publications/MadeWithTRIZ.pdf
- Uzzi, Mukherjee, Stringer & Jones (2013). Atypical Combinations and Scientific Impact. https://gwern.net/doc/psychology/novelty/2013-uzzi.pdf
- Vargas Hernandez, Schmidt & Okudan Kremer (2012). Experimental Assessment of TRIZ Effectiveness in Idea Generation. https://peer.asee.org/experimental-assessment-of-triz-effectiveness-in-idea-generation.pdf
- Wadinambiarachchi, Kelly, Pareek, Zhou & Velloso (2024). The Effects of Generative AI on Design Fixation and Divergent Thinking. https://arxiv.org/abs/2403.11164
- Wen, Si, Chen, He & Feng (2025). Predicting Empirical AI Research Outcomes with Language Models. https://arxiv.org/abs/2506.00794
- Wikipedia, TRIZ. https://en.wikipedia.org/wiki/TRIZ

## 15. Candidate techniques

These are techniques the evidence in this part of the cluster supports or leaves open. Excluded as candidates:

- interactive group brainstorming, refuted against nominal groups;
- positive-mood induction and embodied priming, which have no operational analogue for an agent and no independent replication.

**1. Generate independently before sharing (nominal-group rule)**

- **Test on people:** In a meta-analysis, interacting brainstorming groups were less productive than nominal groups in quantity and quality; the loss grew with group size ([Mullen et al. 1991](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf)).
- **Test on language models:** None found in this part of the cluster. Multi-agent evidence belongs to the cluster on collaboration.
- **As one instruction to an agent:** "Produce candidate ideas in separate runs that cannot see one another's output; merge and deduplicate only afterwards."
- **Outcome that would refute it for an agent:** At an equal token budget, pooled independent runs give no more unique ideas — rated blind by experts and checked against prior art — than one shared-context multi-agent discussion.

**2. Map a mechanism from a distant source domain**

- **Test on people:** Randomised, N = 140. Originality 2.93 vs 2.57 against a user-need control, on a 1–5 scale rated by lay judges ([Liu et al. 2026](https://arxiv.org/html/2603.19087v2)).
- **Test on language models:** Same study, 7 LLMs. No average gain. For o3 and Claude-Sonnet-4, a gain only for the most distant source–target pairs: b = 0.12 for the top 50%, 0.24 for the top 10%. Originality correlated r = −0.74 with feasibility.
- **As one instruction to an agent:** "When the obvious ideas are exhausted, pick a field far from the problem, transfer one causal or structural mechanism from it (not its surface features), and name the material difference that could break the transfer."
- **Outcome that would refute it for an agent:** On the agent's own model, distant-source mapping fails to raise blind-rated originality over a user-need control, or lowers feasibility by more than it raises originality.

**3. List first, then push the list apart (chain-of-thought diversification)**

- **Test on people:** None found.
- **Test on language models:** GPT-4. The prompt "generate a list, make the ideas bold and different, then describe them" gave the highest idea diversity of the prompts evaluated, close to human groups. Measured by embedding cosine similarity in one product domain ([Meincke et al. 2024](https://arxiv.org/abs/2402.01727)).
- **As one instruction to an agent:** "First list many short candidate ideas, then rewrite the list so each idea differs boldly from the others, then develop only the survivors."
- **Outcome that would refute it for an agent:** The diversity gain disappears when diversity is judged by blind human raters, or measured against the stricter null that Schaeffer et al. (2026) propose.

**4. Vary the prompt or the stimulus, not the temperature**

- **Test on people:** Not applicable.
- **Test on language models:** Temperature was weakly correlated with novelty and moderately with incoherence in narrative generation ([Peeperkorn et al. 2024](https://arxiv.org/abs/2405.00492)).
- **As one instruction to an agent:** "To widen the set of ideas, change the framing, source or constraint of the prompt; do not rely on a higher sampling temperature."
- **Outcome that would refute it for an agent:** At matched cost, higher-temperature sampling yields as many blind-rated novel and coherent ideas as prompt-based variation. No such test was found.

**5. Treat the model's own novelty verdict as unverified; check prior art**

- **Test on people:** 13 experts found 24% of 50 LLM research proposals borrowed from existing work ([Gupta & Pruthi 2025](https://aclanthology.org/2025.acl-long.1249/)). Experts agree with each other on non-obviousness in only 54–60% of cases.
- **Test on language models:** LLM judges favoured generated over author research questions in 52–82%; expert–judge agreement was 22–40% ([Sinhahajari et al. 2026](https://arxiv.org/html/2606.12071)). The AI Scientist's novelty check labelled established ideas novel ([Beel et al. 2025](https://arxiv.org/abs/2502.14297)).
- **As one instruction to an agent:** "Before calling an idea new, find and name the closest prior work; report a model's novelty judgement only as unverified."
- **Outcome that would refute it for an agent:** On held-out ideas, LLM novelty judgements agree with blind experts as often as experts agree with each other, and prior-art checks find no more borrowed ideas than the model's own verdict flagged.

**6. Run a cheap test before ranking ideas by how they read**

- **Test on people:** After about 103 hours of execution per idea, LLM ideas' scores fell 1.05–1.98 points while expert ideas' scores changed −0.63 to +0.08, and pre- and post-execution scores correlated weakly ([Si et al. 2025](https://arxiv.org/html/2506.20803); 43 ideas). This tests the criterion, not the technique.
- **Test on language models:** Off-the-shelf frontier models predicted which of two ideas performs better no better than chance; a fine-tuned system reached 64.4% against experts' 48.9% ([Wen et al. 2025](https://arxiv.org/abs/2506.00794)). No test of "pilot before ranking" as an intervention was found.
- **As one instruction to an agent:** "Rank candidate ideas only after a small pilot — a code run, a derivation or a data check — wherever one is possible; label rankings made without one as provisional."
- **Outcome that would refute it for an agent:** Rankings made after a pilot predict full-execution outcomes no better than rankings made by reading.

**7. Identify the problem and its constraints before generating**

- **Test on people:** Across 70 training studies, programme emphasis on problem identification correlated r = .37 (β = .48) with effect size, and constraint identification r = .15 (β = .07). This is a cross-study correlation within packages ([Scott et al. 2004](http://www.psychologie.uni-mannheim.de/cip/tut/seminare_wittmann/meta_fribourg/sources/Scott_etal_2004_Effectiveness_of_creativity_training.pdf)).
- **Test on language models:** None found.
- **As one instruction to an agent:** "Before proposing solutions, restate the problem in at least two forms and list its binding constraints."
- **Outcome that would refute it for an agent:** In a matched-token comparison, adding the restatement step does not raise expert-rated quality or the execution success of the final ideas.

**8. Take a break: restart from a summary (an incubation analogue)**

- **Test on people:** Meta-analysis of 117 studies: median d = 0.26, unweighted mean 0.41 (95% CI 0.28–0.54), larger for divergent-thinking tasks ([Sio & Ormerod 2009](https://gwern.net/doc/psychology/writing/2009-sio.pdf)). The mind-wandering mechanism was not replicated (N = 443; [Murray et al. 2021](https://www.attentionandlearninglab.com/papers/2021-murray.pdf)).
- **Test on language models:** None found.
- **As one instruction to an agent:** "After a first round of ideas, open a fresh context holding only a summary of the problem and generate again before comparing rounds."
- **Outcome that would refute it for an agent:** A fresh-context second round yields no more novel ideas, judged blind and checked against prior art, than continued generation in the same context at an equal token budget.

**9. Generate before reading example solutions**

- **Test on people:** N = 60. AI-generated inspiration images raised fixation and cut fluency, variety and originality against a baseline ([Wadinambiarachchi et al. 2024](https://arxiv.org/abs/2403.11164)).
- **Test on language models:** None found for fixation from context. Related: with few-shot examples of good ideas, mean purchase intent was 0.493 against 0.468 without them (not significant, p = 0.11), and the novelty of top-decile ideas was 0.33 against 0.35 ([Girotra et al. 2023](https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf)).
- **As one instruction to an agent:** "Write your own candidate ideas before reading example solutions or search results, then compare and extend."
- **Outcome that would refute it for an agent:** Idea sets produced after reading search results first are as diverse and as novel, judged blind, as sets produced before reading.

**10. Resolve a stated contradiction with inventive principles (TRIZ)**

- **Test on people:** Classroom experiments at three universities: against control groups, TRIZ raised novelty and variety and reduced the number of ideas ([Vargas Hernandez et al. 2012](https://peer.asee.org/experimental-assessment-of-triz-effectiveness-in-idea-generation.pdf)). Consultant outcome data have no control ([Abramov et al. 2019](https://link.springer.com/chapter/10.1007/978-3-030-32497-1_4)).
- **Test on language models:** None found in this part of the cluster. LLM tests of TRIZ belong to the cluster on systematic invention.
- **As one instruction to an agent:** "When two requirements conflict, state the contradiction explicitly and try principles that separate the requirements in time, space or condition before accepting a compromise."
- **Outcome that would refute it for an agent:** Against a no-TRIZ baseline rated blind by experts, prompting with the contradiction and the principles gives no gain in novelty or variety, or gives only fewer ideas.

**11. Anchor in conventional work, add one atypical combination (left open)**

- **Test on people:** Observational only. Papers that combine conventional prior work with atypical combinations were twice as likely to reach the top 5% of citations (17.9 million papers; [Uzzi et al. 2013](https://gwern.net/doc/psychology/novelty/2013-uzzi.pdf)).
- **Test on language models:** None found.
- **As one instruction to an agent:** "Build each proposal on established methods in its field, and add exactly one combination drawn from an unusual pairing of sources."
- **Outcome that would refute it for an agent:** In a prospective test, proposals built this way are not rated more valuable after execution than proposals built without the rule.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster dispatch for questions 11–19 of "Strength of the evidence base"; the route is fixed by the cluster contract -->
<!-- COMPLETE -->
