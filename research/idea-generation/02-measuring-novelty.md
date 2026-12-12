# Measuring novelty, diversity and value — cluster report

Cluster "Measuring novelty, diversity and value" (12 questions) of the question map `research/idea-generation/idea-generation-methods-questions.md`. Researched 2026-12-12.

## 1. Scope and how to read this report

This cluster is about the yardsticks, not the techniques. Every technique in the planned table will be graded by some measure of novelty, diversity or value, so this report asks how far those measures can be trusted. Here "method" means a measurement method: a scoring rule, a judge or a metric. Some measurement methods also read as something an agent could do, such as removing duplicates before counting or checking prior art before calling an idea novel. Those appear again under Candidate techniques.

Labels: **[People]** marks a test on human participants or human-made ideas. **[LLM]** marks a test on language models or their outputs. Several 2026 sources are arXiv preprints that have not been peer reviewed, and they are marked "preprint". LLM findings hold for the model versions tested and go stale fast (G-02). Where a source states a relative change without the absolute values behind it, the report says so.

## 2. Consolidated finding

The choice of measure decides the verdict often enough that a reported gain in "originality", "novelty" or "diversity" means little until you know how it was measured. Five findings carry this:

1. **Summed originality scores largely re-count fluency.** The Torrance verbal manual reports a median r = .88 between originality and fluency. In Silvia et al. (2008), uniqueness scoring correlated .35 to .67 with fluency, while subjective ratings of single responses (Average and Top 2 scoring) correlated −.23 to .09 [People]. In another study, one data set gave three mutually exclusive conclusions depending on which ideation-quality metric was applied (Reinig, Briggs & Nunamaker 2007) [People].
2. **Two established novelty measures can disagree in sign.** On nearly 1,000 engineering design ideas, the consensual assessment technique (CAT) and the Shah–Vargas-Hernandez–Smith (SVS) metrics gave similar quality ratings. On novelty, however, the two were significantly negatively related (Miller et al. 2020) [People].
3. **Rated novelty did not survive execution.** In blind review, LLM research ideas were rated more novel than experts' ideas: 5.64 against 4.84 on a 1–10 scale (+17%, p < 0.01; Si et al. 2024). Then 43 researchers spent more than 100 hours each carrying the ideas out. Afterwards the LLM ideas lost significantly more than the human ideas on novelty, excitement, effectiveness and overall score, and on many metrics the ranking flipped (Si et al. 2025) [LLM ideas, human judges].
4. **LLM judges of novelty agree with experts less than experts agree with each other, and they favour model output.** In Si et al. (2024), the best LLM judge agreed with human reviewers 53.3% of the time, against 56.1% among the reviewers themselves (chance is 50%). On RQ-Bench (preprint, 2026), experts and LLM judges agreed on non-obviousness 22–40% of the time, against 60% between two experts. On a 50-item set, one LLM judge preferred the model's research question over the paper's own in 82% of items, while one expert preferred the paper's in 78% [LLM].
5. **Automated diversity metrics capture form more than content.** Humans "substantially outperform automatic metrics in estimating content diversity", and decoding parameters "mostly affect form but not meaning" (Tevet & Berant). Embedding similarity tracked human judgements of meaning at ρ = 0.417, against 0.606 for sentence-level matching, and did not significantly track judgements of form (ρ = 0.140; Qiu et al. 2026, preprint) [LLM].

**What follows for the planned table.** Grade each technique by an outcome that does not re-count quantity, meaning per-idea or best-idea quality. Check novelty against a stated reference set, such as the prior literature or the model's own default answers. Where possible, use an outcome that was executed or tested instead of rated novelty. None of the measures in this cluster has been validated for a model that may have seen the test items. Several of the cluster's proposals have no test at all: surprise as a criterion for ranking techniques, objective indicators of non-obviousness as a test of techniques, and an operational test of transformational creativity.

## 3. Evidence by question

### Q1. Is novelty plus usefulness enough, or would adding surprise rank techniques differently?

**Finding:** Adding surprise changes what creativity ratings track. No test was found that re-ranks idea-generation techniques under a three-criterion definition.

- **Definitions.** The most common definition has two criteria: novelty or originality, and utility or usefulness (Simonton 2012, reviewing the field; Guzik et al. 2023 cite the "novel and useful" definition to Runco & Jaeger 2012). Simonton (2012) proposed a three-criterion definition modelled on the US Patent Office test that an invention be new, useful and nonobvious, which he restated as novelty, utility and surprise. The three combine by multiplication, C = N × U × S, so an idea with zero surprise has zero creativity however novel and useful it is. He ties surprise to the patent standard of a person with "ordinary skill in the art": an idea that domain expertise alone would produce is obvious. The paper is theoretical and reports no experiment.
- **[People]** Acar, Burnett & Cabra (2017) had experts and non-experts rate ideas, everyday products and socially recognised products. Originality was the strongest correlate of both creativity and innovation. Surprise explained variance in creativity beyond originality and value, which supports the three-criterion Patent Office definition, but it mattered less for innovation. Expertise had little effect. (Source: ERIC abstract. The sample size and coefficients were not in the fetched abstract.) Bound: this is a rating study, not a comparison of techniques.
- **Ranking techniques under three criteria:** no test found. Nothing fetched compares techniques on surprise, so it remains open whether a technique that raises rated originality, such as far analogy, also raises rated surprise.

### Q2. Novel relative to what — and does Boden's P/H distinction change which LLM results count?

**Finding:** Every novelty score is relative to a reference set, and studies use different ones: the batch of ideas, a norm sample, the web, the prior literature or the reader. The verdict changes with the reference. The same LLM output scores high against a batch or a test norm and low against the web or the literature.

- **Reference: the sample pool.** Silvia et al. (2008) show that uniqueness scoring "penalizes large samples". A response is more likely to count as unique in a small pool, so "door knob" can be unique among 5 people and common among 100,000 [People; an argument with a worked example, not an experiment].
- **Reference: a national norm.** On the Torrance Tests of Creative Thinking (TTCT), GPT-4 scored in the top 1% for originality and fluency. The comparison was 8 GPT-4 submissions against a Scholastic Testing Service norm of 2,718 students and a control group of 24 students (Guzik, Byrge & Gilde 2023) [LLM]. TTCT originality is scored by how rare a response is. That is the kind of scoring Silvia et al. show is confounded with fluency (median r = .88 in the TTCT manual).
- **Reference: the web.** Lu et al. (arXiv 2410.04265) score a text by how far it can be rebuilt from verbatim and near-verbatim web snippets (the CREATIVITY INDEX). Professional human authors scored on average 66.2% higher than LLMs, and alignment lowered the models' index by 30.1% on average [LLM; the abstract gives no absolute values]. Bound: the index matches n-grams. A later analysis (arXiv 2508.05470, EACL 2026) found it mainly measures lexical diversity and is sensitive to implementation choices. It told creative from uncreative writing but failed on problem solving.
- **Reference: the prior literature.** 13 experts checked 50 LLM-generated research documents. 24% were paraphrases with a one-to-one mapping of method, or borrowed significantly from existing work, without citing it. These documents got past built-in plagiarism detectors (arXiv 2502.16487; Gupta & Pruthi 2025 in the map) [LLM]. On RQ-Bench, judges rated the model's research questions as more "source-bound" than the papers' own in 82% (gemini judge) and 90% (deepseek judge) of 50 items (preprint) [LLM].
- **Reference: the training corpus or "inspiring set".** Ritchie's empirical criteria for computational creativity call output novel when it is not in the system's inspiring set (criteria 10–18 as listed by Jordanous 2012). For LLMs, Franceschelli & Musolesi (AI & Society 2024) argue that text not in the training set is P-novel and possibly H-novel. They add that the novelty is small "by design", because the model completes text with what is most likely.
- **Boden's P/H distinction and what the reader does not know.** Boden separates psychological creativity (new to its producer) from historical creativity (new in human history) (Franceschelli & Musolesi). Guzik et al. note that P-creativity may be the more relevant kind when analysing machine output. Franceschelli & Musolesi add "B-novelty", novelty "in the eye of the beholder": a product new to the reader but not to its producer or to history. This explains why LLM output can seem creative to the person reading it, which is the mechanism the question names. The 24% figure above measures its size in one sample.
- **Reference: the model's own default output.** NoveltyBench and the deduplication in Si et al. (Q3) count how distinct a model's samples are from each other. No study was found that scores a technique's novelty as distance from the same model's unprompted output on the same task.

### Q3. What is the unit behind fluency and variety scores when a model can split or merge ideas?

**Finding:** The unit is fixed by an analyst's rule, such as a cosine threshold, a trained equivalence classifier or human coding, and the counts move with the rule. Some LLM studies fix the unit before counting. No study was found that varies the rule to show how much a technique's fluency gain depends on it.

- **[LLM]** Si et al. (2024) generated 4,000 seed ideas per topic and kept about 200 that were not duplicates (about 5%) at a cosine-similarity threshold of 0.8. The share of new non-duplicates fell with each batch, and the cumulative count levelled off.
- **[LLM]** NoveltyBench (Zhang et al. 2025) sorts responses into "functional equivalence classes" with a fine-tuned DeBERTa-v3-large classifier trained on 1,000 annotated pairs. The paper reports 79% accuracy (F1 0.811) on 100 held-out pairs in the main text but 71.0% in an appendix, so its figures conflict. Across 1,100 prompts, frontier models gave on average fewer than 3 distinct responses in 10 (Claude-3 Opus 2.04, GPT-4o 2.88), while small open models gave more (Llama-3.2-1B 6.74).
- **[LLM]** Meincke, Mollick & Terwiesch (2024) count "unique ideas" and how quickly the idea space runs out, alongside cosine similarity. Their task was a product for college students priced under $50.
- **[People]** In Reinig, Briggs & Nunamaker (2007), the metrics in use for ideation quality gave three mutually exclusive conclusions on the same data (JMIS editors' summary). The unit matters for the same reason: changing what counts as one idea changes the count, the sum and the average.
- **A test of how sensitive a technique's result is to the unit:** no test found.

### Q4. Which originality gains are fluency in disguise, and would per-idea, top-k or best-idea scoring change the ranking?

**Finding:** Summed originality is confounded with fluency. In people, scoring single ideas or only the top few removes most of that confound, and scoring by the best idea has already reversed a conclusion about how groups should be organised. Nobody has tested how techniques rank against each other under best-idea scoring.

- **[People]** Silvia et al. (2008) ran two studies. Study 1 had 73 examinees, 3 raters and 3 tasks. Study 2 had 226 students listing uses for a brick and a knife, 3 minutes each, instructed to be creative. Correlations with fluency were .35 to .67 for uniqueness scoring, −.23 to −.05 for Average scoring and −.18 to .09 for Top 2 scoring. Uniqueness scoring needed about 15 tasks to reach a dependability of .80. The subjective methods reached G > .80 with 2 or 3 raters on the uses and instances tasks. The authors cite the TTCT verbal manual's median r = .88 between originality and fluency, and a reanalysis of Wallach and Kogan's data with β = .89 between latent uniqueness and fluency. Bound: instructing people to be creative lowers fluency (Christensen et al. 1957 and Harrington 1975, as cited by Silvia et al.), which shrinks correlations with fluency.
- **[People]** For semantic-distance scoring, Beaty, Johnson, Zeitlen & Forthmann (2022) recommend addressing "fluency confounds that conflate idea quantity and quality (e.g., via max scoring)".
- **[People]** Girotra, Terwiesch & Ulrich (2010) ran a within-subjects experiment with 44 product-design students in groups of four, producing 443 ideas. Each idea was rated for business value by at least 20 raters and for purchase intent by at least 44. In the hybrid structure people worked 10 minutes alone, then 20 minutes together. Hybrid groups produced 28.45 ideas per group per 30 minutes against 11.82 for teams (+141%). Their top five generated ideas scored 6.03 against 5.18 on business value on a 1–10 scale (+16%). The paper argues that earlier research measured the number or average quality of ideas, "ignoring what most organizations seek, a few great ideas". Bound: both structures picked their own best ideas poorly. On business value, the top five ideas each group *selected* scored 4.63 (hybrid) and 4.77 (team), not significantly different, and well below the top five generated.
- **[People]** Reinig & Briggs (2008), 14 groups: the number of good ideas rose with the total number of ideas, but at a diminishing rate.
- **[LLM]** Girotra, Meincke, Terwiesch & Ulrich (2023, working paper) compared 200 student ideas, 100 GPT-4 ideas and 100 GPT-4 ideas prompted with examples. Each idea was rated about 20 times for purchase intent. Mean purchase probability rose from 0.404 for students to 0.468 for GPT-4 (+16%) and 0.493 for GPT-4 with examples (+22%), p < 0.001 against students. The best idea rose from 0.64 to 0.75 (+17%), and 35 of the 40 top-decile ideas (87.5%) came from GPT-4. Yet the average novelty of the top decile was 0.45 for students against 0.35 (−22%) and 0.33 (−27%) for the two GPT-4 pools. The best ideas by value and the best ideas by novelty point in opposite directions.
- **Whether best-idea scoring reorders techniques:** no test found that compares techniques. The studies above show that it can reverse a comparison: team against hybrid groups, and human against model ideas depending on whether value or novelty is scored.

### Q5. How well do automated novelty and diversity measures agree with human judgements, and does agreement survive rewording, length and a change of task?

**Finding:** On the Alternate Uses Task (AUT), LLM scorers fine-tuned on human ratings agree well with human originality ratings. Semantic distance agrees moderately and is biased by response length. Embedding-based diversity tracks meaning weakly and form not at all. No metric was shown to separate conceptual novelty from surface dissimilarity across tasks.

- **[People's responses]** Organisciak, Acar, Dumas & Berthiaume (2023; ERIC ED629879) fine-tuned models on about 27,000 human-judged AUT responses from nine studies. They correlated with human raters at up to r = .81, against r = .12–.26 for the best semantic-distance systems, and what they learned transferred to new test items.
- **[People's responses]** Beaty & Johnson (2021): across five studies, a semantic distance combined from several models strongly predicted human creativity and novelty ratings. Beaty et al. (2022), two studies: a set of 13 AUT items was moderately related to human creativity ratings. "Additive" LSA models are confounded by elaboration: simply having more words in a response systematically shifted the distance values (Forthmann et al. 2017, 2019, as cited by Beaty et al. 2022).
- **[LLM and people]** A 2026 preprint (arXiv 2604.20569, "The Effect of Idea Elaboration on the Automatic Assessment of Idea Originality") took 4,813 AUT responses from more and less creative humans and from ChatGPT-4o. Two trained students rated them, as did OCSAI, CLAUS and ChatGPT-4o. The LLM raters preferred their own kind, scoring machine responses higher, but the bias disappeared once elaboration was controlled.
- **[LLM]** Tevet & Berant (arXiv 2004.02990): humans substantially outperform automatic metrics at estimating content diversity, and decoding parameters mostly change form, not meaning.
- **[LLM]** Qiu, Hu, Ding & Underwood (2026, preprint) compared metrics with human judgements. Embedding similarity correlated with judgements of meaning at ρ = 0.417 and sentence-level matching at ρ = 0.606, while embedding similarity against judgements of form was ρ = 0.140 (not significant). Across 18 models, "models say similar things in different words", and embedding similarity can overstate how alike different models are.
- **[LLM]** Schaeffer et al. (2026, preprint) re-examined the "Artificial Hivemind" claim of Jiang et al. (2025). They used a stricter null: responses to the same prompt that were assigned to different ideas. Under it, 20–32% of different-idea pairs exceed the 0.8 convergence threshold, against 28–44% of all same-prompt pairs. Much of the measured homogeneity therefore shows up between different ideas, and the original paper had no human baseline.
- **[People, LLM]** Divergent Association Task (DAT). In people, DAT scores correlated moderately to strongly with AUT and Bridge-the-Associative-Gap scores, and Study 2 drew about 8,500 participants from 98 countries. Olson's own caveat: "Our task measures only a sliver of one type of creativity" (ScienceDaily, on Olson et al. 2021). Against 100,000 humans, LLMs can beat average DAT performance but are "still largely surpassed by highly creative individuals" (arXiv 2405.13012).
- **Transfer across tasks.** A study of four metrics (arXiv 2508.05470, EACL 2026) tested perplexity, LLM-as-judge, the Creativity Index and syntactic templates on creative writing, unconventional problem solving and research ideation. The metrics disagreed with each other on the same data, and a metric that worked in one domain failed in another. Perplexity reflected fluency rather than novelty, and LLM judges gave inconsistent verdicts under minor prompt changes.
- **Conceptual against surface novelty:** no fetched source showed a metric that separates the two. The closest evidence is the split between form and content above.

### Q6. How reliable are human and LLM judges of novelty and feasibility, and which LLM-ideation results rest on blind expert review or execution?

**Finding:** Experts agree on novelty only slightly above chance: 56–60% pairwise agreement in the research-ideation studies fetched, where chance is 50%. LLM judges agree with experts even less and lean toward model-written text. Literature-grounded checks cover more of what experts look for, but no agreement figure for their novelty verdicts has been published. Few LLM-ideation results rest on blind expert review, and fewer still on execution.

- **[LLM ideas, human judges]** Si et al. (2024) had 79 expert reviewers write 298 reviews of 49 ideas per condition. Agreement among the human reviewers was 56.1% (balanced accuracy), against 66.0% at NeurIPS 2021 and 71.9% at ICLR 2024. The LLM judges reached 53.3% (Claude-3.5, pairwise), 51.7%, 50.0% and 45.0%, and the "AI Scientist" reviewer 43.3%.
- **[LLM ideas, executed]** Si et al. (2025) randomly assigned 43 experts to carry out either an expert idea or an LLM idea. Each spent more than 100 hours, and the finished projects were reviewed blind. LLM ideas dropped significantly more on all metrics (p < 0.05). The abstract does not give the size of the drops.
- **[LLM]** RQ-Bench (preprint): on non-obviousness, two experts agreed with each other 60% of the time, two LLM judges 52%, and experts with LLM judges 22–40%.
- **[LLM]** Ideation Arena (preprint, 2026): 105 computer-science researchers made over 6,000 double-blind pairwise comparisons. The best LLM judge reached 72.56% soft accuracy on overall quality, and the authors conclude that judges cannot yet reliably reproduce expert preferences.
- **[LLM]** ScholarEval (arXiv 2510.16234) evaluates soundness and contribution by retrieving related literature. On 117 ideas from AI, neuroscience, biochemistry and ecology, it covered significantly more points of the expert rubrics than every baseline, including o4-mini-deep-research. The abstract gives no agreement statistic for novelty verdicts.
- **[People]** Miller et al. (2020): experts and quasi-experts agreed on design novelty, but did not agree significantly on design quality.
- **[People]** Girotra et al. (2023) report that in Kornish & Ulrich (2014), the average purchase intent of about 15 consumers in the target market was a reliable measure of idea quality, and no single expert or novice was particularly good at estimating value.

### Q7. Are tests designed for people valid for a model that may have seen their items?

**Finding:** No test was found that checks AUT, DAT or TTCT results for contamination by comparing items the model has seen with new ones. One study chose the TTCT because it is commercially protected. The tests' validity for people is itself modest.

- **Validity for people.** Across 27 studies and 47,197 participants, divergent-thinking test scores correlated r = .216 with creative achievement, against r = .167 for IQ across 17 studies (Kim 2008) [People]. Simonton (2003), quoted by Silvia et al. (2008), judged that creativity measures correlate very weakly with objective indicators of creative behaviour.
- **Contamination.** Guzik et al. (2023) chose the TTCT because it is commercially protected, so its prompts are not public and ChatGPT "will have to generate the responses, not simply retrieve them". That is an argument, not a test [LLM]. A design comparing seen and new items exists for another verbal creativity task. On Chinese xiehouyu riddles, frontier Chinese models lost on average 23.6% accuracy going from rare existing riddles to newly created ones, English-centric models lost 5.1%, and native speakers very little (arXiv 2607.23440, preprint) [LLM]. For AUT, DAT and TTCT: no test found.
- **Results vary by model and by run.** In a test of 14 LLMs on DAT and AUT, performance had not improved over 18–24 months. Every model beat the average human on AUT, yet only 0.28% of LLM responses reached the top 10% of human scores. The same model given the same prompt ranged from below average to original (arXiv 2504.12320) [LLM].
- **Consensual assessment by experts:** no test of its validity for model output was found beyond the judge-agreement studies in Q6.

### Q8. What is a reader detecting when "creative" output feels generic or hollow?

**Finding:** Three measured properties fit the experience of generic text: it can be rebuilt from existing web text, it varies little within one model after preference tuning, and it repeats catalogued stylistic habits. For research ideas, two more apply: implementation details are vague, and the framing stays narrow and close to its sources.

- **[LLM]** "Art or Artifice? Large Language Models and the False Promise of Creativity" (arXiv 2309.14556): 10 creative writers applied 14 binary tests of creative writing (the Torrance Test of Creative Writing, TTCW) to 48 stories. LLM stories passed 3–10 times fewer tests than professional stories. No LLM used as an assessor correlated positively with the experts.
- **[LLM]** The LAMP corpus (arXiv 2409.14509) turned professional writers' complaints into a seven-category taxonomy of idiosyncrasies, such as clichés and unnecessary exposition, and applied it to 1,057 LLM-generated paragraphs. Experts preferred text edited by other experts.
- **[LLM]** Lu et al. (arXiv 2410.04265): human authors' Creativity Index was 66.2% higher, and alignment lowered models' index by 30.1% (see Q2).
- **[LLM]** arXiv 2310.06452 (Kirk et al. 2024, as cited by Franceschelli & Musolesi): RLHF "significantly reduces output diversity compared to SFT" on summarisation and instruction following.
- **[LLM ideas]** Si et al. (2024) list the recurring failures of LLM research ideas: vague implementation details, misused datasets, missing baselines, unrealistic assumptions, excessive resource demands and weak motivation. On RQ-Bench, model research questions are narrower and more source-bound, a dimension LLM judges miss unless it is tested explicitly.
- **A test of what readers actually detect:** no test found that links readers' reports of "hollowness" to these properties.

### Q9. Should the diversity of a set be measured apart from single-idea quality, and against the space of feasible solutions?

**Finding:** The evidence says yes. Under LLM assistance, individual quality and the diversity of the set move in opposite directions. The one tool that measures variety against a taxonomy of the solution space, the SVS genealogy tree, disagrees with expert judges on novelty.

- **[People with LLM help]** Doshi & Hauser (2024) assigned 300 writers to three conditions: no AI, one AI idea, or up to five AI ideas. 600 raters scored the stories. For less creative writers, five AI ideas raised novelty by 10.7% and usefulness by 11.5%. Stories written with one AI idea were 10.7% more similar to each other than stories written without AI, measured with OpenAI embeddings (EurekAlert release; absolute values not given). Bound: similarity was measured with embeddings (see Q5).
- **[People with LLM help]** Meincke, Nave & Terwiesch, "ChatGPT decreases idea diversity in brainstorming" (Nature Human Behaviour 9(6), 2025). Only the bibliographic record was fetched, not the paper's data.
- **[LLM]** Meincke, Mollick & Terwiesch (2024): pools of GPT-4 ideas from various plausible prompts were less diverse than pools from groups of people. Chain-of-thought prompting gave the most diverse pool and the most unique ideas, close to the human groups.
- **[People]** Shah, Vargas-Hernandez & Smith (2003) define four ideation measures: quantity, quality, novelty and variety. They score variety on a genealogy tree of the design space, with branches at physical principle, working principle, embodiment and detail, weighted 10, 6, 3 and 1. In their words, "producing a large number of ideas that differ from each other in minor or superficial ways does not prove effective idea generation". The paper illustrates the metric with case studies but does not validate it. Miller et al. (2020) found SVS novelty negatively related to CAT novelty across nearly 1,000 ideas.
- **The screening-library analogy (diversity relative to a target):** no test found in ideation research.
- **For the table:** a separate column for a technique's effect on the set is supported. The column should state what diversity is measured against, such as categories of the solution space or classes annotated by people, because embedding spread tracks meaning weakly.

### Q10. Do LLM novelty measures merge novelty and inventive step, and could objective indicators of non-obviousness test techniques?

**Finding:** Patent law keeps novelty and non-obviousness apart, while LLM ideation studies mostly report a single "novelty" rating. One 2026 benchmark scores non-obviousness separately and finds that LLM judges disagree with experts on it. Using objective indicators of non-obviousness to test techniques has never been tried.

- **Law.** In US practice, 35 U.S.C. 102 asks whether a single prior-art disclosure discloses the claimed invention identically. 35 U.S.C. 103 asks whether the differences from the prior art would have made the invention obvious to a person of ordinary skill, who is described as having "ordinary creativity" and being "not an automaton". After the three Graham inquiries (scope and content of the prior art, the differences, and the level of ordinary skill), an applicant may rebut with secondary considerations: commercial success, long-felt but unsolved needs, failure of others, and unexpected results (MPEP § 2141).
- **[LLM]** PANORAMA (arXiv 2510.24774) holds 8,143 US patent examination records. LLMs were relatively effective at retrieving prior art and locating the pertinent paragraphs, but struggled to judge the novelty and non-obviousness of claims.
- **[LLM]** RQ-Bench scores originality, gap addressing and non-obviousness separately on a 0–3 scale, where non-obviousness means a non-trivial step beyond the background. Experts and LLM judges agreed 22–40% of the time (Q6).
- **[People]** Simonton (2012) builds his surprise criterion on the patent test of nonobviousness (Q1).
- **Objective indicators (long-felt need, failure of others, unexpected results, expert scepticism) as a test of idea-generation techniques:** no test found.

### Q11. Is there an operational test that tells transformational from exploratory ideas?

**Finding:** No operational test was found. The distinction has been formalised, in the Creative Systems Framework, which a 2024 conceptual paper with no experiment maps onto Markov decision processes (arXiv 2405.14966). It has also been argued over for LLMs. It has not been measured.

- Franceschelli & Musolesi (AI & Society 2024) describe combinatorial, exploratory and transformational creativity as surprise at increasing levels of abstraction. They argue that transformational creativity "is not achievable through the current LLM training solutions". That argument rests on the autoregressive training objective, not on a test.

### Q12. What evaluation would the computational-creativity community accept, and was "pseudo-creativity" answered?

**Finding:** The community has frameworks but no accepted test, and its own audit found much work unevaluated. Runco's claim that machine output is artificial or pseudo-creativity has been discussed in AI venues as a question of process and intention. No experiment has settled it.

- **Frameworks (as reviewed by Jordanous 2012):**
  - Ritchie's 18 empirical criteria on typicality, value and novelty relative to the inspiring set.
  - Colton's creative tripod of skill, imagination and appreciation, which Colton illustrated by evaluating his own systems.
  - Colton and Pease's FACE/IDEA models.
  - Jordanous's own SPECS, a three-step process: state what it means for a particular system to be creative, derive tests from those statements, and run them.
- **Audit (Jordanous 2012):** among 75 papers presenting creative systems, the creativity of a third was not critically discussed, and half had no evaluation section.
- **Runco (Journal of Creativity 2023):** "creative AI" makes little sense. Computers produce "artificial creativity", possibly original and effective but missing key features of human creativity, and perhaps best called "pseudo-creativity" (Semantic Scholar abstract).
- **AI venues:** Franceschelli & Musolesi (AI & Society 2024) hold that how something is achieved matters, not only what is achieved. They argue that LLMs produce valuable artefacts but reach P- or H-novelty and surprise less easily. A 2024 survey ("Creativity in AI: Progresses and Challenges", arXiv 2410.17218) calls for evaluation that is process-driven and covers several dimensions of creativity. Neither reports a test that would settle the question.

## 4. Tests behind each measurement method

| Method | Test (design; sample; comparison) | Result with number | Bounds | Layer |
|--|--|--|--|--|
| Uniqueness (summed rarity) originality scoring | Generalizability and validity studies; 73 and 226 US students; compared with Average and Top 2 subjective scoring (Silvia et al. 2008) | r with fluency .35–.67, against −.23 to .09 for subjective scoring; about 15 tasks needed for dependability .80 | Undergraduates; 3-minute tasks; no interval reported | People |
| Top 2 / Average subjective scoring | Same study | G > .80 with 2–3 raters on uses and instances tasks; fluency r near 0 | Consequences task needed 4–5 raters | People |
| Best-idea / top-k quality | Within-subjects experiment; 44 students, 443 ideas; hybrid groups against teams (Girotra et al. 2010) | Top-5 generated ideas 6.03 against 5.18 on business value (+16%) | Both structures selected their best ideas poorly; one task family | People |
| Top-decile scoring of LLM ideas | 200 student ideas against 200 GPT-4 ideas; about 20 purchase-intent ratings per idea (Girotra et al. 2023) | 35 of 40 top-decile ideas from GPT-4; top-decile novelty 0.45 against 0.35 and 0.33 | One product domain; working paper | LLM |
| Ideation-quality metrics (count, sum, average, good-idea count) | Reanalysis of one data set (Reinig, Briggs & Nunamaker 2007) | Three mutually exclusive conclusions | Numbers not fetched | People |
| Semantic distance | 5 studies (Beaty & Johnson 2021); 2 studies (Beaty et al. 2022) | Strong prediction of human ratings at the latent level; 13-item set moderately related to human ratings | Additive models biased by elaboration; AUT only | People |
| Fine-tuned LLM originality scorer (Ocsai) | About 27,000 responses from 9 studies; compared with semantic distance (Organisciak et al. 2023) | r up to .81 against .12–.26 | Tested only on AUT, though it transfers to new AUT items | People's responses |
| LLM as originality rater | 4,813 responses; compared with two trained raters (arXiv 2604.20569) | Self-preference bias that disappears when elaboration is controlled | Preprint; no effect sizes in abstract | LLM |
| Embedding cosine diversity | Human similarity judgements (Qiu et al. 2026) | ρ = 0.417 for meaning; 0.140, not significant, for form; 0.606 for sentence matching | Preprint; number of human raters not in abstract | LLM |
| n-gram and neural diversity metrics | Framework that varies a known diversity parameter; 3 generation tasks (Tevet & Berant) | Humans substantially outperform metrics on content diversity | Text sets written by crowdworkers | LLM |
| Equivalence-class distinctness (NoveltyBench) | 1,100 prompts, 20 models; classifier checked against human-labelled pairs | 79% (or 71%) accuracy; frontier models under 3 distinct responses in 10 | Classifier accuracy reported inconsistently | LLM |
| Corpus-relative novelty (Creativity Index) | Human authors against LLMs (Lu et al.) | Humans 66.2% higher; −30.1% after alignment | Verbatim or near-verbatim matching only; mostly lexical (arXiv 2508.05470) | LLM |
| DAT | About 8,500 participants from 98 countries (Olson et al. 2021); 100,000 humans against LLMs (arXiv 2405.13012) | Moderate to strong r with AUT and BAG; LLMs above the human average but below highly creative people | "A sliver of one type of creativity"; contamination untested | People, LLM |
| TTCT applied to a model | 8 GPT-4 runs against 24 students and a 2,718-student norm (Guzik et al. 2023) | Top 1% for originality and fluency | Originality–fluency r = .88 in the TTCT manual; very small n | LLM |
| Blind expert review | 79 reviewers, 147 ideas (Si et al. 2024) | Novelty 5.64 (AI) against 4.84 (human), p < 0.01; reviewer agreement 56.1% | NLP prompting ideas only | LLM ideas |
| Execution-based evaluation | 43 researchers, over 100 hours each, randomised (Si et al. 2025) | LLM ideas drop more on all metrics (p < 0.05); ranking flips | Size of drops not in abstract; NLP only | LLM ideas |
| LLM-as-judge for research ideas | Si et al. 2024; RQ-Bench; Ideation Arena | 53.3% against 56.1%; expert–LLM 22–40% against expert–expert 60%; best judge 72.56% | Two of three are 2026 preprints | LLM |
| Literature-grounded evaluation (ScholarEval) | 117 ideas in 4 disciplines; compared with baselines including o4-mini-deep-research | Covers significantly more rubric points | No agreement figure for novelty verdicts | LLM |
| Expert prior-art check | 13 experts, 50 documents (arXiv 2502.16487) | 24% plagiarised or paraphrased; automated detectors missed them | Only 50 documents | LLM |
| SVS variety and novelty | Case studies (Shah et al. 2003); about 1,000 ideas compared with CAT (Miller et al. 2020) | SVS novelty negatively related to CAT novelty; quality ratings similar | Engineering design only | People |
| CAT (expert consensus) | Miller et al. 2020 | Experts and quasi-experts agree on novelty, not on quality | — | People |
| TTCW (creative-writing tests) | 10 writers, 48 stories (arXiv 2309.14556) | LLM stories pass 3–10 times fewer tests; LLM assessors not positively correlated with experts | Fiction only | LLM |
| Set-level diversity | 300 writers, 600 raters (Doshi & Hauser 2024) | Stories 10.7% more similar with an AI idea | Measured with embeddings | People with LLM |
| Surprise as a criterion | Rating study (Acar et al. 2017) | Surprise adds explained variance beyond originality and value | No comparison of techniques | People |
| Objective indicators of non-obviousness as an outcome | — | No test found | — | — |
| Operational test of transformational creativity | — | No test found | — | — |
| Contamination check on AUT, DAT, TTCT | — | No test found (closest analogue: xiehouyu riddles, accuracy gap 23.6%) | — | LLM |

## 5. Open questions / further work

- **Ranking techniques under a three-criterion definition.** Searched for rating studies of surprise. Found only Acar et al. (2017), which rates outputs and compares no techniques.
- **How sensitive fluency gains are to the unit of an idea.** Studies fix a threshold or a classifier. None reports how a technique's effect changes when the rule changes.
- **Contamination of AUT, DAT and TTCT.** No study comparing seen with new items was found. The xiehouyu design (arXiv 2607.23440) shows how one could be built.
- **Objective indicators of non-obviousness (long-felt need, failure of others, unexpected results) as an outcome of idea-generation techniques.** No study was found. The patent-side evidence covers only whether LLMs can judge non-obviousness (PANORAMA, RQ-Bench).
- **An operational test of transformational creativity.** Formalisations and arguments only.
- **Validity of expert consensus (CAT) for model output, and a human-judged benchmark of idea diversity.** Schaeffer et al. (2026) note that the original Hivemind paper collected no human baseline. No study fetched here benchmarks embedding-based diversity against matched human judgements of idea diversity.
- **The multilingual Hivemind study (arXiv 2610.16755).** It appeared in search results with a human baseline, but it was not fetched, so its figures are left out here.
- **Diversity measured against the space of feasible solutions, as in screening libraries.** No ideation study was found.
- **Out of scope for this report:** the other twelve clusters of the map (Strength of the evidence base; Boundary conditions of techniques tested on people; Systematic invention and its contested record; Curiosity, question asking and consulting people; Mechanisms and their transfer from people to models; Failure modes of model ideation; Selection and the generation–evaluation bottleneck; Computational discovery and open-ended search; Choosing a way of investigating beyond search; Trustworthiness of self-produced evidence; Collaboration, collective effects and institutional interests; Premature rejection, diagnosis and repair of ideas).

## 6. Sources

- Simonton, D. K. (2012). Taking the U.S. Patent Office criteria seriously. Creativity Research Journal 24(2–3), 97–106. [PDF](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/7/94545/files/2019/05/Taking-the-U-S-Patent-Office-Criteria-Seriously-A-Quantitative-Three-Criterion-Creativity-Definition-and-Its-Implications.pdf)
- Acar, Burnett & Cabra (2017). Ingredients of creativity: Originality and more. [ERIC EJ1146584](https://eric.ed.gov/?id=EJ1146584)
- Silvia, P. J., et al. (2008). Assessing creativity with divergent thinking tasks. [UNCG copy](https://attachments.are.na/2414892/6c2fc095d996175ca7260a9f46e39288.pdf?1531321613=)
- Girotra, Terwiesch & Ulrich (2010). Idea generation and the quality of the best idea. Management Science 56(4). [PDF](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Girotra-Terwiesch-Ulrich-(MS-2010).pdf)
- Girotra, Meincke, Terwiesch & Ulrich (2023). Ideas are dimes a dozen. [Working paper](https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf)
- Reinig & Briggs (2008). On the relationship between idea-quantity and idea-quality during ideation. [RePEc](https://ideas.repec.org/a/spr/grdene/v17y2008i5d10.1007_s10726-008-9105-2.html)
- Reinig, Briggs & Nunamaker (2007). On the measurement of ideation quality. [JMIS issue introduction](https://www.jmis-web.org/articles/124)
- Beaty, Johnson, Zeitlen & Forthmann (2022). Semantic distance and the Alternate Uses Task. [PDF](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/122043/files/2022/09/2022-Beaty-CRJ.pdf)
- Beaty & Johnson (2021). Automating creativity assessment with SemDis. [Europe PMC record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID:PMC8062332&resultType=core&format=json)
- Organisciak, Acar, Dumas & Berthiaume (2023). Beyond semantic distance. [ERIC ED629879](https://eric.ed.gov/?q=judged&ff1=subModels&id=ED629879)
- The effect of idea elaboration on the automatic assessment of idea originality (2026). [arXiv 2604.20569](https://arxiv.org/abs/2604.20569)
- Tevet & Berant. Evaluating the evaluation of diversity in natural language generation. [arXiv 2004.02990](https://arxiv.org/abs/2004.02990)
- Qiu, Hu, Ding & Underwood (2026). Revisiting LLM homogeneity through a multidimensional lens. [arXiv 2611.01549](https://arxiv.org/abs/2611.01549)
- Schaeffer, Miranda, Kazdan, Chudnovsky & Koyejo (2026). How strong is the evidence for the Artificial Hivemind? [arXiv 2609.33936](https://arxiv.org/abs/2609.33936)
- Artificial Hivemind (2025). [arXiv 2510.22954](https://arxiv.org/abs/2510.22954)
- NoveltyBench (Zhang et al. 2025). [arXiv 2504.05228](https://arxiv.org/abs/2504.05228), [HTML](https://arxiv.org/html/2504.05228)
- Meincke, Mollick & Terwiesch (2024). Prompting diverse ideas. [arXiv 2402.01727](https://arxiv.org/abs/2402.01727)
- Meincke, Nave & Terwiesch (2025). ChatGPT decreases idea diversity in brainstorming. [RePEc record](https://ideas.repec.org/a/nat/nathum/v9y2025i6d10.1038_s41562-025-02173-x.html)
- Si et al. (2024). Can LLMs generate novel research ideas? [arXiv 2409.04109](https://arxiv.org/abs/2409.04109), [HTML](https://arxiv.org/html/2409.04109v1)
- Si et al. (2025). The ideation–execution gap. [arXiv 2506.20803](https://arxiv.org/abs/2506.20803)
- Plagiarism in AI-generated research documents. [arXiv 2502.16487](https://arxiv.org/abs/2502.16487)
- ScholarEval. [arXiv 2510.16234](https://arxiv.org/abs/2510.16234)
- Sinhahajari, Majumder & Poria (2026). On the limits of LLM-as-judge for scientific novelty assessment. [arXiv 2606.12071](https://arxiv.org/abs/2606.12071), [HTML](https://arxiv.org/html/2606.12071)
- Chen et al. (2026). Ideation Arena. [arXiv 2608.29696](https://arxiv.org/abs/2608.29696)
- Rethinking creativity evaluation (EACL 2026). [arXiv 2508.05470](https://arxiv.org/abs/2508.05470)
- Lu et al. AI as Humanity's Salieri (Creativity Index). [arXiv 2410.04265](https://arxiv.org/abs/2410.04265)
- Divergent creativity in humans and large language models. [arXiv 2405.13012](https://arxiv.org/abs/2405.13012)
- Measuring creativity, one word at a time (on Olson et al. 2021). [ScienceDaily](https://www.sciencedaily.com/releases/2021/07/210727111921.htm)
- Has the creativity of large-language models peaked? [arXiv 2504.12320](https://arxiv.org/abs/2504.12320)
- Guzik, Byrge & Gilde (2023). The originality of machines: AI takes the Torrance Test. [PDF](https://static1.squarespace.com/static/69873ec29b77f94e37e88a9f/t/698bad423833b728f590a502/1770761538645/OriginalityofAI.pdf)
- Kim (2008). Meta-analyses of the relationship of creative achievement to both IQ and divergent thinking test scores. [ERIC EJ894235](https://eric.ed.gov/?id=EJ894235)
- Xiehouyu riddles, reasoning or memorization (2026). [arXiv 2607.23440](https://arxiv.org/abs/2607.23440)
- Art or Artifice? (TTCW). [arXiv 2309.14556](https://arxiv.org/abs/2309.14556)
- LAMP corpus. [arXiv 2409.14509](https://arxiv.org/abs/2409.14509)
- RLHF and diversity. [arXiv 2310.06452](https://arxiv.org/abs/2310.06452)
- Doshi & Hauser (2024), on the Science Advances study. [EurekAlert](https://www.eurekalert.org/news-releases/1050888)
- Shah, Vargas-Hernandez & Smith (2003). Metrics for measuring ideation effectiveness. [PDF](https://www.ecologylab.net/research/publications/ShahVargas-HernandezSmith2002.pdf)
- Miller et al. (2020). How should we measure creativity in design studies? [PDF](https://decode.mit.edu/assets/papers/2020_miller_creat.pdf)
- USPTO MPEP § 2141. [USPTO](https://www.uspto.gov/web/offices/pac/mpep/s2141.html)
- PANORAMA. [arXiv 2510.24774](https://arxiv.org/abs/2510.24774)
- Franceschelli & Musolesi. On the creativity of large language models. [arXiv 2304.00008](https://arxiv.org/abs/2304.00008), [PDF v5](https://arxiv.org/pdf/2304.00008v5)
- Creativity and Markov decision processes. [arXiv 2405.14966](https://arxiv.org/abs/2405.14966)
- Jordanous (2012). A standardised procedure for evaluating creative systems. [Kent repository](https://kar.kent.ac.uk/42379/1/evaluatingComputationalCreativity2.pdf)
- Runco (2023). AI can only produce artificial creativity. [Semantic Scholar record](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.yjoc.2023.100063?fields=title,abstract,year,venue,authors)
- Creativity in AI: Progresses and challenges. [arXiv 2410.17218](https://arxiv.org/abs/2410.17218)

## 7. Candidate techniques

These come from this cluster's evidence. Each one is a way of measuring that an agent could apply to its own ideas, or a rule for reading evidence about techniques.

**1. Judge ideas by the best few, not by their number or a sum of scores.**
- *Test on people:* Girotra et al. (2010), 44 students and 443 ideas. Grading by the best ideas showed hybrid groups ahead (top-5 business value 6.03 against 5.18) and showed that both structures selected their best ideas poorly. Silvia et al. (2008): Top 2 scoring was unrelated to fluency (r −.18 to .09), while summed uniqueness was not (r .35 to .67).
- *Test on LLMs:* Girotra et al. (2023) used top-decile analysis on 400 ideas: 35 of the top 40 came from GPT-4. No test of an agent applying this to its own pool was found.
- *As one instruction:* "When you compare ways of generating ideas, or report on your own, judge them by the quality of the best two or three distinct ideas, never by how many ideas there are or by a sum of scores."
- *Refuting outcome:* On held-out tasks, choosing techniques by best-idea scores gives no better tested or executed outcomes than choosing by idea count.

**2. Remove duplicates before counting (fix the unit of an idea).**
- *Test on people:* none that tests deduplication as a step. Reinig et al. (2007) show that the choice of quality metric alone flipped conclusions on one data set.
- *Test on LLMs:* Si et al. (2024) kept about 200 non-duplicates out of 4,000 seed ideas (5%) at a 0.8 cosine threshold, and the count levelled off. NoveltyBench found fewer than 3 distinct responses in 10 for frontier models.
- *As one instruction:* "Before counting ideas, merge any two that would be carried out the same way or rest on the same mechanism. Report the number of distinct ideas, and stop generating when a new batch adds few distinct ones."
- *Refuting outcome:* Distinct-idea counts after merging predict the yield of ideas that pass later tests no better than raw counts do, or the agent's merge decisions agree with human coders at chance.

**3. Check novelty against prior work, and name the reference, before calling an idea new.**
- *Test on people:* no test found of prior-art checking as a step in ideation. Patent examination (MPEP § 2141) is a procedure, not a tested intervention.
- *Test on LLMs:* 24% of 50 LLM research documents restated existing work, and plagiarism detectors missed them (arXiv 2502.16487). Judges rated model research questions more source-bound in 82–90% of 50 items (RQ-Bench). Literature-grounded evaluation covered more rubric points than baselines (ScholarEval).
- *As one instruction:* "Do not call an idea novel until you have searched for its closest prior work, named that work, and stated the difference. Say what you checked against: the literature, your own first answers, or the task's prior art."
- *Refuting outcome:* Ideas the agent labels novel after the check turn out to restate published work at the same rate as unchecked ideas (near 24%), or experts rate checked and unchecked ideas as equally novel.

**4. Never let a single LLM rating decide novelty. Compare in pairs against human-made references, at matched length, with more than one judge.**
- *Test on people:* Miller et al. (2020) found that two expert-grade novelty measures were negatively related. Si et al. (2024) found expert reviewers agreed only 56.1% of the time. Even expert judging is noisy.
- *Test on LLMs:* best LLM judge 53.3% against 56.1% among humans (Si et al. 2024). Expert–LLM agreement 22–40% against 60% expert–expert, with an 82% preference for the model's own question (RQ-Bench). Self-preference that vanished once elaboration was controlled (arXiv 2604.20569). Verdicts unstable under minor prompt changes (arXiv 2508.05470).
- *As one instruction:* "Treat any novelty rating from yourself or another model as weak evidence. Compare each idea pairwise against a known human reference of similar length, ask more than one judge, and act only where they agree."
- *Refuting outcome:* With this protocol, agreement with expert judgements rises no higher than a single standalone judge achieves.

**5. Rate value and novelty separately and keep both visible when choosing.**
- *Test on people:* Acar et al. (2017) found originality was the strongest correlate of rated creativity, and surprise added explained variance beyond originality and value.
- *Test on LLMs:* in Girotra et al. (2023), the GPT-4 top decile had higher purchase intent but lower novelty (0.35 against 0.45 for students). In Si et al. (2024), novelty went up while feasibility went down slightly (6.34 against 6.61, not significant).
- *As one instruction:* "Rate each idea separately for novelty, against a stated reference, and for value (feasibility, usefulness). Show both when choosing, and flag ideas that are high on one and low on the other."
- *Refuting outcome:* Separate ratings change neither which ideas are selected nor how the selected ideas fare, compared with a single combined score.

**6. Measure a set's diversity against categories of the solution space, not by embedding spread.**
- *Test on people:* Shah et al. (2003) score variety on a genealogy tree of physical and working principles, but did not validate it. Miller et al. (2020) found SVS novelty negatively related to CAT novelty across about 1,000 ideas.
- *Test on LLMs:* chain-of-thought gave the most diverse GPT-4 pools, measured by embeddings (Meincke et al. 2024). With AI ideas, individual stories got better while the set became 10.7% more similar (Doshi & Hauser 2024). Embedding similarity tracked human judgements of meaning at only ρ = 0.417 (Qiu et al. 2026).
- *As one instruction:* "After generating, sort your ideas by the principle or mechanism each one uses. If most share one principle, generate in the empty categories before you select."
- *Refuting outcome:* Sets widened by category coverage contain no better best idea, or the agent's category assignments disagree with human coding.

**7. When grading ideas or techniques, prefer a tested or executed outcome over rated novelty.**
- *Test on people:* human researchers carried out the ideas over more than 100 hours each, and rankings made by reading flipped on many metrics (Si et al. 2025). Divergent-thinking test scores predict real achievement only weakly (r = .216; Kim 2008).
- *Test on LLMs:* after execution, LLM ideas lost significantly more than expert ideas on every metric (p < 0.05; Si et al. 2025).
- *As one instruction:* "When choosing between ideas or methods, rank them by a cheap test you can run (code, a derivation, a check against data) before relying on how novel they read."
- *Refuting outcome:* Rankings by cheap tests predict full-execution outcomes no better than rankings by rated novelty.

**8. Do not take a human creativity-test score as evidence about an agent unless the items were new to it.**
- *Test on people:* divergent-thinking scores correlate r = .216 with achievement (Kim 2008). The DAT measures "a sliver of one type of creativity" (Olson).
- *Test on LLMs:* for AUT, DAT and TTCT, none found. The TTCT was chosen as protected from contamination by argument alone (Guzik et al. 2023). The same model and prompt range from below average to original (arXiv 2504.12320). An analogue on riddles found a 23.6% accuracy gap between seen and new items (arXiv 2607.23440).
- *As one instruction:* "Do not cite an AUT, DAT or Torrance score as evidence that a prompt or technique makes you more creative unless the test items were new to you. Test on freshly written task items instead."
- *Refuting outcome:* Model scores on newly written items match scores on published items, which would show that contamination is not inflating them.

**9. Check whether an idea is obvious (surprise or inventive step). The evidence leaves this open.**
- *Test on people:* surprise adds explained variance in creativity ratings beyond originality and value (Acar et al. 2017). Simonton's multiplicative definition is theory.
- *Test on LLMs:* on non-obviousness, experts and LLM judges agreed 22–40% of the time against 60% between experts (RQ-Bench). LLMs struggled to judge the non-obviousness of patent claims (PANORAMA). No test was found of an agent applying the check to its own ideas.
- *As one instruction:* "For each idea, name the step a competent practitioner would take next from the closest prior work. If your idea is that step, mark it obvious."
- *Refuting outcome:* The agent's obviousness labels agree with experts' at chance, or dropping ideas marked obvious raises neither expert-rated novelty nor executed value.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster run of a discovery map; the cluster's twelve questions bounded the pass -->
<!-- COMPLETE -->
