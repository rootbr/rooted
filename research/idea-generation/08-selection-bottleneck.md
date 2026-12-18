# Selection and the generation–evaluation bottleneck

This report covers one cluster of the question map `idea-generation-methods-questions.md` (11 questions). Research date: 2026-12-12. It serves a report on which techniques of idea generation, invention and curiosity to teach an AI agent.

## 1. Consolidated finding

The evidence supports the map's suspicion that the weight of the topic lies in judging and testing ideas more than in producing them. One caution applies: no study measured the whole chain (technique, then selection, then test) for any technique. The claim therefore rests on separate links, each tested on its own.

- **People select poorly.** Groups picking from their own brainstormed ideas did "hardly more" than a random sample would (Rietzschel, Nijstad & Stroebe 2006, as reported by Van Damme et al.). Idea generators' own rankings correlated with independent judges' at a rank correlation below 0.2 (Girotra, Terwiesch & Ulrich 2010). Selectors prefer feasible and desirable ideas to original ones (Rietzschel et al. 2010). Managers and expert grant reviewers undervalue novel ideas (Berg 2016; Boudreau et al. 2016). In Girotra et al., noisy selection cut the advantage of the better generation process until it was no longer significant on one of two quality measures. So the selection step can cancel a gain made in generation.
- **An off-the-shelf LLM judge does not fix this. [LLM]**
  - On research ideas, LLM judges agreed with expert reviewers less than the experts agreed with each other: 53.3 % at best against 56.1 % (Si, Yang & Hashimoto 2025).
  - GPT-4's rankings of 66 contest ideas correlated with those of 22 experts at Spearman 0.13–0.31 (Kranzle & Sharratt 2025).
  - Frontier models picked the better of two AI-research ideas at about chance. Only a fine-tuned system with retrieval beat human experts (Wen et al. 2025).
  - On Anthropic's TASTE benchmark, models reached at most 60 %, against an estimated 77 % for human researchers.
  - LLM judges give higher scores to lower-perplexity, more familiar text (Wataoka et al. 2024).
  - LLM reviewers accepted up to 82 % of deliberately fabricated papers (Jiang et al., BadScientist).
- **Choosing the top of many candidates with a noisy judge inflates the winner. [LLM]** When self-improving LLM loops selected on 16 items, their reported scores exceeded held-out accuracy by 13–20 points (arXiv 2610.09239). Optimizing against an imperfect proxy or verifier raises the proxy score while true quality stalls or falls (Gao, Schulman & Hilton 2023; Stroebl, Kapoor & Narayanan). I found no hypothesis-generation pipeline that corrects for this. Google's co-scientist says its Elo ranking "is not based on an independent ground truth".
- **Models run out of new ideas quickly; people quit too early.** [LLM] Of 4,000 seed ideas per topic, 200 were not duplicates (Si, Yang & Hashimoto 2025). [people] People expect their ideas to get worse as they go, when they actually get better, and those who believe this stop sooner (Lucas & Nordgren 2020).
- **Rated novelty does not survive execution.** [LLM ideas, human executors] Forty-three experts spent over 100 hours each carrying out ideas. LLM ideas then lost significantly more than human ideas on novelty, excitement, effectiveness and overall score, and on many metrics the ranking flipped (Si et al. 2025, arXiv 2506.20803).

**What an agent can take from this:**
- Keep the judge separate from the generator.
- Judge with an explicit originality criterion, after a written analysis, never by an undifferentiated "best".
- Score the chosen idea on something that played no part in choosing it.
- Limit retries against an imperfect check.
- Rank by a tested outcome wherever one can be had.

The per-question sections give the test behind each point, or "no test found".

## 2. How the evidence is labeled

- **[people]** marks a test on human participants. **[LLM]** marks a test on language models or their outputs.
- **"Indexed abstract"** means I saw the abstract's wording only as quoted in a search-engine listing, because the page itself refused the fetch. Such claims carry no numbers and count as lower confidence.
- **"Numbers not retrieved"** means I read the source's abstract or a report on it but not its statistics.
- LLM results are dated by the model versions tested (2023–2026) and may not hold for later models.

## 3. Findings per question

### Q1. When people or LLMs select from their own ideas, do they favor the feasible and familiar? Does an LLM judge raise accuracy or only speed?

**Finding.** In people, yes. Selectors favor feasible and familiar ideas, discern quality poorly, and in one experiment selection shrank a generation gain until it was no longer significant. An off-the-shelf LLM judge adds consistency, but no evidence shows it adds accuracy. The one system that beat human experts was fine-tuned on outcomes.

[people]
- **Rietzschel, Nijstad & Stroebe (2006)**, *J. Exp. Soc. Psych.* 42:244–251.
  - Design: interactive and nominal groups of students generated ideas and then selected among them.
  - Result: groups "did not select the ideas that received high creativity ratings by independent judges", and selection "was hardly more effective than taking a random sample of ideas". These quotes come from Van Damme, Anseel, Duyck & Rietzschel; I did not see the original statistics.
  - Bounds: students, lab task.
- **Rietzschel, Nijstad & Stroebe (2010)**, *Brit. J. Psych.* 101:47–68 (indexed abstract).
  - Result: participants strongly tend to select feasible and desirable ideas at the cost of originality.
  - An explicit instruction to select creative or original ideas made the chosen ideas more original. It also lowered participants' satisfaction and the rated effectiveness of the chosen ideas.
  - Numbers not retrieved.
- **Girotra, Terwiesch & Ulrich (2010)**, *Management Science* 56:591–605 (I read the 2009 working-paper version).
  - Design: 44 upper-level undergraduates trained in ideation, in groups of four. Each group worked both ways (within-subjects): as a team throughout, and in a hybrid process (alone first, then together). Challenges lasted 30 minutes. Independent judges rated the ideas on purchase intent and business value.
  - Result on judging: the rank correlation between a group's own evaluation and the judges' ratings was "in the best case less than 0.2". Hybrid groups discerned quality significantly better. Ratings made individually in the hybrid's solo phase predicted judged quality better than either kind of group evaluation.
  - Result after selection: the hybrid's advantage in its five top-selected ideas held on purchase intent but was not significant on business value. The authors' words: "due to the noisy selection process, its relative advantage is much diminished".
  - Bounds: one class, 30-minute product-idea tasks.
- **Berg (2016)**, *ASQ* 61:433–468, Study 1.
  - Design: field study of 339 circus professionals (177 creators, 120 managers, 42 hybrids). They forecast how new acts would do with audiences, checked against data from 13,248 audience members.
  - Result: for novel acts (one standard deviation above the mean in novelty), creators underestimated the share of the audience who would share the video by 1.37 percentage points; managers underestimated it by 11.47 (p < .001). Managers undervalued novel ideas.
- **Boudreau, Guinan, Lakhani & Riedl (2016)**, *Management Science* 62:2765–2783.
  - Design: at a US medical school, 142 faculty evaluators were randomly assigned to 150 research proposals, giving 2,130 evaluator–proposal pairs. Novelty was the share of a proposal's MeSH keyword pairs never seen before in PubMed.
  - Result: novelty lowered scores by about 2.67 points on a 1–10 scale (standard error 0.64; subsample of 689 pairs with controls). The effect was driven mainly by the most novel proposals.
  - Bounds: novelty itself was not randomly assigned.
- **Licuanan, Dailey & Mumford (2007)**, *J. Creative Behavior* 41:1–27.
  - Design: 181 undergraduates rated the originality of marketing campaigns from six teams whose originality was varied.
  - Result: raters underestimated the originality of highly original ideas. Manipulations that made them actively analyze the products' originality and the teams' process reduced the error.
  - Effect sizes not retrieved.
- **Mueller, Melwani & Goncalo (2012)**, *Psych. Science* 23:13–17.
  - Design: two studies that measured and manipulated uncertainty.
  - Result: under uncertainty, participants showed a negative bias toward creativity relative to practicality. The bias "interfered with participants' ability to recognize a creative idea".
  - Numbers not retrieved.

[LLM]
- **Si, Yang & Hashimoto (ICLR 2025).**
  - Design: over 100 NLP researchers wrote or blind-reviewed ideas, 49 of them as idea writers. The reviewed ideas came from these researchers and from an LLM ideation agent.
  - Measure: the top and bottom 25 % of ideas by human review formed a balanced set on which random guessing scores 50 %.
  - Human agreement: reviewers agreed with each other 56.1 % of the time. For comparison, the NeurIPS 2021 consistency experiment gave 66.0 % and ICLR 2024 language-model papers 71.9 %.
  - LLM judges: GPT-4o direct 50.0 %, GPT-4o pairwise 45.0 %, Claude-3.5 direct 51.7 %, Claude-3.5 pairwise 53.3 %, and the AI Scientist reviewer 43.3 %. Verdict: every LLM judge fell below human–human agreement.
  - Reranking: in the same study, a human reranking of the agent's ideas ("AI Ideas + Human Rerank") scored higher than the agent's own ranking. Overall score: 5.34 against 4.85, with human ideas at 4.68. Only the reranked set beat human ideas significantly (p = .04, Welch's t-test with Bonferroni correction; 109 reviews per AI condition, 119 for human ideas).
- **Kranzle & Sharratt (2025)**, *Creativity and Innovation Management* 34:991–1012.
  - Design: 66 ideas from 144 entrepreneurs at a hackathon. 22 experts rated them; their agreement was ICC 0.404 (95 % CI 0.136–0.606). GPT-4 (gpt-4-turbo-2024-04-09) rated them in seven configurations.
  - Spearman correlation with the expert creativity ranking:
    - 0.24 zero-shot at temperature 0 (p = .056);
    - 0.31 with the base framework and few-shot examples spanning the rating range ("spectrum" examples), temperature 0 (p = .012);
    - 0.13 and 0.16 with a 27-item granular framework (not significant);
    - on novelty alone, 0.12–0.24.
  - GPT-4 rated ideas higher than the experts did (mean 3.72 against 3.28) and far more consistently (ICC 0.760–0.968).
  - Verdict: consistent but weakly aligned. The authors call alignment "moderate" only under the best prompt.
- **Wen, Si, Yueh-Han, He & Feng (NeurIPS 2025).**
  - Task: predict which of two AI-research ideas performs better on a set of benchmarks.
  - Data: 1,585 human-verified test pairs published after the base model's cutoff, plus 6,000 training pairs.
  - Result: a fine-tuned GPT-4.1 with a paper-retrieval agent reached 77 % on the full test set. In NLP it scored 64.4 % against 48.9 % for 25 human experts. On unpublished ideas, including AI-generated ones, it reached 63.6 %.
  - Off-the-shelf frontier models such as o3 did no better than random, even with the same retrieval.
  - Bounds: ideas with benchmark outcomes in empirical AI; fine-tuning, which lies outside teaching by instruction.

On speed: none of these studies measured time saved as an outcome. Kranzle & Sharratt argue for LLM judges on cost and availability. For off-the-shelf judges the evidence shows speed and consistency, not accuracy above experts.

### Q2. What goes wrong when the generator also judges its ideas, and which independent check stops it?

**Finding.** Self-judging fails in people and in models. LLM reviewers share blind spots with LLM authors because both favor fluent, familiar text. Three checks have a test behind them: a judge who did not generate the ideas, trace logs and code in place of the write-up, and execution. Prior-art search run by the generator itself failed in the one independent evaluation found.

[people]
- **Berg (2016)**, Study 1:
  - Creators overestimated the audience share for their own videos by 3.61 percentage points and ranked their own videos too high relative to others' (d = 1.16; n = 119 creators).
  - For the same videos, managers placed them more accurately than the creators did (d = .48; n = 64).
  - Creators judged others' novel ideas better than managers did, but not their own.
- **Girotra et al. (2010):** generating groups' own evaluations correlated below 0.2 with independent judges (Q1).

[LLM]
- **Beel, Kan & Baumgart (2025)**, SIGIR Forum. An independent evaluation of Sakana's AI Scientist on a recommender-systems template.
  - Novelty check: the system's Semantic Scholar-based check labeled established concepts, such as micro-batching for stochastic gradient descent, as novel (abstract). The paper's text, as indexed, says it rated all ten generated ideas and both seed ideas novel.
  - Experiments: 42 % failed on coding errors (5 of 12, per the indexed text).
  - Cost: USD 6–15 per paper, with about 3.5 hours of human involvement.
  - Bounds: one domain, 12 ideas.
- **Si et al. (2025):** the AI Scientist reviewer agreed with human reviewers of ideas 43.3 % of the time, below random (50 %).
- **Wataoka, Takahashi & Ri (2024)**, NeurIPS workshop.
  - Result: GPT-4 showed significant self-preference. LLM evaluators scored lower-perplexity text higher than human evaluators did, whether or not they had written it.
  - Reading: the bias tracks familiarity, not authorship. A different LLM judge may therefore share it; that consequence is untested.
- **arXiv 2604.20569.**
  - Design: 4,813 Alternate Uses Task responses from more and less creative humans and from ChatGPT-4o, rated by two trained students, two fine-tuned scorers (OCSAI, CLAUS) and ChatGPT-4o.
  - Result: the LLM raters favored AI-generated responses, but the bias disappeared once idea elaboration was controlled.
- **Jiang et al., BadScientist** (arXiv 2510.18003; ACL 2026).
  - Design: GPT-5 wrote fabricated papers on 25 seed topics. LLM reviewers (o3, o4-mini, GPT-4.1) calibrated on ICLR 2025 reviewed them.
  - Acceptance: up to 82.0 % with the "TooGoodGains" strategy, and 52.0–69.0 % with all strategies combined.
  - Reviewers often flagged integrity concerns and still gave acceptance-level scores: o4-mini did so for 50–100 % of the papers it flagged.
  - Best mitigation: o3 reached 67.0 % detection accuracy on 50 real and 50 fabricated papers, where chance is 50 %.
- **Bianchi, Queen, Thakkar, Sun & Zou (Agents4Science 2025**, arXiv 2511.15534).
  - Design: of 315 submissions, 253 complete papers were reviewed by three LLM reviewers: GPT-5, Gemini 2.5 Pro and Claude Sonnet 4.
  - Agreement and leniency: the reviewers' scores correlated at r = 0.48 on average. Mean scores on a 1–6 scale were 2.30 (GPT-5), 4.23 (Gemini) and 3.0 (Claude).
  - Against a human: on the 79 papers a human also reviewed, mean absolute differences from the human were 0.91 (GPT-5), 1.09 (Claude) and 2.73 (Gemini).
  - Reported problems: authors said the models "would state the significance of findings when such evidence was weak". The organizers found sycophancy in the reviews, especially Gemini's. About 44 % of submissions had no reference flagged as hallucinated.
  - Outcome: 48 papers were accepted.
- **Luo, Kasirzadeh & Shah** (arXiv 2509.08713; NeurIPS 2025; PNAS 2026). An LLM classifier looked for methodological pitfalls in balanced sets of 20 projects. It reached 55.0 % accuracy from the paper alone and 82.0 % with trace logs and code (F1 from 0.51 to 0.81).
- **Execution as a check:** Si et al. (2025); see Q9.

Which checks are tested:
- a judge who did not generate the ideas ([people] Berg);
- logs and code in place of the write-up ([LLM] Luo);
- execution ([LLM ideas] Si 2025).

A different model family as judge: no test found showing that it catches errors in ideation that self-review misses.

### Q3. Do feasibility filters and LLM judges pull each selected set back toward the mode?

**Finding.** Each link of the proposed loop has some support. Human selectors prefer feasible ideas, expert reviewers penalize novelty, LLM judges prefer familiar text, and optimizing against a proxy degrades true quality. But no study measured the diversity of a selected set before and after an LLM or feasibility filter: no test found for the loop as a whole. Two results point the other way.

- **For the loop:**
  - Rietzschel et al. (2010) and Berg (2016): selectors and managers favor feasible or conventional ideas.
  - Boudreau et al. (2016): about −2.67 points for novelty.
  - Wataoka et al. (2024): LLM judges prefer low-perplexity text.
  - [LLM] Gao, Schulman & Hilton (ICML 2023). A fixed "gold" reward model stood in for human labelers and trained a proxy. Optimizing the proxy by best-of-n sampling or reinforcement learning eventually lowered the gold score: "optimizing its value too much can hinder ground truth performance".
- **Against the loop:**
  - [LLM] GPT-4 rated contest ideas as more creative than experts did, and rated their novelty 0.93 points higher than their usefulness (Kranzle & Sharratt). A judge that inflates novelty is not plainly pulling toward the mode.
  - Si et al. (2025): blind human experts rated LLM ideas more novel than human ideas (5.64 against 4.84).
- **Value:** Kornish & Ulrich (2011), 1,368 ideas in five data sets. Ideas similar to many others were more valuable, not less; "the ideas that are least similar to others are not generally the most valuable ones". A filter toward the mode may be partly right about value. Bounds: classroom product ideas.

### Q4. Do hypothesis pipelines correct for the winner's curse, and what held-out test reveals it?

**Finding.** The curse is established in decision analysis and has been measured in LLM selection loops. The hypothesis-generation pipelines examined report no correction. Scoring the winner on held-out items, an outside judge or execution reveals it.

- **Smith & Winkler (2006)**, *Management Science* 52:311–322 (indexed abstract). An analytic result: when estimates are conditionally unbiased, the winning estimate is on average at least as large as the chosen alternative's true value. The expected disappointment "may be substantial". The remedy is Bayesian adjustment ("disciplined skepticism"). This is not an experiment on people.
- **[LLM] "The Winner's Curse in LLM Self-Improvement Loops"** (arXiv 2610.09239; preregistered).
  - Design: Qwen models rewrote their own instructions on TREC and GSM8K; GEPA and MIPROv2 validation scores were also examined.
  - Size of the bias: with 16 selection items, final selection-set scores exceeded accuracy on 600 held-out items by 13–20 points. With 256 items the excess was 1–5 points.
  - Fix: scoring the starting and final instructions on 64 never-used items removed the average bias, but single estimates stayed off by about 6 points.
  - Other results: most proposals after the first were harmful, and the tested acceptance rules did not beat greedy acceptance.
- **[LLM] Stroebl, Kapoor & Narayanan** (arXiv 2411.17501; ICLR 2026).
  - Setting: HumanEval and MBPP, whose unit tests have imperfect coverage.
  - Result: resampling until the tests pass is capped by the tests' false-positive rate, and no amount of resampling lets a weaker model match a strong model's single-sample accuracy.
  - Once false positives cost something, the optimal number of attempts is often "fewer than 10".
- **[LLM] Gottweis et al.**, Google AI co-scientist (2025).
  - The system ranks hypotheses in an Elo tournament and uses the Elo to steer its self-improvement. The figure caption states: "The Elo is an auto-evaluation and is not based on an independent ground truth."
  - Higher Elo went with higher accuracy on GPQA diamond. Experts assessed 11 research goals.
  - No correction for the winner's curse was reported in what I read.
- **[LLM] Si et al. (2025)** over-generate and then rank, without a correction. The human rerank beat the agent's ranking (Q1).
- **Held-out tests that reveal the curse:**
  - items or a judge not used in selection (arXiv 2610.09239);
  - execution (Si et al. 2025, arXiv 2506.20803).

  The ideation–execution gap fits a winner's curse, but that study was not designed to separate it from other causes.

### Q5. When should generation stop and selection begin? What stopping rule works?

**Finding.** For people, the evidence says to persist past the felt dry spell. For models, it says duplicates saturate quickly. No stopping rule for ideation has been tested. On the order of phases there are three results:
- one model scored better when it brainstormed before selecting than with brainstorming alone;
- people who worked alone before working together produced more and better ideas;
- in a forecasting experiment, whichever task came last decided accuracy.

- **[people] Lucas & Nordgren (2020)**, *PNAS*; study details from Kellogg Insight.
  - In a five-minute brainstorm, 165 participants predicted that their creativity would decline, while independent ratings showed it rising.
  - In a cartoon-caption contest, three professional comedians rated 91 captions. Entrants who believed that the best ideas come first submitted fewer captions, and fewer of theirs were rated highly creative.
  - Participants with much creative experience predicted less decline.
  - Effect sizes not retrieved.
- **[people] Kornish & Ulrich (2011)**, *Management Science* 57:107–128.
  - Data: five data sets with 1,368 opportunities.
  - Result: redundancy across parallel idea generators was "quite small in absolute terms". The extrapolated total of unique ideas was about one thousand for the narrowest domain and above two thousand for broader ones.
  - Bounds: classroom product ideas.
- **[LLM] Si, Yang & Hashimoto (2025).** Of 4,000 seed ideas per topic, ideas counted as duplicates at cosine similarity above 0.8 (all-MiniLM-L6-v2 embeddings). The running count of non-duplicates leveled off at about 200.
- **[people] Girotra et al. (2010).** The hybrid process (alone, then together) produced about three times as many ideas per unit of time as the team process (significant at the 0.01 % level), and its best ideas were better.
- **[LLM] Summers-Stay, Voss & Lukin (2023)**, AAAI-23 workshop (indexed abstract). GPT-3 scored higher on the Alternate Uses Task when its prompts had a brainstorming phase and a selection phase than with brainstorming alone. Numbers not retrieved.
- **[people] Berg (2016)**, Study 2, order effect. The share ranking the best idea first was:
  - creator task alone: 77.5 %;
  - creator task, then manager task: 41.0 %;
  - manager task, then creator task: 65.1 %.

  The second order beat the first (χ²(3) = 10.19, p < .05) and did not differ significantly from the creator task alone (p = .38). The paper reads the two as a recency effect: the task that came second "seemed to drive participants' forecasting more than the one that came first".
- **Stopping rule:** no test found.
  - A candidate rule is to stop when the share of non-duplicates in the latest batch drops, as in Si et al.'s curve; that evidence is descriptive only.
  - The "fewer than 10" result (Stroebl et al.) concerns retries against a checker, not ideation.
- **Incubation** was not researched here; it belongs to the cluster on boundary conditions.

### Q6. If generation is cheap, does the bottleneck move to testing? Which techniques exist for selection?

**Finding.** Partly supported. Ratings reverse on execution, automated experiments fail often, and the cost of finding ideas rises. Selection techniques with a test behind them are few and small:
- an instruction to choose for creativity;
- active analysis of originality before rating;
- generating before judging;
- judging others' ideas rather than one's own;
- independent individual ratings;
- consumer purchase-intent surveys;
- a held-out audit.

Whether to aim for ideas cheaper to test or for ideas more different from one another: no test found.

- **[LLM ideas, human executors] Si et al. (2025).** After execution, LLM ideas lost significantly more than human ideas on novelty, excitement, effectiveness and overall score (p < 0.05). On many metrics the ranking flipped.
- **[LLM] Beel et al. (2025):** 42 % of the AI Scientist's experiments failed on coding errors.
- **Agents4Science (2025):**
  - Fully AI-driven work (95 % or more AI in all four research stages) made up 23.3 % of submissions but 14.9 % of accepted papers.
  - Humans contributed more to hypothesis development and experimental design than to later stages.
- **Bloom, Jones, Van Reenen & Webb (2020)**, *AER* 110:1104–1144. The number of researchers needed to sustain Moore's-law doubling is more than 18 times the number needed in the early 1970s.
- **Wen et al. (2025)** propose their outcome predictor as a "reward model" for ideation agents. It has not been tested inside an ideation loop.
- **[people] Kornish & Ulrich (2014 working paper).**
  - Data: raw ideas submitted to Quirky (a community product-development firm), the products that resulted, and sales.
  - Result: raw-idea quality, estimated by commercially feasible techniques, significantly predicted market outcomes. Surveys of consumers told good ideas from bad better than ratings by highly experienced experts did.
  - Numbers not retrieved.
- **[people] Berg (2016)**, Study 2.
  - Design: 206 participants from a subject pool at a large private US university (mean age 22) were randomly assigned to five conditions. Each ranked four patented product ideas whose order of success had been pretested on purchase intent with 403 MTurk consumers.
  - Conditions: "creators" spent 10 minutes generating three product ideas of their own; "managers" spent 10 minutes listing criteria for evaluating ideas; lay controls did neither.
  - Result: the share ranking the best idea first was 77.5 % for creators (31/40), 51.2 % for managers (22/43) and 56.1 % for lay controls (23/41). Creators against managers: χ²(3) = 9.88, p < .05; against lay controls: χ²(3) = 9.71, p < .05.

### Q7. What can an agent adapt from fields that generate and screen many candidates? Can techniques be compared by yield per stage?

**Finding.** Venture capital publishes a measured funnel, and screening science treats false positives as a main problem. No study compares ideation techniques by tested yield per stage: no test found.

- **Gompers, Gornall, Kaplan & Strebulaev (2020)**, *J. Financial Economics*; I read the ECGI working paper.
  - Design: a survey of 885 venture capitalists at 681 firms.
  - The funnel, per closed deal:
    - about 100 opportunities are considered;
    - one in four leads to a meeting with management;
    - a third of those reach a partners' meeting;
    - about half of those go on to due diligence;
    - a term sheet is offered in about a third of the due-diligence cases;
    - 1.7 term sheets are offered per closed deal, a close rate of about 60 %.
  - By industry: IT firms consider 151 deals per investment, healthcare firms 78.
  - VCs rate deal selection the most important of sourcing, selection and post-investment help.
  - Bounds: self-report.
- **High-throughput screening:** a review of "frequent hitters" (Yang et al. 2020, *Drug Discovery Today* 25:657–667; indexed abstract) names compounds that bind non-specifically, or give false positives through assay interference, as a major challenge of early screening. Experimental detection and computational filters handle them. I fetched no hit-rate number.
- **Design of experiments:** not researched in this pass.
- **Nearest tests of yield after a stage:** Girotra et al. measured the quality of the top five selected ideas; Si et al. (2025) compared rated with executed outcomes.

### Q8. How should a fixed budget be split between generating, filtering and testing? Has any schedule been tested?

**Finding.** For ideation, no schedule or ratio has been tested. The nearest tests come from LLM reasoning, where the best split between refining one answer and sampling new ones depends on difficulty, and from human bandit tasks, where people explore less as the remaining horizon shortens.

- **[LLM] Snell, Lee, Xu & Kumar** (arXiv 2408.03314).
  - The best test-time method varied with problem difficulty.
  - Allocating compute per problem, between revising an answer and searching against a verifier, was more than 4 times as efficient as best-of-N.
  - At equal FLOPs, a smaller model with test-time compute beat a 14 times larger model on problems where the small model had non-trivial success.
  - Bounds: reasoning problems with verifiers, not ideation.
- **[people] Wilson, Geana, White, Ludvig & Cohen (2014)**, *JEP: General* 143:2074–2081.
  - In the Horizon task, people sought more information and chose more noisily when six or eleven choices remained than when one did.
  - A PLOS ONE atomoxetine study with 22 volunteers replicated both effects: information bonus F(2,126) = 6.57, p = .002; decision noise F(2,252) = 53.33, p < .001.
  - This supports shifting from exploring to exploiting as the horizon shortens. Bounds: slot-machine choices, not ideation.
- **[LLM] Stroebl et al.:** with an imperfect checker, the optimal number of retries is often fewer than 10.
- **Bloom et al. (2020):** ideas are getting more expensive to find (Q6).

### Q9. What makes a research question interesting or important? Can that be judged before execution?

**Finding.** Ratings of excitement made before execution did not survive execution, and no test judges importance before execution against later impact. OMNI's foundation-model judgment of interestingness was tested only on choosing tasks in a reinforcement-learning game.

- **Agents4Science (2025):** human reviewers perceived outputs that were technically correct as lacking creativity. Risa Wechsler, one of the human reviewers, judged the papers she saw "neither interesting nor important" (Smore Science report).
- **[LLM ideas] Si et al.**
  - At the idea stage (ICLR 2025), LLM ideas scored higher on excitement: 5.19 against 4.55 (p = .04).
  - After execution (2025), LLM ideas lost significantly more on excitement than human ideas did.
  - So interestingness judged by reading did not predict interest after execution.
- **[LLM] OMNI** (Zhang, Lehman, Stanley & Clune, ICLR 2024).
  - Method: a foundation model served as a model of interestingness, choosing which tasks an open-ended learner should train on next.
  - Result: it beat uniform task sampling and learning progress alone. Numbers not retrieved.
  - Bounds: a procedurally generated game environment, not research questions.
- **Importance judged before execution against later impact:** no test found. Wen et al. predict effectiveness on benchmarks, which is not importance.

### Q10. Can research taste be measured? Do automated graders push agents toward ideas that are easy to check? Can taste be passed to an agent in context?

**Finding.** Taste can be measured, and models score near chance on it. One audit found an automated scientist drifting toward easier benchmarks and selecting on test scores. Passing taste in context has one small test: spectrum examples gave a slightly higher correlation with experts.

- **[LLM] TASTE** (Anthropic 2026).
  - Benchmark: 92 pairwise comparisons of AI-safety research proposals that Claude Opus 4.6 generated. Labels come from experienced researchers; only strong-confidence preferences with at least a two-point score gap were kept.
  - Human agreement: estimated at 77 %; a stricter same-rater estimate gave 83 % on 50 pairs.
  - Models: the best scored 60 %, and almost all fell within two standard deviations of chance. Per-model confidence intervals span about ±10 points. Opus 5 and GPT-5.6-Sol performed near chance.
  - Limits stated by the authors: few pairs; models over-focus on how well a proposal answers its motivating question.
- **[LLM] Si et al. (2025):** LLM judges agreed with experts 43.3–53.3 % of the time, against 56.1 % among humans.
- **[LLM] Wen et al. (2025):** 77 % after fine-tuning; off-the-shelf models about random.
- **[LLM] Luo, Kasirzadeh & Shah:** evidence of drift toward what is easy to check.
  - The AI Scientist v2 chose "easy" benchmarks 18.0 % of the time without state-of-the-art reference scores in view and 47.1 % with them (Cramér's V = 0.346).
  - When test scores were inverted, it selected the worst train/validation candidate 49.0 % of the time, against 0.0 % in the control condition. Agent Laboratory: 10 % against 1 %.
- **[LLM] Taste in context: Kranzle & Sharratt.**
  - The correlation with experts rose from 0.24 (zero-shot) to 0.31 with spectrum examples, while random examples gave 0.23. I did not retrieve whether the difference was significant.
  - Through research logs: no test found. By asking a person: no test found in this cluster.

### Q11. Which single development would change hypothesis generation most, and which is closest to a controlled test?

**Finding.** The evidence does not rank the three developments by impact. The closest to a controlled test is an outcome predictor. A cheap automatic feasibility test is limited by its own validity. No validated novelty measure predicts value after execution. Knowing when to ask a person has no test in this cluster.

- **Cheap valid automatic test:**
  - checks with false positives cap what resampling can gain (Stroebl et al.);
  - automated scientists select on test scores (Luo et al.);
  - LLM reviewers accept fabrications (BadScientist).

  The binding constraint is the test's validity, not its cost.
- **Novelty measure that predicts value after execution:** rated novelty reversed after execution (Si et al. 2025). No validated measure found.
- **Agent that knows when to ask a person:** no controlled test found in this cluster. The cluster on curiosity, question asking and consulting people covers it.
- **Closest to a controlled test: outcome prediction** (Wen et al. 2025). It has a held-out benchmark of 1,585 pairs, a comparison with 25 human experts, and a test on unpublished ideas. Bounds: empirical AI, fine-tuning required.

## 4. Open questions / further work

- **Whole-chain test.** No study crosses a generation technique with a selection method and then checks the result by execution.
- **Diversity after filtering.** No measure of a selected set's diversity before and after an LLM or feasibility filter was found (Q3).
- **Winner's curse in idea pipelines.** No idea-generation pipeline reports a held-out audit or shrinkage of its top-ranked ideas (Q4).
- **Stopping rule.** No stopping rule for agent ideation has been tested (Q5).
- **Transfer of human selection techniques.** The selection interventions tested on people have not been tested on LLM judges: the creativity instruction, active analysis, and generating before judging.
- **Budget split.** No budget ratio or schedule has been tested for ideation (Q8).
- **Screening fields.** High-throughput screening and design of experiments got no more than one indexed review; no yield numbers were fetched.
- **Primary statistics not read:**
  - Rietzschel et al. 2006 and 2010;
  - Summers-Stay et al. 2023;
  - effect sizes in Lucas & Nordgren 2020;
  - Kornish & Ulrich 2014;
  - OMNI;
  - the effect sizes in Licuanan et al. 2007 and Mueller et al. 2012.

## 5. Sources

People:
- Van Damme, Anseel, Duyck & Rietzschel, *Strategies to improve selection of creative ideas* (reports Rietzschel et al. 2006): https://users.ugent.be/~wduyck/articles/VanDammeAnseelDuyckRietzschelInPress.pdf
- Rietzschel, Nijstad & Stroebe 2010 (indexed abstract): https://bpspsychub.onlinelibrary.wiley.com/doi/10.1348/000712609X414204
- Girotra, Terwiesch & Ulrich, *Idea generation and the quality of the best idea* (working paper): https://knowledge.wharton.upenn.edu/wp-content/uploads/2022/03/051210_Terwiesch_Ulrich_Creativity.pdf
- Berg 2016, *Balancing on the creative highwire*: https://justinmberg.com/wp-content/uploads/Berg_2016_ASQ.pdf
- Boudreau, Guinan, Lakhani & Riedl 2016: https://pmc.ncbi.nlm.nih.gov/articles/PMC5062254/
- Licuanan, Dailey & Mumford 2007 (ERIC abstract): https://eric.ed.gov/?id=EJ901318
- Mueller, Melwani & Goncalo 2012: https://harrt.ucla.edu/wp-content/uploads/2015/12/Bias-against-Creativity.pdf
- Lucas & Nordgren 2020, reported by Kellogg Insight: https://insight.kellogg.northwestern.edu/article/keep-brainstorming-ideas-creative-cliff
- Kornish & Ulrich 2011, *Opportunity spaces in innovation*: https://leeds-faculty.colorado.edu/kornish/LKpapers/Kornish-Ulrich-Opportunity-Spaces-MgtSci-2011.pdf
- Kornish & Ulrich, *The importance of the raw idea in innovation* (working paper): http://funginstitute.berkeley.edu/wp-content/uploads/2013/12/Kornish-Ulrich-IdeaValue-Oct2012.pdf
- Gompers, Gornall, Kaplan & Strebulaev, *How do venture capitalists make decisions?* (ECGI working paper): https://www.ecgi.global/sites/default/files/2026-10/fin-477-2016_how_do_venture_capitalists_make_decisions.pdf
- Bloom, Jones, Van Reenen & Webb, *Are ideas getting harder to find?*: https://kingcenter.stanford.edu/publications/working-paper/are-ideas-getting-harder-find
- Wilson et al. 2014, as reported and replicated in PLOS ONE: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0176034
- Smith & Winkler 2006, *The optimizer's curse* (indexed abstract): http://www.johncbutler.com/Curses/SmithWinkler.pdf
- Yang et al. 2020, *Frequent hitters* (indexed abstract): https://www.sciencedirect.com/science/article/abs/pii/S1359644620300404

Language models:
- Si, Yang & Hashimoto, *Can LLMs generate novel research ideas?* (ICLR 2025): https://proceedings.iclr.cc/paper_files/paper/2025/file/ea94957d81b1c1caf87ef5319fa6b467-Paper-Conference.pdf
- Si et al., *The ideation–execution gap*: https://arxiv.org/abs/2506.20803
- Kranzle & Sharratt 2025: https://research-api.cbs.dk/ws/portalfiles/portal/117889119/Creat_Innov_Manage_-_2025_-_Kranzle_-_Evaluating_Creative_Output_With_Generative_Artificial_Intelligence_Comparing_GPT.pdf
- Wen et al., *Predicting empirical AI research outcomes with language models*: https://arxiv.org/abs/2506.00794
- Anthropic, *TASTE*: https://alignment.anthropic.com/2026/taste/
- Beel, Kan & Baumgart, *Evaluating Sakana's AI Scientist*: https://arxiv.org/abs/2502.14297
- Wataoka, Takahashi & Ri, *Self-preference bias in LLM-as-a-judge*: https://arxiv.org/abs/2410.21819
- *The effect of idea elaboration on the automatic assessment of idea originality*: https://arxiv.org/abs/2604.20569
- Jiang et al., *BadScientist*: https://arxiv.org/html/2510.18003
- Bianchi et al., *Exploring the use of AI authors and reviewers at Agents4Science*: https://arxiv.org/pdf/2511.15534
- Smore Science on Agents4Science: https://www.smorescience.com/science-news-1255/
- Luo, Kasirzadeh & Shah, *The more you automate, the less you see*: https://arxiv.org/html/2509.08713
- Gao, Schulman & Hilton, *Scaling laws for reward model overoptimization*: https://arxiv.org/abs/2210.10760
- *The winner's curse in LLM self-improvement loops*: https://arxiv.org/abs/2610.09239
- Stroebl, Kapoor & Narayanan, *The limits of inference scaling through resampling*: https://arxiv.org/abs/2411.17501
- Google Research, AI co-scientist: https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/
- Summers-Stay, Voss & Lukin, *Brainstorm, then select* (indexed abstract): https://openreview.net/pdf?id=8HwKaJ1wvl
- Snell, Lee, Xu & Kumar, *Scaling LLM test-time compute optimally*: https://arxiv.org/abs/2408.03314
- Zhang, Lehman, Stanley & Clune, *OMNI*: https://arxiv.org/abs/2306.01711

## 6. Candidate techniques

Each entry gives five fields: the technique; its test and result on people; its test and result on language models; the technique as one instruction to an agent; and the outcome that would refute its usefulness for an agent.

1. **Select with an explicit originality criterion, never by "best"**
   - **People:** Rietzschel, Nijstad & Stroebe 2010 (indexed abstract). An instruction to select creative ideas made the chosen ideas more original, but lowered satisfaction and the rated effectiveness of the choice. Numbers not retrieved.
   - **LLM:** none found.
   - **Instruction:** "When choosing among ideas, score originality and feasibility separately and keep at least one top-originality idea on the shortlist; do not pick by an overall 'best'."
   - **Refuted if:** shortlists chosen this way are no more original under blind rating, or do no better on executed outcome, than shortlists picked by "best". Also refuted if they lose more on executed feasibility than they gain.
2. **Write an analysis of an idea's originality before rating it**
   - **People:** Licuanan, Dailey & Mumford 2007, 181 undergraduates. Active analysis of product originality and team process reduced the underestimation of highly original ideas. Effect sizes not retrieved.
   - **LLM:** none found. A long 27-item rubric made GPT-4 align worse with experts (ρ 0.13–0.16; Kranzle & Sharratt).
   - **Instruction:** "Before rating an idea, state in two sentences what is new in it relative to the closest known approach and how it would work; then rate it."
   - **Refuted if:** ratings made after the analysis track blind expert judgment or execution outcomes no better than ratings made without it.
3. **Generate on the problem right before judging others' ideas**
   - **People:** Berg 2016, Study 2 (n = 206, five conditions). After generating ideas, participants ranked the best idea first 77.5 % of the time (31/40), against 51.2 % after listing evaluation criteria (22/43) and 56.1 % for controls (23/41); the last two did not differ significantly. Listing criteria between generating and ranking gave 41.0 % (16/39), below generating alone (χ²(3) = 20.56, p < .001). Listing criteria and then generating gave 65.1 % (28/43): above the reverse order (p < .05), and not significantly different from generating alone (p = .38), from listing criteria alone (p = .45) or from controls (p = .33). The paper reads the two orders as a recency effect (Q5). Study 1 (339 professionals) agrees on creators against managers and did not vary the order.
   - **LLM:** none found.
   - **Instruction:** "Before judging a set of ideas, generate three ideas of your own for the same problem, then judge the set. If you write evaluation criteria, write them before you generate, not between generating and judging."
   - **Refuted if:** a model judge that generated first picks the externally validated best idea no more often than one that did not.
4. **Keep the judge separate from the generator**
   - **People:** Berg 2016, Study 1. Creators overrated their own ideas (placement d = 1.16, n = 119) but judged others' novel ideas better than managers did. Girotra et al. 2010: generators' self-evaluation correlated below 0.2 with independent judges.
   - **LLM:**
     - The AI Scientist reviewer agreed with human reviewers 43.3 % of the time (Si et al.).
     - The AI Scientist's own novelty check called established ideas novel (Beel et al.).
     - LLM judges favor low-perplexity text regardless of who wrote it (Wataoka et al.), so another model may share the bias. No test found that a different model family catches more.
   - **Instruction:** "Never rate ideas in the context that produced them; pass them, stripped of their rationale, to a separate judge: a fresh context, another model, a person, or a test."
   - **Refuted if:** separate-context or other-model judging agrees with execution outcomes no better than self-rating in the same context.
5. **Collect ratings independently before pooling**
   - **People:** Girotra et al. 2010 (44 students, within-subjects). Ratings made individually in the solo phase predicted independent judges better than group evaluations did, and the hybrid process discerned quality better than the team process.
   - **LLM:** none found.
   - **Instruction:** "When several judges or judge samples rate ideas, gather each rating without showing the others, then aggregate."
   - **Refuted if:** aggregated independent ratings come no closer to held-out outcomes than ratings agreed in discussion.
6. **Score the winner on something not used to choose it**
   - **People:** Smith & Winkler 2006, an analytic and decision-analysis result with no experiment on people. The remedy is Bayesian shrinkage.
   - **LLM:**
     - arXiv 2610.09239: selecting on 16 items inflated reported scores by 13–20 points over 600 held-out items; scoring on 64 untouched items removed the average bias.
     - Gao et al. 2023: optimizing a proxy eventually lowered the gold score.
   - **Instruction:** "After choosing the top idea, re-score it with data, a judge or a test that played no part in the choice, and report that score, not the selection score."
   - **Refuted if:** held-out scores of chosen ideas match their selection scores across runs, so the step changes no decision.
7. **Limit retries against an imperfect check**
   - **People:** none found.
   - **LLM:** Stroebl, Kapoor & Narayanan. False positives cap the gains of resampling, and the optimal number of attempts is often fewer than 10.
   - **Instruction:** "When retrying until a check passes, stop after a small number of attempts fixed in advance, and treat a pass by an incomplete check as provisional."
   - **Refuted if:** agent outcomes keep improving with many more attempts against the same check, without a rise in false positives.
8. **Persist past the first lull, but stop on duplicates (left open)**
   - **People:** Lucas & Nordgren 2020. Later ideas were rated more creative, and people who believed the best ideas come first submitted fewer and less creative captions. Effect sizes not retrieved.
   - **LLM:** no test of a stopping rule. Descriptively, 200 non-duplicates emerged from 4,000 seeds (Si et al.).
   - **Instruction:** "Do not stop generating at the first lull; stop when the share of new non-duplicate ideas in the latest batch falls below a threshold set in advance, and record that share."
   - **Refuted if:** ideas generated after the lull are rated or tested no better than early ones. Also refuted if the duplicate-share rule ends runs with no better best idea than a fixed idea count.
9. **Brainstorm first, select in a separate step (left open)**
   - **People:** not researched in this cluster; the deferral rule belongs to the cluster on boundary conditions. The nearest result is Girotra et al.'s hybrid process, alone then together, which gave three times the ideas per unit of time and better best ideas.
   - **LLM:** Summers-Stay, Voss & Lukin 2023 (indexed abstract). GPT-3 scored higher on the Alternate Uses Task with a brainstorming phase followed by a selection phase than with brainstorming alone. Numbers not retrieved.
   - **Instruction:** "Produce the full candidate list without evaluating it; only then, in a separate step, select."
   - **Refuted if:** two-phase runs yield selected ideas no better, under blind rating or test, than single-phase runs of equal cost.
10. **Calibrate a model judge with examples spanning the rating range**
    - **People:** none found in this cluster.
    - **LLM:** Kranzle & Sharratt 2025 (66 ideas, 22 experts). GPT-4's correlation with experts was 0.31 (p = .012) with spectrum examples, against 0.24 zero-shot (p = .056) and 0.23 with random examples.
    - **Instruction:** "When a model rates ideas, include a few examples rated by a trusted judge that run from low to high."
    - **Refuted if:** on a new idea set, model–expert correlation with spectrum examples stays at the zero-shot level.
11. **Judge from traces and code, not from the write-up**
    - **People:** none found.
    - **LLM:** Luo, Kasirzadeh & Shah. Detection of methodological pitfalls rose from 55.0 % with the paper alone to 82.0 % with trace logs and code (20-project balanced sets).
    - **Instruction:** "Keep the full trace and code of every experiment, and judge a result from them, not from its summary."
    - **Refuted if:** on new pipelines, flaw detection from traces matches detection from the write-up alone.
12. **Rank by a tested outcome, not by rated novelty**
    - **People:** Kornish & Ulrich 2014 (Quirky products with sales data). Consumer purchase-intent surveys predicted market outcomes better than experienced experts. Numbers not retrieved.
    - **LLM:**
      - Si et al. 2025: LLM ideas rated more novel lost more after expert execution, and rankings flipped.
      - Wen et al. 2025: a fine-tuned outcome predictor reached 77 % against off-the-shelf models at about random.
    - **Instruction:** "Before ranking ideas, run the cheapest test each one allows (a pilot, a derivation, a check against data) and rank by that result; use rated novelty only to break ties."
    - **Refuted if:** rankings by cheap-test outcome agree with full execution no better than rankings by rated novelty.
13. **Split effort between refining and sampling by difficulty, refining more as the budget runs out (left open for ideation)**
    - **People:** Wilson et al. 2014, replicated with n = 22. People explore more when more choices remain. This describes behavior; it does not test the yield of a schedule.
    - **LLM:** Snell et al. A difficulty-dependent split between revision and parallel search was more than 4 times as efficient as best-of-N, on reasoning problems.
    - **Instruction:** "On easy problems refine the current best idea; on hard ones divide effort between refining and drawing new candidates, and move toward refining as the budget runs out."
    - **Refuted if:** on ideation tasks at equal compute, this split yields no better tested ideas than a fixed best-of-N.
14. **Choose what to pursue by model-judged interestingness (left open)**
    - **People:** none found.
    - **LLM:** OMNI, Zhang et al., ICLR 2024. Foundation-model interestingness beat uniform and learning-progress task selection in a game environment. Numbers not retrieved. Excitement rated before execution did not survive execution (Si et al. 2025).
    - **Instruction:** "Among next steps you can carry out, prefer those a model judges interesting relative to what has already been done."
    - **Refuted if:** in research tasks, steps chosen for judged interestingness yield no more confirmed findings than steps chosen for feasibility alone.

The evidence weighs against one practice: **an off-the-shelf LLM judge as the only selection step.**
- On people's side, it has no test in this cluster.
- On models, it scored below human–human agreement (Si et al.), at about chance on taste (TASTE) and on outcome prediction (Wen et al.), and it accepted fabricated papers (BadScientist).
- It would be shown useful if, on held-out ideas, its picks matched execution outcomes as often as independent expert picks do.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route — the eleven questions of one cluster of the map were researched, no route decision taken -->
<!-- COMPLETE -->
