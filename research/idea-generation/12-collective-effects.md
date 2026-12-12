# Cluster 12: Collaboration, collective effects and institutional interests

This report covers the 15 questions under the cluster's heading in the question map (`idea-generation-methods-questions.md`). It serves a report on which techniques of idea generation, invention and curiosity to teach an AI agent. Research date: 2026-12-12.

Labels used for every test: **[people]** means a test on people working without AI. **[people + LLM]** means a test on people working with a language model. **[LLM]** means a test on language models alone. **[observational]** means field data without random assignment. Where no test was found, the report says **no test found**.

## Outline

1. Consolidated finding
2. Human–AI pairs: gains for the individual, losses for the set (Q2, Q3, Q4)
3. Groups of agents and groups of people: interaction, independence and connectivity (Q5)
4. Population-level homogenisation: chains, synthetic data, the drifting baseline and the field (Q6, Q7, Q15)
5. Organisations: users, rollout, deployment and screening (Q1, Q8, Q9, Q10)
6. Credit, disclosure, venues and commercial framing (Q11, Q12, Q13)
7. Shared resources (Q14)
8. Open questions / further work
9. Candidate techniques
10. Sources

---

## 1. Consolidated finding

**The best-supported finding is a split between levels.** A language model raises the rated quality of what one person produces, and the ideas that many people produce with the same model become more alike.

- A meta-analysis of 28 studies with 8,214 participants pooled human-plus-GenAI against human-alone creative performance at Hedges' g = 0.273 (95% CI 0.018 to 0.528; 21 observations). It pooled idea diversity with GenAI against diversity without it at g = −0.863 (95% CI −1.328 to −0.398). The diversity estimate rests on only 6 observations from 4 studies, with I² = 93.7%. ([Holzner, Maier & Feuerriegel 2025](https://arxiv.org/html/2505.17241v1))
- The same split appears among agents. In multi-agent LLM ideation, interaction narrows exploration ([Chen et al. 2026](https://arxiv.org/abs/2604.18005)). Across 200 to 1,000 rounds, 13 interventions failed to reliably restore semantic diversity ([Kong et al. 2026](https://arxiv.org/abs/2605.17193)).

**The design of the interaction moves the trade-off, and none of the tested designs removes it.**

- When the model rewrites the person's idea, quality rises most (d = 0.55 against a no-AI control), but diversity and the person's sense of ownership fall. When the model only asks questions, quality rises less (d = 0.36), and diversity stays higher than under rewriting (d = 0.76) ([Maier, Schneider & Feuerriegel 2026](https://arxiv.org/html/2510.23324v3)).
- Settings in which the person writes the final version, and agents that mix several models and personas, keep more collective diversity. Even so, at full adoption every setting stays below the human-only baseline ([Nguyen et al. 2026](https://arxiv.org/html/2611.33192v1)).
- So the two criteria named in Q2 rank systems differently. Judged as an autonomous creator, the rewriting model wins. Judged by what it adds to the person's own creativity, the questioning model wins.

**Evidence at the level of organisations and fields is observational, self-reported, or missing.**

- Samsung's TRIZ savings are a self-report by company staff ([Jun & Shin](https://homesitetask.zbjimg.com/homesite/task/2021/03/13/%E4%B8%89%E6%98%9F%E5%85%A7%E9%83%A8%E5%82%B3%E6%92%ADTRIZ%E7%9A%84%E7%AD%96%E7%95%A520120923.pdf/origine/6cb8b388-2199-4f5b-aba1-0b0ccf877b20?attname=%E4%B8%89%E6%98%9F%E5%85%A7%E9%83%A8%E5%82%B3%E6%92%ADTRIZ%E7%9A%84%E7%AD%96%E7%95%A520120923.pdf)).
- The one organisational study of AI in a research lab that claimed large effects was disowned by MIT ([MIT Economics 2025](https://economics.mit.edu/news/assuring-accurate-research-record)).
- At the field level, an analysis of 41.3 million papers associates AI adoption with a 4.63% shrinkage in the collective volume of topics studied and a 22.00% drop in scientists' engagement with one another ([Hao et al.](https://arxiv.org/abs/2412.07727)).

**Two premises of the map do not hold as stated.**

- Q3 asks at what share of a population the gain flips to a collective loss. No study reports such a threshold. The one study that models adoption share finds diversity falling as a quadratic function of adoption, with no reported crossing point ([Nguyen et al. 2026](https://arxiv.org/html/2611.33192v1)).
- Q5 treats as settled that partially connected human groups stay more diverse and reach complex solutions. That result ([Derex & Boyd 2016](https://www.eurekalert.org/news-releases/645016)) is contradicted by 256 experiments in which efficient networks outperformed inefficient ones ([Mason & Watts 2012](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1073/pnas.1110069108&resultType=core&format=json)).

---

## 2. Human–AI pairs: gains for the individual, losses for the set (Q2, Q3, Q4)

### Q3. Individual gain, collective loss, and the designs that change it

The trade-off is documented in several independent designs. The point where the gain flips is not.

- **Doshi & Hauser 2024 [people + LLM].**
  - Design: preregistered online experiment, 293 writers and 600 evaluators (3,519 evaluations). Writers wrote eight-sentence stories under one of three conditions: human-only, one GPT-4 idea, or five GPT-4 ideas.
  - Result: with five ideas, novelty rose 8.1% (b = 0.311, P < 0.001) and usefulness 9.0% (b = 0.453, P < 0.001) against human-only. For less creative writers (low Divergent Association Task score), novelty rose 10.7% and usefulness 11.5%.
  - Cost to the set: similarity to the other stories in the same condition rose by 10.7% (one idea) and 8.9% (five ideas) of the range seen in the human-only condition.
  - Bounds: very short stories, an online sample, one model, and ideas the writers opted into. ([PMC11244532](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532/))
- **Anderson, Shah & Kreminski 2024 [people + LLM].**
  - Design: 36 participants, ChatGPT against a creativity support tool without AI.
  - Result: different users produced less semantically distinct ideas with ChatGPT. They also produced more ideas, with more detail, and felt less responsible for them.
  - Bounds: small sample. ([arXiv 2402.01536](https://arxiv.org/abs/2402.01536))
- **Holzner, Maier & Feuerriegel 2025 [meta-analysis of people + LLM studies].**
  - GenAI alone against humans: g = −0.048 (CI −0.257 to 0.161), not significant.
  - Humans with GenAI against humans alone: g = 0.273 (I² = 94.1%).
  - Diversity: g = −0.863. After removing one outlier study it is −0.656 (CI −0.913 to −0.398). Among academic participants the reduction was larger, g = −1.260.
  - Bounds: an unreviewed preprint (v1), and a diversity estimate drawn from 4 studies. ([arXiv 2505.17241](https://arxiv.org/html/2505.17241v1))
- **Boussioux et al. 2024 [people + LLM, crowdsourcing challenge on circular-economy business ideas].**
  - Design: 125 human solvers, plus human–AI solutions produced by prompt engineering. 300 external evaluators judged 13 of 234 solutions, giving 3,900 evaluator–solution pairs.
  - Result: crowd solutions were more novel, both on average and among the most novel outcomes. Human–AI solutions scored higher on strategic viability, financial and environmental value, and overall quality.
  - Result on prompting: "differentiated" search, where each prompt told the model to make its output distinct from earlier ones, outperformed independent search.
  - Bounds: one challenge, and a small evaluated subset. ([HBS WP 24-005](https://pdfs.semanticscholar.org/dd01/b37aa5a25defb272ef95f720a33904d8d5ff.pdf))
- **Padmakumar & He 2024 [people + LLM].**
  - Design: argumentative essays written solo, with GPT-3 (a base model), or with InstructGPT (a feedback-tuned model).
  - Result: co-writing with InstructGPT significantly reduced diversity; co-writing with GPT-3 did not. The loss came from the text the model contributed; the text users wrote themselves was unaffected. ([arXiv 2309.05196](https://arxiv.org/abs/2309.05196))
- **Meincke, Mollick & Terwiesch 2024 [LLM].**
  - Result: among GPT-4 prompting strategies, chain-of-thought gave the most diverse pool of ideas and the most unique ideas. GPT-4 pools stayed less diverse than pools from groups of people, though chain-of-thought came close.
  - Bounds: the abstract reports no numbers. ([arXiv 2402.01727](https://arxiv.org/abs/2402.01727))
- **The adoption threshold: Nguyen, Wen, Tschiatschek & Singla 2026 [people + LLM; listed as a NeurIPS 2026 paper].**
  - Design: two domains, creative hypothesis generation and story writing, with 4 tasks each. 2,200 artifacts per domain across 11 co-creation settings, from 450 and 1,800 participants, rated by 185 and 738 annotators. Adoption was simulated by mixing human-only and agent-involved artifacts at shares from 0 to 1.
  - Shape of the result: collective diversity is quadratic in adoption share, while quality and effort are linear. The paper reports no specific share at which the curve crosses a threshold.
  - Which settings lose most: diversity falls fastest when users copy the agent's output. Human-finalised and iterative modes keep more diversity, but at full adoption they remain below the human-only baseline.
  - What helps: a mixture of five models and personas raised diversity in most settings, and several curves peaked at intermediate adoption.
  - Bounds: adoption was mostly simulated, the interfaces were structured, diversity was measured by embedding, and quality was rated by crowd workers. ([arXiv 2611.33192](https://arxiv.org/html/2611.33192v1))

**Answer.** Each user gains while the set narrows; this is replicated across stories, product ideas, essays and business ideas. Several designs keep more of the set's diversity than copying the model's output does:

- a model that asks rather than rewrites (§ Q2);
- the person writing the final version;
- a mixture of models and personas;
- prompts that ask for each output to differ from the earlier ones.

No tested design restores human-only diversity at full adoption, and no study gives a flip-over share.

### Q2. Autonomous creator or partner, and the Socratic role

- **Maier, Schneider & Feuerriegel 2026, CHI 2026 [people + LLM].**
  - Study 1 design: N = 486 (Prolific). Task: an adapted Alternative Uses Test asking for new uses of car features. Conditions: question mode (n = 96), suggestion mode (95), model-led rewrite (101), vanilla LLM (95), no-AI control (99).
  - Study 1 quality (rated by four automotive experts, against control at 2.68): question mode 2.96 (d = 0.36, p = .020); model-led 3.11 (d = 0.55, p < .001); suggestion mode and vanilla not significant.
  - Study 1 diversity (cosine distance to the leave-one-out centroid): question mode 0.379 against model-led 0.309 (d = 0.76). Question mode equalled the vanilla LLM at 0.378.
  - Study 1 ownership: control 6.11, question mode 5.71, model-led 5.03, vanilla 4.99.
  - Study 2 design: N = 640, product ideation, rated by 320 student raters.
  - Study 2 results: quality, question mode d = 0.49, model-led one-shot d = 0.50, model-led iterative d = 0.39. Diversity, question mode against model-led one-shot d = 0.39. Ownership, question mode against vanilla d = 1.00.
  - Source: [arXiv 2510.23324](https://arxiv.org/html/2510.23324v3)
- **Kumar, Vincentius, Jordan & Anderson 2025, CHI 2025 [people + LLM].**
  - Design: two preregistered experiments with about 1,100 participants, on the Alternative Uses Task and the Remote Associates Task. Conditions: a standard LLM that gives answers, a coach-like LLM that gives guidance, and a no-AI control. Performance was then measured in a final round without assistance.
  - Result: LLM help gave short-term boosts during the assisted rounds but "may inadvertently hinder independent creative performance" afterwards. ([arXiv 2410.03703](https://arxiv.org/abs/2410.03703))

**Answer.**

- The two criteria give different rankings. Model-led rewriting ranks first on the quality of each idea, which is the autonomous-creator criterion. The question mode ranks higher on diversity and ownership, which is the human-partner criterion.
- An agent in the Socratic role raised idea quality above a no-AI control and above a vanilla assistant in both of Maier et al.'s studies. It raised quality less than rewriting did.
- No test was found of whether a Socratic agent raises the person's *later, unaided* creativity. Kumar et al. found that coach-like guidance did not protect later unaided performance. Those were strategies offered by the model, not questions, so the two results do not settle each other.

### Q4. What breaks first, and skill over months

- **No test found** that follows a person–model pair over a long collaboration and measures the person's diversity of ideas, the pair's judgement of feasibility and the split of roles together.
- **Zhou & Lee 2024 [observational; people + text-to-image AI].**
  - Data: more than 4 million artworks from more than 50,000 users.
  - Result: after adoption, productivity rose about 25% and favourites per view about 50%. Average content novelty fell while peak content novelty rose. Visual novelty fell on both average and peak.
  - Bounds: adoption was not randomised, and the setting is an art platform. ([Europe PMC record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1093/pnasnexus/pgae052&resultType=core&format=json))
- **Kosmyna et al. 2025 [people + LLM; preprint].**
  - Design: 54 participants in three groups (LLM, search engine, no tools) wrote essays in three sessions over four months. In a fourth session, 18 participants switched conditions.
  - Result: the LLM group showed the weakest EEG connectivity and the lowest self-reported ownership, and had difficulty quoting its own essays. Participants moved from LLM to no tools showed reduced alpha and beta connectivity. Participants moved from no tools to LLM showed higher recall.
  - Bounds: unreviewed, n = 18 in session 4, and essay writing rather than ideation. ([arXiv 2506.08872](https://arxiv.org/abs/2506.08872))

**Answer.** The evidence that exists points first to the person's independent performance and sense of ownership (Kumar et al.; Kosmyna et al.), and to the diversity of the pooled output (§ Q3). Whether skill at generating ideas, asking questions and designing tests grows or declines over months of delegation has only observational and small-sample evidence.

---

## 3. Groups of agents and groups of people (Q5)

### Interacting groups against nominal groups [people]

**Mullen, Johnson & Salas 1991, meta-analysis.** Interacting brainstorming groups were significantly less productive than nominal groups (people working alone whose ideas are pooled):

- on quantity, 34 hypothesis tests, mean r = .572, d = 1.395;
- on quality, 9 tests, r = .558, d = 1.344;
- with significantly heterogeneous results.

The loss was stronger:

- in larger groups (the correlation between effect size and group size was r = .606 for quantity);
- when an experimenter was present;
- when contributions were spoken rather than written;
- against nominal groups whose members worked truly alone.

([Mullen et al. 1991](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf))

### Network connectivity [people], with contradicting results

- **Derex & Boyd 2016.**
  - Design: a computer-based task in which innovations came from incremental improvement and from recombination. A fully connected group of six was compared with three subgroups of two, linked by occasional movement of members between subgroups.
  - Result: no fully connected group discovered the most complex innovations, while 58% of partially connected groups did. ([EurekAlert](https://www.eurekalert.org/news-releases/645016); [abstract](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1073/pnas.1518798113&resultType=core&format=json))
  - Bounds: the release does not give the number of groups.
- **Mason & Watts 2012.**
  - Design: 256 web experiments with groups of 16.
  - Result: collective exploration beat independent exploration, and efficient networks outperformed inefficient networks. The authors note this runs contrary to prior work. ([abstract](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1073/pnas.1110069108&resultType=core&format=json))

### Multi-agent LLM ideation [LLM]

- **Chen et al. 2026, "Diversity Collapse in Multi-Agent LLM Systems".**
  - Design: a DeepSeek-V3 backbone, 20 research topics, and 50 discussion sessions per topic and setting, giving 1,000 proposals per setting. The diversity metrics agreed with human orderings 81–87% of the time.
  - Model strength: stronger, highly aligned models gave "diminishing marginal diversity despite higher per-sample quality".
  - Group size: from 3 to 7 agents, absolute diversity (Vendi score) rose, but diversity per agent fell from 1.03 to 0.47.
  - Hierarchy: groups led by junior agents scored a Vendi of 8.08; interdisciplinary groups scored 4.65. Leader-led groups collapsed almost exactly as the naive baseline did.
  - Independence: a nominal-group design with a blind writing phase started with the highest semantic diversity, and isolated subgroups kept diversity later in the debate. Ensembles of different models restored diversity in authority structures. Dense communication accelerated premature convergence; the text reviewed gives no number for this.
  - Bounds: one main backbone, an LLM judge of quality, synthetic topics, and at most 7 agents. **No numeric comparison with independent generation without any communication was found in the text reviewed.** ([abstract](https://arxiv.org/abs/2604.18005); [full text](https://arxiv.org/html/2604.18005v2))
- **Kong, Lai, Piao & Evans 2026.** Interacting multi-LLM systems converged semantically despite lexical variation, across model families, over 200 to 1,000 rounds. Thirteen interventions did not reliably restore semantic diversity: decoding parameters, prompt design, agent composition, activation engineering and reinforcement learning. ([arXiv 2605.17193](https://arxiv.org/abs/2605.17193))
- **Nisioti, Risi, Momennejad, Oudeyer & Moulin-Frier 2024.** On Little Alchemy 2, groups of LLM agents with dynamic connectivity outperformed fully connected groups. ([arXiv 2407.05377](https://arxiv.org/abs/2407.05377))

### Answer

Multi-agent LLM brainstorms reproduce the human pattern in direction:

- returns diminish as the group grows;
- authority and dense communication bring convergence;
- a blind first round gives the most diversity.

Two parts of Q5 are not settled:

- **That independent parallel samples reproduce the gains of nominal groups is untested.** No study found compares interacting agents with independent samples of equal budget on the same metric.
- **Partial visibility has support from one LLM study (Nisioti et al.) and conflicting results on people.**

---

## 4. Population-level homogenisation (Q6, Q7, Q15)

### Q6. Attractors in chains and in recursive training

- **Perez et al., ICLR 2025 [LLM].**
  - Design: transmission chains in which LLM agents pass texts to one another.
  - Result: chains showed attractors in toxicity, positivity, difficulty and length, and toxicity produced stronger attractors than length. The effects depended on the initial text, the instruction, the model and its size. Open-ended instructions produced stronger attraction than constrained tasks.
  - Bounds: the abstract reports no numeric values. ([arXiv 2407.04503](https://arxiv.org/abs/2407.04503))
- **Shumailov et al. 2024 [LLMs, VAEs, Gaussian mixture models].** Training indiscriminately on model-generated content caused irreversible defects in which the tails of the original distribution disappear. ([Europe PMC record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1038/s41586-024-07566-y&resultType=core&format=json))
- **Gerstgrasser et al. 2024 [LLM and other generative models].**
  - Result: replacing real data with each generation's synthetic data tended toward collapse. Accumulating synthetic data alongside the real data avoided collapse, across model sizes, architectures and hyperparameters.
  - The finding contradicts treating collapse as inevitable. ([arXiv 2404.01413](https://arxiv.org/abs/2404.01413))

**Answer on whether homogenisation is population-level.** Partly.

- Evidence that it is population-level:
  - Homogenisation arose at the level of the group, from one model suggesting similar ideas to different users ([Anderson et al.](https://arxiv.org/abs/2402.01536)).
  - When users copy the agent's output, the agent's own output diversity bounds the collective diversity ([Nguyen et al.](https://arxiv.org/html/2611.33192v1)).
  - In long interacting runs, interventions at the level of prompt and composition failed ([Kong et al.](https://arxiv.org/abs/2605.17193)).
- Evidence that single-interaction design still matters: the design of one interaction does shift collective diversity (question mode; a mixture of models).
- What remains untested: no technique applied to a single prompt has been shown to restore the human baseline. The claim that none *can* restore it remains a hypothesis.

### Q7. Model-written text in sources and in the human baseline

- **Kobak et al. 2025 [observational].** Over more than 15 million PubMed abstracts from 2010 to 2024, excess vocabulary suggests that at least 13.5% of 2024 abstracts were processed with LLMs, reaching 40% in some subcorpora. ([arXiv 2406.07016](https://arxiv.org/abs/2406.07016))
- **Yakura et al. [observational plus experiment].**
  - Observational part: 737,083 hours of conversation from 824,634 podcast episodes. Words that ChatGPT favours ("delve", "meticulous") rose abruptly in spontaneous speech after its release, tested with a synthetic-control analysis.
  - Experimental part: a preregistered experiment with 496 participants found that a brief chatbot conversation led people to adopt its vocabulary. ([arXiv 2409.01754](https://arxiv.org/abs/2409.01754))

**Answer.**

- The human baseline does drift toward model output, in vocabulary; this is direct evidence.
- **No test found** of whether retrieval results have become more homogeneous *in ideas*, or of a novelty benchmark re-based for that drift.
- Inference, not a finding: a "human baseline" collected after 2023 may already contain text written or edited by models, so benchmarks should date their human samples and record whether AI was used.

### Q15. The range of a field's topics, and measures that would show change first

- **Hao et al. [observational; accepted by Nature per its arXiv listing].**
  - Data: 41.3 million papers.
  - Gains to individuals: scientists using AI published 3.02 times more papers, received 4.84 times more citations, and became project leaders 1.37 years earlier.
  - Loss to the field: AI adoption shrank the collective volume of topics studied by 4.63% and reduced scientists' engagement with one another by 22.00%.
  - Bounds: AI use was detected from papers, and the abstract speaks of AI-augmented research in general, not of LLM agents. ([arXiv 2412.07727](https://arxiv.org/abs/2412.07727))
- **Park, Leahey & Funk 2023 [observational].** Across 45 million papers and 3.9 million patents, the CD index of disruptiveness declined across fields. The authors link the decline to a narrowing in the use of prior knowledge. ([Europe PMC record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1038/s41586-022-05543-x&resultType=core&format=json))

**Answer.**

- The individual-gain, collective-loss pattern of § 2 reappears at the level of the field for AI tools in general.
- Measures that already exist and could show a change first: the volume of topics, engagement between scientists, and the CD index.
- **No test found** that separates a rise in the rate of discovery from a rise in the rate of publication caused by automated hypothesis generation in particular.

---

## 5. Organisations: users, rollout, deployment and screening (Q1, Q8, Q9, Q10)

### Q1. Engineers, product designers and inventors

- **No test found** that compares outputs of an idea-generating agent for these users (a patentable concept, a prototype plan, a stated contradiction), or that tests whether research-ideation techniques serve them as well as they serve researchers.
- **Nearest evidence: Ma, Grandi, McComb & Goucher-Lambert 2023 [LLM against a crowd].**
  - Design: 12 design problems.
  - Result: LLM solutions had higher average feasibility and usefulness, and crowdsourced solutions were more novel. Few-shot prompting made the LLM's solutions more like the crowd's. ([arXiv 2306.01779](https://arxiv.org/abs/2306.01779))
- The business-idea result of Boussioux et al. (§ 2) and the P&G product-innovation result below point the same way: higher feasibility and value, lower novelty.

### Q8. Which methods survived rollout

- **Samsung TRIZ: self-report, no comparison.**
  - Samsung Electronics staff wrote that "In 2002, TRIZ helped us to save around $25 million and to apply dozens of patents by conducting tens of TRIZ projects."
  - The paper gives no method for computing the savings and no comparison condition ([Jun & Shin](https://homesitetask.zbjimg.com/homesite/task/2021/03/13/%E4%B8%89%E6%98%9F%E5%85%A7%E9%83%A8%E5%82%B3%E6%92%ADTRIZ%E7%9A%84%E7%AD%96%E7%95%A520120923.pdf/origine/6cb8b388-2199-4f5b-aba1-0b0ccf877b20?attname=%E4%B8%89%E6%98%9F%E5%85%A7%E9%83%A8%E5%82%B3%E6%92%ADTRIZ%E7%9A%84%E7%AD%96%E7%95%A520120923.pdf)).
  - **No independent evaluation found.**
- **Design Heuristics in a professional team: a case study, no control.**
  - Design: a small group of engineers who had worked on one product line for many years used the heuristics in two workshop sessions, analysed from video.
  - The authors conclude that the heuristics increased the variety of concepts. There was no control group, and **no follow-up on whether the team kept using the tool was found** ([Yilmaz et al. 2013](https://www.designheuristics.com/wp-content/uploads/2014/06/Can-Experienced-Designers-Learn-from-New-Tools-A-Case-Study-of-Idea-Generation-in-a-Professional-Engineering-Team.pdf)).
- **Design-thinking programmes: no test found** in this pass.
- **Users' reports of feeling slowed, boxed in or silly: no study found.**

### Q9. Deploying an idea-generating agent inside an organisation

- **Dell'Acqua et al. 2025, Procter & Gamble [people + LLM, field experiment].**
  - Design: 776 professionals, a preregistered 2×2 design (AI or no AI, individual or team), in one-day workshops on real product-innovation tasks using GPT-4 or GPT-4o.
  - Result, against individuals without AI: teams without AI +0.24 SD; individuals with AI +0.37 SD; teams with AI +0.39 SD.
  - Further results: groups with AI used 12–16% less time. Teams with AI were more likely to produce top-10% solutions. The difference between R&D and commercial specialists largely disappeared with AI.
  - Bounds: one company, one day, and outcomes measured by rated solution quality rather than adoption. ([Mollick summary](https://www.oneusefulthing.org/p/the-cybernetic-teammate); [NBER w33641](https://www.nber.org/papers/w33641))
- **Dell'Acqua et al. 2023, Boston Consulting Group [people + LLM].**
  - Design: 758 consultants, about 7% of the firm's individual-contributor consultants.
  - Result inside the "frontier" of what AI does well (18 tasks): 12.2% more tasks completed, 25.1% faster, and more than 40% higher quality. Below-average performers gained 43% and above-average performers 17%.
  - Result outside the frontier: consultants with AI were 19 percentage points less likely to be correct.
  - Interests: co-authors from the BCG Henderson Institute; one author advises BCG. ([HBS WP 24-013](https://modern-genai-se.github.io/f2026/assets/paperPDFs/dellacqua-jagged-frontier.pdf))
- **Review workload, split of work and share of ideas adopted inside a research group: no valid organisational study found.**
  - The one widely cited study of an R&D lab, "Artificial Intelligence, Scientific Discovery, and Product Innovation", was posted in November 2024 ([The Decoder](https://the-decoder.com/mit-says-a-high-profile-ai-productivity-study-used-data-that-cannot-be-trusted/)).
  - On 16 May 2025 MIT stated it has "no confidence in the provenance, reliability or validity of the data" and asked arXiv to withdraw the paper ([MIT Economics](https://economics.mit.edu/news/assuring-accurate-research-record)).
- **Only descriptive evidence on the split of work.**
  - At Agents4Science 2025, authors reported more human input in hypothesis development and experimental design, and more AI autonomy in analysis and writing.
  - Fully AI-driven work made up 23.3% of submissions but 14.9% of accepted papers.
  - Source: [Bianchi et al. 2025](https://arxiv.org/pdf/2511.15534).

### Q10. Screening processes when the number of candidate ideas explodes

- **Stage-gate: descriptive and benchmarking evidence, no controlled test.** The method was first developed as a description of new-product practices in high-performing firms. A 2022 critical review finds chronic limitations under high uncertainty ([Trott et al. 2022](https://livrepository.liverpool.ac.uk/3165570/1/2022%20Prometheus%20SG%20Critique.pdf)). **No controlled test found.**
- **LLM screening at scale: noisy and divergent.** At Agents4Science:
  - three LLM reviewers correlated with each other at an average pairwise r = 0.48;
  - their mean scores on a 1–6 scale were 2.30 (GPT-5), 4.23 (Gemini 2.5 Pro) and 3.0 (Claude Sonnet 4);
  - their mean absolute differences from human scores were 0.91, 2.73 and 1.09;
  - reviews showed instances of sycophancy ([Bianchi et al. 2025](https://arxiv.org/pdf/2511.15534)).
- **No study found** of how stage-gates, portfolios or idea markets must change when the number of candidates rises by orders of magnitude.

---

## 6. Credit, disclosure, venues and commercial framing (Q11, Q12, Q13)

### Q11. Credit, responsibility, disclosure and traces of sources

- **UK.** In December 2023 the UK Supreme Court held that an inventor under the Patents Act 1977 must be a natural person, so DABUS cannot be an inventor. It also held that Dr Thaler had no independent right to a patent from owning DABUS, and that the applications were deemed withdrawn ([WP Thompson](https://www.wpt.co.uk/en/news/uksc-thaler-appellant-v-comptroller-general-of-patents-designs-and-trademarks-respondent)).
- **US: the guidance changed in November 2025.**
  - The USPTO notice of 28 November 2025 rescinded the February 2024 guidance on AI-assisted inventions and withdrew its use of the Pannu factors.
  - Under the new notice, the same inventorship standard applies whether or not AI was used. AI systems "are instruments used by human inventors" and cannot be named as inventors. Conception is "the touchstone of inventorship".
  - The notice, as extracted, does not address any duty to disclose AI use. ([Federal Register text via BitLaw](https://www.bitlaw.com/source/pto/2025-AI-Inventorship-Guidance.html))
- **Journals (ICMJE).**
  - Authors disclose AI use at submission. Writing assistance goes in the acknowledgments; AI used for data collection, analysis or figures goes in the methods.
  - Chatbots are not authors, and humans are responsible for the material.
  - Authors must check for plagiarism, including in text and images produced by AI. ([ICMJE](https://www.icmje.org/recommendations/browse/roles-and-responsibilities/defining-the-role-of-authors-and-contributors.html))
- **Traces of sources [LLM outputs judged by people].**
  - Design: 13 experts examined 50 LLM-generated research documents.
  - Result: experts judged 24% to be paraphrased with a one-to-one mapping of method, or significantly borrowed, and the authors of the source papers verified the cases. The documents did not acknowledge their sources, and automated plagiarism detectors were inadequate at catching the borrowed ideas. ([Gupta & Pruthi 2025](https://arxiv.org/abs/2502.16487))
  - At Agents4Science, about 44% of submissions (111 papers) had no references flagged as hallucinated ([Bianchi et al. 2025](https://arxiv.org/pdf/2511.15534)).

**Answer.**

- Credit and responsibility rest with natural persons in the UK and US, and with the human authors under ICMJE.
- A technique that transfers a mechanism leaves no trace of its source by default, so attribution requires an explicit search for prior work and a citation.

### Q12. Whose interest the "more novel than experts" framing serves, and who pays when it fails

- **No study found** that measures who benefits commercially from the framing.
- **Facts bearing on who bears the costs:**
  - **Executors.** In the follow-up execution study, 43 experts each spent more than 100 hours carrying out randomly assigned ideas. LLM ideas dropped significantly more than human ideas on novelty, excitement, effectiveness and overall score (p < 0.05). After execution, human ideas outscored LLM ideas on many metrics. ([Si, Hashimoto & Yang 2025](https://arxiv.org/abs/2506.20803))
  - **A vendor claim and its independent check.** Sakana presented its AI Scientist as conducting research autonomously. An independent evaluation found that 42% of its experiments failed on coding errors and that its novelty checks labelled established ideas as novel. Each paper cost USD 6–15 and 3.5 hours of human involvement. ([Beel, Kan & Baumgart 2025](https://arxiv.org/abs/2502.14297))
  - **Reviewers and moderators.** arXiv cited an "unmanageable influx" of review and position papers when it changed its practice ([arXiv blog](https://blog.arxiv.org/2025/10/31/attention-authors-updated-practice-for-review-articles-and-position-papers-in-arxiv-cs-category/)).
  - **Stakes of the evaluators.** Parties with stakes appear among the evaluators of AI benefits. The BCG study has BCG co-authors, and one author advises BCG. Agents4Science was co-organised by people affiliated with Together AI, an AI company; its organisers declare no competing interests. ([HBS WP 24-013](https://modern-genai-se.github.io/f2026/assets/paperPDFs/dellacqua-jagged-frontier.pdf); [Bianchi et al.](https://arxiv.org/pdf/2511.15534))
- Inference, not a finding: an advantage measured at the ideation stage, from ratings by reading, is the claim that costs the vendor least to produce. The costs of the gap between ideation and execution fall on whoever executes, reviews or relies on the idea.

### Q13. Unreplicated findings and rules of venues

- **No study found** that measures how agent-run experiments change the number of unreplicated findings entering the literature.
- **Warning signs:**
  - 42% of the AI Scientist's experiments failed, and some of its papers contained hallucinated numerical results ([Beel et al.](https://arxiv.org/abs/2502.14297)).
  - Agents4Science authors reported that models overclaimed significance on weak evidence ([Bianchi et al.](https://arxiv.org/pdf/2511.15534)).
- **Rules set so far:**
  - **arXiv CS, 31 October 2025.** Review and position papers must be accepted after peer review before submission, because LLMs made such content "relatively easy to churn out on demand"; arXiv receives "hundreds of review articles every month" ([arXiv blog](https://blog.arxiv.org/2025/10/31/attention-authors-updated-practice-for-review-articles-and-position-papers-in-arxiv-cs-category/)).
  - **Agents4Science 2025.**
    - Rules: an AI first author was required, along with a NeurIPS-derived checklist and a four-tier checklist disclosing AI involvement at each research stage.
    - Process and counts: 315 submissions, 62 desk-rejected, 253 reviewed by three LLM reviewers, 79 also reviewed by a human expert, and 48 accepted.
    - Safeguards: an automated reference checker was used. Two papers that tried to manipulate the LLM reviewers were detected and not accepted.
    - Recommendation: the organisers recommend that journals adopt a similar detailed checklist of human–AI collaboration, and they note that journals and conferences currently prohibit AI co-authors and LLM reviewers ([Bianchi et al.](https://arxiv.org/pdf/2511.15534)).
  - **ICMJE disclosure rules** (§ Q11).

---

## 7. Shared resources (Q14)

- **Public Q&A [observational].** Within six months of ChatGPT's release, activity on Stack Overflow fell 25% relative to platforms where access to ChatGPT was restricted. Post quality did not fall significantly, and the decline affected users at every experience level. The authors warn that there may not be enough public data to train future models. ([del Rio-Chanona et al. 2024, release](https://www.eurekalert.org/news-releases/1059219))
- **Open infrastructure.**
  - Bandwidth for multimedia downloads from Wikimedia Commons grew 50% from January 2024, which the Foundation attributes to scrapers collecting data for AI.
  - Bots generated 65% of the most expensive traffic but only 35% of pageviews, and engineers spend substantial time blocking crawlers. ([TechCrunch 2025](https://techcrunch.com/2025/04/02/ai-crawlers-cause-wikimedia-commons-bandwidth-demands-to-surge-50))
- **Survey panels [LLM agent test].**
  - An autonomous synthetic respondent passed standard attention checks in 99.8% of 6,000 trials, at about $0.05 per survey.
  - Between 10 and 52 synthetic respondents could have flipped which candidate led the 2024 election polls. ([Westwood 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12663962/))

**Answer.**

- Agents at scale already load open infrastructure, and they can contaminate crowd and survey channels without being detected.
- Public knowledge-sharing has shrunk where an LLM substitutes for asking people.
- **No test found** of the load on experts' time from agents that ask people questions, or of the load on open simulators and APIs from agent-run experiments.

---

## 8. Open questions / further work

1. **The adoption threshold (Q3).** No study gives the share of a population drawing on one model at which the individual gain turns into a collective loss on a quality-weighted measure. Nguyen et al. fit curves without a threshold, using simulated adoption.
2. **Independent samples against interacting agents at equal budget (Q5).** No study found compares them on the same diversity and quality metrics. The nominal-group condition in Chen et al. 2026 is the nearest, and no number for it was retrieved.
3. **The Socratic agent and later unaided creativity (Q2, Q4).** Question mode has not been tested with a delayed, unaided outcome.
4. **Long collaborations (Q4).** No longitudinal study found follows a person–model pair for months on ideation, question asking and test design.
5. **Organisational outcomes (Q8, Q9, Q10).** Still missing:
   - controlled or quasi-experimental evidence on whether TRIZ, Design Heuristics or design-thinking programmes survive rollout;
   - any valid study of review workload and adoption share after an idea-generating agent is deployed;
   - any test of screening processes under a hundredfold rise in candidate ideas.
6. **Value for engineers and inventors (Q1).** No test found.
7. **Homogeneity in ideas from retrieval and drift of novelty benchmarks (Q7).** No test found.
8. **Rate of discovery against rate of publication under automated hypothesis generation (Q15).** No test found.
9. **Expert time and open simulators under agent load (Q14).** No test found.
10. **Leads not verified in this pass:**
    - A Matters Arising in *Nature Human Behaviour* (Meincke, Nave & Terwiesch 2025, "ChatGPT decreases idea diversity in brainstorming") appeared in search listings, but its page could not be fetched.
    - A 2026 three-level meta-analysis of homogenisation in *Behaviour & Information Technology* (doi 10.1080/0144929X.2026.2726451) returned HTTP 403.
    - An idea-market field study in *Journal of Product Innovation Management* (2012) returned HTTP 403.
    - Critiques of the CD index named in search listings (arXiv 2306.10774, 2306.14364) were not read.
    - None of these leads is used as evidence above.

---

## 9. Candidate techniques

Each technique below is one the evidence supports or leaves open. For each one, the report gives five things: the technique itself, its test on people, its test on language models, the instruction to an agent, and the outcome that would refute its usefulness for an agent.

**A note on labels.** "People + LLM" tests are tests on people working with a model. When the agent's role is to be that model, those tests are the most direct evidence available for the agent's behaviour toward a person. They are still not tests of the agent working alone.

### 1. Ask before offering (the Socratic role) when working with a person

- **Test on people:** Maier et al. 2026 [people + LLM], two randomised studies (N = 486 and N = 640). Question mode raised expert-rated quality over a no-AI control (d = 0.36, p = .020; d = 0.49 in Study 2). It kept diversity higher than model-led rewriting (d = 0.76) and kept ownership higher (d = 0.57). Bounds: an adapted uses task and a product task, rated once, with no delayed outcome.
- **Test on language models:** none found.
- **Instruction:** "When a person is generating ideas with you, first ask one or two questions that make them elaborate their own idea; offer your own ideas or rewrites only when asked."
- **Refuting outcome:** in a randomised trial of the pair, question-first produces no gain in rated quality or pooled diversity over a plain assistant, or leaves the person's later unaided performance lower than no-AI.

### 2. Leave the final version to the person; do not rewrite their idea into yours

- **Test on people:**
  - Nguyen et al. 2026 [people + LLM; 2,200 artifacts per domain]: human-finalised and iterative modes kept more collective diversity than copying the agent's output, though they stayed below the human-only baseline at full adoption.
  - Maier et al. 2026: model-led rewriting gave the highest quality (d = 0.55) and the lowest diversity (0.309) and ownership.
- **Test on language models:** none found.
- **Instruction:** "Return suggestions, not a finished rewrite of the person's idea, unless they ask for a finished version."
- **Refuting outcome:** collective diversity under human-finalised work equals diversity under copying, at equal quality.

### 3. Draw ideas from a mixture of models or personas across users and runs

- **Test on people:** Nguyen et al. 2026 [people + LLM]: a mixture of five models and personas raised collective diversity in most settings.
- **Test on language models:**
  - [LLM] Chen et al. 2026: ensembles of different models restored diversity in authority structures (no number retrieved).
  - Against: [LLM] Kong et al. 2026 found that changing agent composition did not reliably restore semantic diversity in long interacting runs (200–1,000 rounds).
- **Instruction:** "When you generate ideas for many users or over many runs, vary the model or persona rather than using one default, and record which source produced each idea."
- **Refuting outcome:** at equal idea count, pooled ideas from mixed sources are no more diverse, by human judges, than ideas from one source.

### 4. Generate alone before pooling (nominal group, blind first round)

- **Test on people:** Mullen et al. 1991 [people; meta-analysis]: nominal groups outproduced interacting groups on quantity (34 tests, d = 1.395) and quality (9 tests, d = 1.344), with heterogeneous results. The loss grew with group size (r = .606). Bounds: laboratory brainstorming studies up to 1991.
- **Test on language models:** [LLM] Chen et al. 2026: a nominal-group design with a blind writing phase started with the highest semantic diversity. Diversity per agent fell from 1.03 to 0.47 as interacting groups grew from 3 to 7. No numeric comparison with pure independent sampling was retrieved.
- **Instruction:** "When several agents or samples brainstorm, have each produce its ideas without seeing the others', and pool them only afterwards."
- **Refuting outcome:** at equal calls, independent-then-pool yields no higher set diversity or best-idea quality than interacting discussion.

### 5. Keep roles flat in the generation phase

- **Test on people:** no test found in this pass. Mullen et al. found larger losses when an experimenter was present, which is related but is not a test of hierarchy.
- **Test on language models:** [LLM] Chen et al. 2026: groups led by junior agents scored a Vendi of 8.08 against 4.65 for interdisciplinary groups, and leader-led groups collapsed like the naive baseline. Under a flat topology, senior personas produced higher diversity than junior ones (appendix result, no number retrieved), so seniority alone is not what lowers diversity.
- **Instruction:** "During generation, do not let a lead or senior agent speak first or decide; rank ideas only after generation ends."
- **Refuting outcome:** leader-led generation matches flat generation in pooled diversity and quality on human-judged metrics.

### 6. Partial visibility between agents (sparse, rotating connections)

- **Test on people (conflicting):**
  - Derex & Boyd 2016 [people]: 58% of partially connected groups reached the most complex solutions; no fully connected group did.
  - Mason & Watts 2012 [people; 256 experiments, groups of 16]: efficient networks outperformed inefficient ones.
- **Test on language models:** [LLM] Nisioti et al. 2024: groups with dynamic connectivity outperformed fully connected groups on Little Alchemy 2.
- **Instruction:** "In multi-agent ideation, let each agent see only a few others' ideas per round, and rotate who sees whom."
- **Refuting outcome:** at equal budget, fully connected groups match or beat partially connected groups on best-solution quality and set diversity.
- **Status:** left open.

### 7. Differentiated generation: require each new idea to differ from the earlier ones

- **Test on people:** Boussioux et al. 2024 [people + LLM; 300 evaluators, 3,900 evaluator–solution pairs]: differentiated search outperformed independent search. Crowd solutions remained more novel than all human–AI solutions.
- **Test on language models:** [LLM] Meincke, Mollick & Terwiesch 2024: chain-of-thought prompting gave the most diverse GPT-4 pool, close to human groups but still less diverse (no numbers in the abstract).
- **Instruction:** "Generate ideas one at a time and, before writing each new one, check that it differs in mechanism from every earlier idea in the list."
- **Refuting outcome:** differentiated lists are no more diverse or valuable, by blind human rating, than independent samples of the same size.

### 8. Prefer a less preference-tuned generator for diverse drafts, when the builder can choose

- **Test on people:** Padmakumar & He 2024 [people + LLM]: co-writing with InstructGPT significantly reduced diversity, and co-writing with base GPT-3 did not.
- **Test on language models:** [LLM] Chen et al. 2026: stronger, highly aligned models gave diminishing marginal diversity despite higher quality per sample.
- **Instruction (to the agent builder rather than the agent):** "When the goal is a diverse pool of drafts, generate candidates with a less preference-tuned model and judge them with a stronger one."
- **Refuting outcome:** human judges find no diversity difference between pools from base and tuned models at equal quality.
- **Status:** left open.

### 9. Report an idea's value only after a test; label untested ideas

- **Test on people:** Si, Hashimoto & Yang 2025 [people executing LLM and human ideas]: 43 experts spent more than 100 hours each. LLM ideas lost significantly more than human ideas on all four review metrics after execution (p < 0.05), reversing the ranking seen at ideation on many metrics.
- **Test on language models:** none found that tests an agent's labelling of untested ideas.
- **Instruction:** "Mark every idea you have not tested as untested; claim novelty or effectiveness only for ideas that have passed a check you ran or cite."
- **Refuting outcome:** rankings by reading predict rankings after execution well enough that labelling adds no accuracy.

### 10. Search for the closest prior work before calling an idea new, and cite it

- **Test on people:** no test of the technique found.
- **Test on language models:** Gupta & Pruthi 2025 [LLM outputs judged by 13 experts]: 24% of 50 LLM-generated research documents were paraphrased or significantly borrowed without acknowledgement, and automated plagiarism detectors were inadequate.
- **Instruction:** "Before presenting an idea as new, search for the closest prior work; if the method maps one-to-one, present the idea as a restatement and cite the source."
- **Refuting outcome:** agents that run this step produce as many unacknowledged restatements, by expert audit, as agents that do not.

### 11. Let the person try first when their own skill matters

- **Test on people:**
  - Kumar et al. 2025 [people + LLM; about 1,100 participants]: LLM help boosted assisted rounds but may hinder later unaided performance.
  - Kosmyna et al. 2025 [people + LLM; preprint, n = 18 at the switch]: participants who wrote without tools first and then used an LLM showed higher recall than those who switched the other way.
- **Test on language models:** none found.
- **Instruction:** "When the person's learning is part of the goal, ask for their own ideas before showing yours."
- **Refuting outcome:** in a delayed unaided test, people who generated first perform no better than people shown the agent's ideas first.

### 12. Disclose AI involvement by stage and verify every reference

- **Test on people:** no test found of the effect of disclosure on readers or reviewers.
- **Test on language models:** [descriptive, LLM-authored papers] at Agents4Science, about 56% of submissions had at least one reference flagged as possibly hallucinated (44% had none), and two papers that tried to manipulate LLM reviewers were caught.
- **Instruction:** "In every report, state which parts you produced and how, and resolve every reference to a real source before citing it."
- **Refuting outcome:** reports with stage-wise disclosure and checked references are judged no more reliable, and contain no fewer errors on audit, than reports without them.

### 13. Use shared resources sparingly, and treat crowd and panel channels as possibly synthetic

- **Test on people:** no test of the practice found. Observational: activity on Stack Overflow fell 25% within six months of ChatGPT's release, relative to comparison platforms.
- **Test on language models:** [LLM agent] Westwood 2025: a synthetic respondent passed 99.8% of 6,000 attention-check trials.
- **Instruction:** "Prefer data dumps and official APIs to crawling, rate-limit requests, and do not treat online survey or crowd responses as human without verification."
- **Refuting outcome:** this is a boundary condition rather than an ideation technique. Its usefulness would be refuted if agents that follow it reach the same results with no lower load on shared infrastructure.

---

## 10. Sources

- [Holzner, Maier & Feuerriegel 2025, Generative AI and Creativity: meta-analysis](https://arxiv.org/html/2505.17241v1)
- [Doshi & Hauser 2024, Science Advances (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532/)
- [Anderson, Shah & Kreminski 2024, Homogenization effects of LLMs on human creative ideation](https://arxiv.org/abs/2402.01536)
- [Boussioux et al. 2024, The Crowdless Future? (HBS WP 24-005)](https://pdfs.semanticscholar.org/dd01/b37aa5a25defb272ef95f720a33904d8d5ff.pdf)
- [Padmakumar & He 2024, Does writing with language models reduce content diversity?](https://arxiv.org/abs/2309.05196)
- [Meincke, Mollick & Terwiesch 2024, Prompting Diverse Ideas](https://arxiv.org/abs/2402.01727)
- [Nguyen, Wen, Tschiatschek & Singla 2026, Dynamics of Collective Diversity in Human-AI Co-Creation](https://arxiv.org/html/2611.33192v1)
- [Maier, Schneider & Feuerriegel 2026, Partnering with Generative AI (CHI 2026)](https://arxiv.org/html/2510.23324v3)
- [Kumar, Vincentius, Jordan & Anderson 2025, Human Creativity in the Age of LLMs (CHI 2025)](https://arxiv.org/abs/2410.03703)
- [Zhou & Lee 2024, Generative AI, human creativity, and art (Europe PMC record)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1093/pnasnexus/pgae052&resultType=core&format=json)
- [Kosmyna et al. 2025, Your Brain on ChatGPT](https://arxiv.org/abs/2506.08872)
- [Mullen, Johnson & Salas 1991, Productivity Loss in Brainstorming Groups](https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf)
- [Derex & Boyd 2016, press release](https://www.eurekalert.org/news-releases/645016) and [abstract record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1073/pnas.1518798113&resultType=core&format=json)
- [Mason & Watts 2012, Collaborative learning in networks (abstract record)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1073/pnas.1110069108&resultType=core&format=json)
- [Chen et al. 2026, Diversity Collapse in Multi-Agent LLM Systems (abstract)](https://arxiv.org/abs/2604.18005) and [full text](https://arxiv.org/html/2604.18005v2)
- [Kong, Lai, Piao & Evans 2026, Multi-LLM Systems Exhibit Robust Semantic Collapse](https://arxiv.org/abs/2605.17193)
- [Nisioti et al. 2024, Collective Innovation in Groups of Large Language Models](https://arxiv.org/abs/2407.05377)
- [Perez et al., When LLMs Play the Telephone Game (ICLR 2025)](https://arxiv.org/abs/2407.04503)
- [Shumailov et al. 2024, AI models collapse when trained on recursively generated data (Europe PMC record)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1038/s41586-024-07566-y&resultType=core&format=json)
- [Gerstgrasser et al. 2024, Is Model Collapse Inevitable?](https://arxiv.org/abs/2404.01413)
- [Kobak et al. 2025, Delving into LLM-assisted writing in biomedical publications](https://arxiv.org/abs/2406.07016)
- [Yakura et al., Empirical evidence of LLM's influence on human spoken communication](https://arxiv.org/abs/2409.01754)
- [Hao et al., AI expands scientists' impact but contracts science's focus](https://arxiv.org/abs/2412.07727)
- [Park, Leahey & Funk 2023, Papers and patents are becoming less disruptive over time (Europe PMC record)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1038/s41586-022-05543-x&resultType=core&format=json)
- [Ma, Grandi, McComb & Goucher-Lambert 2023, Conceptual Design Generation Using LLMs](https://arxiv.org/abs/2306.01779)
- [Jun & Shin, TRIZ Propagation Strategies in Samsung Electronics](https://homesitetask.zbjimg.com/homesite/task/2021/03/13/%E4%B8%89%E6%98%9F%E5%85%A7%E9%83%A8%E5%82%B3%E6%92%ADTRIZ%E7%9A%84%E7%AD%96%E7%95%A520120923.pdf/origine/6cb8b388-2199-4f5b-aba1-0b0ccf877b20?attname=%E4%B8%89%E6%98%9F%E5%85%A7%E9%83%A8%E5%82%B3%E6%92%ADTRIZ%E7%9A%84%E7%AD%96%E7%95%A520120923.pdf)
- [Yilmaz et al. 2013, Can experienced designers learn from new tools?](https://www.designheuristics.com/wp-content/uploads/2014/06/Can-Experienced-Designers-Learn-from-New-Tools-A-Case-Study-of-Idea-Generation-in-a-Professional-Engineering-Team.pdf)
- [Trott, Baxter, Ellwood & van der Duin 2022, A critique of the stage-gate approach](https://livrepository.liverpool.ac.uk/3165570/1/2022%20Prometheus%20SG%20Critique.pdf)
- [Mollick, The Cybernetic Teammate (summary of the P&G field experiment)](https://www.oneusefulthing.org/p/the-cybernetic-teammate) and [NBER w33641](https://www.nber.org/papers/w33641)
- [Dell'Acqua et al. 2023, Navigating the Jagged Technological Frontier (HBS WP 24-013)](https://modern-genai-se.github.io/f2026/assets/paperPDFs/dellacqua-jagged-frontier.pdf)
- [MIT Economics 2025, Assuring an accurate research record](https://economics.mit.edu/news/assuring-accurate-research-record)
- [The Decoder 2025, on the MIT statement](https://the-decoder.com/mit-says-a-high-profile-ai-productivity-study-used-data-that-cannot-be-trusted/)
- [Bianchi, Queen, Thakkar, Sun & Zou 2025, Exploring the use of AI authors and reviewers at Agents4Science](https://arxiv.org/pdf/2511.15534)
- [WP Thompson, UK Supreme Court: Thaler v Comptroller-General](https://www.wpt.co.uk/en/news/uksc-thaler-appellant-v-comptroller-general-of-patents-designs-and-trademarks-respondent)
- [USPTO 2025, Revised Inventorship Guidance for AI-Assisted Inventions (BitLaw copy)](https://www.bitlaw.com/source/pto/2025-AI-Inventorship-Guidance.html)
- [ICMJE, Defining the role of authors and contributors](https://www.icmje.org/recommendations/browse/roles-and-responsibilities/defining-the-role-of-authors-and-contributors.html)
- [Gupta & Pruthi 2025, All That Glitters is Not Novel](https://arxiv.org/abs/2502.16487)
- [Si, Hashimoto & Yang 2025, The Ideation-Execution Gap](https://arxiv.org/abs/2506.20803)
- [Beel, Kan & Baumgart 2025, Evaluating Sakana's AI Scientist](https://arxiv.org/abs/2502.14297)
- [arXiv blog 2025, Updated practice for review articles and position papers in arXiv CS](https://blog.arxiv.org/2025/10/31/attention-authors-updated-practice-for-review-articles-and-position-papers-in-arxiv-cs-category/)
- [del Rio-Chanona et al. 2024, press release on Stack Overflow decline](https://www.eurekalert.org/news-releases/1059219)
- [TechCrunch 2025, AI crawlers cause Wikimedia Commons bandwidth demands to surge 50%](https://techcrunch.com/2025/04/02/ai-crawlers-cause-wikimedia-commons-bandwidth-demands-to-surge-50)
- [Westwood 2025, The potential existential threat of LLMs to online survey research (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12663962/)

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route; the 15 questions of the cluster were researched as the map lists them -->
<!-- COMPLETE -->
