# Failure modes of model ideation

Cluster 7 of the question map `idea-generation-methods-questions.md`, researched 2026-12-12. All evidence on language models below is labelled "LM test". Evidence from tests on people is labelled "test on people". The field publishes monthly, and about half the sources below are 2026 preprints that have not been peer reviewed. Each finding carries the date of its source.

## 1. Summary

- **Convergence is real but smaller than the headline claim.** Under a stricter null, one reanalysis found that 28–44 % of same-prompt response pairs pass the 0.8 similarity threshold against 20–32 % of pairs that express different ideas (Schaeffer et al. 2026). So part of the "Artificial Hivemind" is just the shared shape of answering the same prompt, and a residual effect remains. Populations of models are far less varied than populations of people on standard creativity tasks, with effect sizes of 1.4 to 2.2 (Wenger & Kenett 2025). Duplication grows with scale: about 200 of 4,000 seed research ideas (about 5 %) were not duplicates (Si, Yang & Hashimoto 2024).
- **Most of the convergence is fixed before decoding.** Changing temperature and top-p moves it only a little. On a random-number task, no decoding setting made an aligned model as random as its base model (West & Potts 2025). In a metaphor task, the dominant idea stayed the same in 19 of 20 decoding cells (Fortier et al. 2026). Preference data favour typical text (typicality bias α ≈ 0.57) (Zhang et al. 2025). Convergence also appears in base models once they are prompted like an assistant (Fortier et al. 2026).
- **Prompt-level remedies help and stop short.** Chain-of-thought listing, verbalized sampling, rewordings, semantic stratification and pooling across vendors all raise measured diversity. None exceeded the diversity of a human population. The closest result, chain-of-thought at 0.255 against 0.243 for a pooled student set, carries confounds. Most remedies were measured by embeddings alone. One labelling probe found that a rewording which tripled an embedding-based diversity index did not raise the effective number of distinct ideas (Schaeffer et al. 2026).
- **Rated novelty does not survive execution.** In the only randomised execution study, 43 experts carried out ideas for about 103 hours each. Scores for LLM ideas fell by 1.0 to 2.0 points, while scores for human ideas barely moved. The pre-execution advantage disappeared (Si, Hashimoto & Yang 2025). LLM judges ranked research ideas at or near chance: 43–53 % agreement, against 56 % between human reviewers (Si et al. 2024).
- **Many apparently novel ideas are not new.** At least 24 % of 50 LLM research proposals were close paraphrases of existing work, and automated detectors missed them (Gupta & Pruthi 2025). Of 13 Erdős problems a Gemini-based system resolved out of 700 "open" ones, 8 already had published solutions (arXiv 2601.22401).
- **"No discovery from new connections" no longer holds as of 2026.** An unreleased OpenAI model disproved Erdős's 1946 unit distance conjecture by importing algebraic number theory, a field not used on the problem before. Nine mathematicians assessed the proof in a companion paper (Quanta, August 2026). Such successes have so far come where a strong external check exists. That fits the hypothesis that the bottleneck is testing and selection rather than generation, but no controlled study has separated the three.

## 2. Consolidated finding

Model ideation fails in three places, and the evidence ranks them by how firmly each is measured.

1. **Generation converges.** This is measured in many studies with large effect sizes. The measure behind most of them is embedding similarity, which tracks human judgements of meaning only moderately (ρ = 0.42; Qiu et al. 2026) and overstates how alike different models are.
2. **Selection by reading is unreliable, for models and people alike.** LLM judges sit near chance on research ideas (Si et al. 2024) and favour LLM hypotheses on novelty (Bao et al. 2026). People are also weak selectors. In Girotra et al. (2010), groups whose top generated ideas were clearly better lost that advantage on business value in the ideas they selected, and kept only part of it on purchase intent.
3. **Ideas meet no test before they are presented.** The single execution study shows that what reads well can lose most once carried out (Si et al. 2025). The one test of execution-guided search found large gains in two machine-learning environments. Gains saturated early, and reinforcement learning on the execution reward collapsed onto simple ideas (Si et al. 2026).

For an agent, this means two things. Prompt techniques that diversify generation are worth teaching, but they are not enough. The larger expected gains lie in deleting known ideas, checking prior art, and running a cheap test before an idea is written up. Of these, only the cheap test has a controlled LM result behind it, and only in domains with an automatic evaluator.

## 3. Evidence by question

### Q1. Documented failure modes and their size

Each failure mode is listed with its size and the strength of the evidence behind it.

| Failure mode | Size where measured | Source, design | Strength |
|--|--|--|--|
| Duplication within one model at scale | About 200 non-duplicates out of 4,000 seed ideas per topic (about 5 %). "Duplicate" means cosine similarity above 0.8 with an earlier idea. The unique count plateaued. | Si, Yang & Hashimoto 2024 (ICLR 2025), Claude-3.5-Sonnet ideation agent, 7 NLP topics | Single study, LM test |
| Intra-model repetition on open-ended prompts | Average pairwise similarity above 0.8 in 79 % of cases (50 samples × 100 queries, temperature 1.0, top-p 0.9) | Jiang et al. 2025 (NeurIPS 2025), 70+ models, text-embedding-3-small | Contested, see Q2 |
| Inter-model homogeneity | Average pairwise similarity between different models of 0.71–0.82 | Jiang et al. 2025 | Contested, see Q2 |
| Population-level homogeneity against people | Population variability on the Alternate Uses Task 0.459 (LLMs) vs 0.738 (humans), effect size 2.2. Forward Flow 2.0, Divergent Association Task 1.4. 7 models (one per family, 22 tested) vs 102 Prolific participants. | Wenger & Kenett 2025 (preprint) | Single study. Agrees with Terwiesch et al. 2026 (products) and Meincke et al. 2024 |
| Lower set-level diversity in product ideation | GPT-4 base pool mean cosine 0.377 vs 0.243 for 100 ideas pooled from MBA students | Meincke, Mollick & Terwiesch 2024 | Single domain |
| Low feasibility, judged by reading | Feasibility 6.34 (AI) vs 6.61 (human), **not significant** | Si et al. 2024, 49 ideas per condition, 79 expert reviewers | Weak at the rating stage. The loss appears after execution (Q8) |
| Novelty bought with feasibility (steered) | Raising the novelty weight from 1.0 to 4.0 raised novelty 6.4 → 7.3 and lowered feasibility 6.1 → 4.9 | LDC (arXiv 2412.14626), automatic GPT-4 reviewing agent by default | Single study, automatic judge |
| Ideas new only to the judge | At least 24 % of 50 LLM proposals were paraphrased or substantially borrowed. Source authors confirmed the cases, and plagiarism detectors missed them. | Gupta & Pruthi 2025 (ACL 2025), 13 experts | Single study. Authors call it a lower bound |
| False novelty verdicts by the pipeline itself | The AI Scientist's literature review labelled established ideas as novel, for example micro-batching for SGD. 42 % of experiments failed on coding errors, others produced flawed or misleading results, and some papers contained hallucinated numbers. | Beel, Kan & Baumgart 2025 (SIGIR Forum), independent evaluation | Single system |
| LLM judges near chance | Accuracy of 43.3–53.3 % across GPT-4o, Claude-3.5 and the AI Scientist reviewer, against human inter-reviewer consistency of 56.1 % | Si et al. 2024 | Single study. Agrees with Bao et al. 2026 |
| Missing null hypotheses | Every model proposed substantive null hypotheses far less often than human authors did. Non-reasoning models converged on similar hypotheses, and reasoning models matched human authors' diversity. | Bao et al. 2026 (preprint), 6,749 scientists, 25,139 rating sets | Single study, very large sample |

**Reading.** Homogeneity and duplication are the best-measured failures. Low feasibility is small when ideas are only read and large once they are executed. "New only to the judge" has one direct measurement (24 %) and several system-level examples.

### Q2. The Artificial Hivemind against a demanding null and human judgement

**Finding.** The effect survives a stricter null, but at a smaller size. No study has had people rate idea diversity in LLM populations against human populations. Embedding similarity overstates how alike different models are.

- **Original claim** (Jiang et al. 2025, NeurIPS 2025 D&B oral): intra-model repetition and inter-model homogeneity on Infinity-Chat, with figures as in Q1. Similarity was computed with text-embedding-3-small. The paper released 31,250 human annotations, which rate quality and preference rather than diversity. Correlation between model judges and human ratings dropped on items where annotators disagreed.
- **Reevaluation** (Schaeffer, Miranda, Kazdan, Chudnovsky & Koyejo 2026, arXiv 2609.33936, v2 6 Dec 2026):
  - The original null compared responses to *unrelated* prompts (median cosine about 0.11). Against a stricter null, same-prompt responses assigned to *different ideas*, 43.7 % of all same-prompt pairs exceed 0.8 vs 31.9 % of different-cluster pairs under geometric clustering, and 28.1 % vs 19.6 % under LLM labelling.
  - The flagship "metaphor about time" example is not two clusters. It is one dominant vehicle ("river", 80.5–90.2 %) plus a long tail, and "time" was the least diverse of 12 topics.
  - The original paper collected no human baseline of responses.
  - The authors state that they "do not resolve whether the Artificial Hivemind is real".
- **Multidimensional reanalysis** (Qiu, Hu, Ding & Underwood 2026, arXiv 2611.01549): 18 models released 2024–2026, 25 metrics.
  - Embedding similarity tracks human meaning judgements less well than sentence-level matching (ρ = 0.417 vs 0.606), and it does not significantly track human judgements of form (ρ = 0.140).
  - Across model releases, intra-model distances fell for 17 of 22 significantly changing metrics, while inter-model distances rose for 14 of 21. In short, models repeat themselves more but resemble one another less.
- **Supporting evidence:**
  - Wenger & Kenett (2025) used standard creativity tasks with a human population, and the gap was in concepts, not only wording (Q1).
  - A 2026 multilingual study (23 open-weight models, 13 languages) found intra-model homogeneity under every measure it used, with a gap that tracks the model's competence in the language (arXiv 2610.16755).
- **Human judgements of diversity exist only for comparisons between prompting conditions.** In the verbalized sampling study, 30 annotators rated pairs on a 4-point scale and confirmed the embedding-measured gain: poems 1.90 → 2.39, jokes 1.83 → 3.01 (Zhang et al. 2025).

**Bounds.** The original claim and both reanalyses rest on short creative or open-chat outputs, not on research ideas.

### Q3. Why samples and models converge: decoding, tuning, and the levers left to a builder

**Finding.** Decoding settings change the amount of convergence only modestly and rarely change *which* idea dominates. Post-training sharpens the convergence. The bias itself appears to come from pretraining: base models reproduce it when framed as an assistant.

- **Decoding, with the weights held fixed:**
  - Fortier, Chen & West (2026, arXiv 2608.11426) report the frequency of the dominant metaphor vehicle: 39 % at the default setting (temperature 1.0, top-p 0.9), 28 % at temperature 1.2, and 48 % at top-p 0.7. The dominant vehicle stayed the same in 19 of 20 topic × setting cells.
  - West & Potts (2025, COLM) swept temperature and top-p on a random-number task. No aligned setting reached the base model's default divergence from uniform (137). The closest was Tulu-SFT at temperature 2.5 (149). The authors conclude that decoding parameters "do not offer an easy way" to make aligned models better at randomness.
  - Jiang et al. (2025): under min-p at temperature 2.0, 61.2 % of pairs still exceeded 0.8.
  - A reanalysis found no advantage for min-p over baselines in quality, diversity or their trade-off (Schaeffer, Kazdan & Denisov-Blanch 2025, arXiv 2506.13681).
- **Post-training:**
  - RLHF "significantly reduces output diversity compared to SFT" (Kirk et al. 2024, ICLR; two base models, summarisation and instruction following).
  - Preference data show typicality bias: α̂ = 0.57 ± 0.07 on HelpSteer with Llama 3.1 405B Base as the typicality proxy, p < 10⁻¹⁴ (Zhang et al. 2025).
  - In the Tülu and OLMo pipelines, mean pairwise similarity rose from the SFT stage to the final model, for example from 0.706 to 0.807 for Tülu 3.1 8B (Fortier et al. 2026).
- **Pretraining:**
  - Base models showed instruct-like collapse when an assistant-style prefix ("Sure! Happy to help.") was added. Plain completion was the most diverse.
  - In SFT injection experiments, in-domain vehicles were learned from about one example. An out-of-distribution vehicle was adopted in 0 % of samples after a single injection and needed about 5–7 repetitions.
  - The authors read this as convergence that is latent in pretraining and revealed by SFT (Fortier et al. 2026). Their own stated limits are one probe task and one SFT base model.
- **Tests that separate decoding from tuning without touching weights:**
  1. Compare a base model with its aligned variants at identical decoding settings (West & Potts 2025).
  2. Sweep decoding with the weights fixed (Fortier et al. 2026).
  3. Re-frame the base model as an assistant (Fortier et al. 2026).
  4. Ask the aligned model to verbalize a distribution. Verbalized sampling on Tulu-70B after DPO kept about 66.8 % of base-model diversity, against 23.8 % for direct prompting (Zhang et al. 2025).
- **Levers still open to an agent builder:**
  - Prompt and system-prompt framing (strong evidence above).
  - Choice of model and mixing across vendors (Q4).
  - Access to a base model where one is offered.
  - Sampling parameters, which help only modestly.
  - **Tool permissions: no test found.**

### Q4. More instances, other models, personas and people as added population

**Finding.** More samples from one model add ideas at a falling rate. Other models add some diversity but, in the studies found, not human-population levels. Pooling across vendors and injecting heterogeneous personas or constraints came closest.

- **More instances of one model:**
  - About 5 % of 4,000 seed ideas were unique (Si et al. 2024).
  - Meincke et al. (2024) estimated the opportunity space a prompt can reach. It held about 3,700 unique ideas for the base prompt (13.8 % repetitive) and about 4,700 for chain-of-thought (11.7 %). The chain-of-thought advantage became negligible after about 750 ideas.
  - Terwiesch et al. (2026) found that coverage of the idea space grew steadily from 100 to 1,000 ideas without plateauing, almost reaching human-level coverage, though some regions explored by humans stayed hard to reach.
  - The conflict with Si et al.'s plateau is unresolved. Domains, thresholds and models differ.
- **Other models:**
  - Wenger & Kenett found a cross-family LLM population still far below humans. Five Llama models were not significantly more homogeneous than the broader set (0.441 vs 0.445, p = 0.41).
  - Qiu et al. (2026) found inter-model distances growing across 2024–2026 releases.
  - Terwiesch et al. (2026) found that newer models from different vendors were more diverse but still fell short of human-level diversity. Pooling across vendors raised diversity "almost to the level of human idea generation". The figures sit in the paper body, which this pass did not read.
  - Bao et al. (2026) found that reasoning models matched human authors in the diversity of hypotheses, while non-reasoning models converged.
- **Personas:**
  - Effects were small in Meincke et al. (2024): Steve Jobs 0.368 and "creative entrepreneur" 0.348, against a base of 0.377.
  - A "poet persona" rewording raised an embedding participation ratio from 13.8 to 44.8. In an idea-labelling probe on two rewordings, however, the effective number of ideas did not change significantly (Schaeffer et al. 2026).
  - Injecting heterogeneous elements, such as *randomly assigned* personas or functional design constraints, was effective in Terwiesch et al. (2026), but this pass did not see the figures.
- **People as contributors:**
  - A "creative agent" that used AI to generate solutions to open needs *identified by humans* was "particularly successful" at raising diversity (Terwiesch et al. 2026, figures not seen).
  - **Test on people**, the analogue of independent instances: across five data sets with 1,368 ideas, redundancy among parallel human ideators was "quite small in absolute terms". Estimated opportunity spaces held about 1,000 unique ideas in the narrowest domain and over 2,000 in broader ones. The ideas least similar to others "are not generally the most valuable ones" (Kornish & Ulrich 2011, *Management Science*). This warns against treating distinctness as value.

### Q5. Why prompting remedies recover only part of the lost diversity

**Finding.** Each tested remedy acts on the expression of the collapsed distribution within a session or a call. None acts on the shared prior that pretraining and post-training install. Most are measured by embeddings, which can rise without a rise in distinct ideas.

| Remedy | Result | Design and bounds |
|--|--|--|
| Chain-of-thought "list 100 titles, then make them bold and different, then describe" | Mean cosine 0.255 vs base 0.377 vs students 0.243. Opportunity space about 4,700 vs about 3,700 ideas | Meincke et al. 2024. GPT-4, 10 sessions × 100 ideas, products under $50 for students. **Confounds:** the CoT pool ran on gpt4-1106-preview while the others ran on gpt4-0314, and about 15 % of CoT runs that skipped step 2 were removed. The advantage vanished after about 750 ideas |
| Telling the model the cosine similarity of existing ideas, or seeding it with example ideas | 0.432 and 0.428: the *least* diverse pools of the 35 tested, against 0.377 for the base prompt | Meincke et al. 2024. Consistent with anchoring on the material fed back |
| "Be (very) creative" system prompt | Population variability 0.459 → 0.576, against 0.738 for humans | Wenger & Kenett 2025, Alternate Uses Task |
| Verbalized sampling ("give k responses with probabilities") | Diversity 1.6–2.1× direct prompting in creative writing. Human-rated diversity gains (Q2). Quality "comparable" per an LLM judge | Zhang et al. 2025. Poems, stories, jokes, dialogue, open QA. Works on top of temperature tuning, the two effects add |
| Five prompt rewordings | Each beat the baseline in 79.6–91.7 % of 108 cells (12 topics × 15 models × 3 scales × 3 metrics). Effective number of ideas unchanged in the labelling probe, and the unclassifiable fraction rose | Schaeffer et al. 2026. Embedding diversity only, quality not measured |
| Population-referential "diverge" instruction | Pairwise semantic distance +0.04 to +0.06. Quality proxies +0.25 to +0.38 SD | Ibrahim, Azad & Baten 2026 (arXiv 2605.30150). GPT-5.4, Claude Sonnet 4.6, Gemini 2.5 Pro. Stories, alternate uses, slogans. No human evaluation |
| Semantic direction stratification (one planning call assigns broad directions, then generate within each) | +0.13 to +0.25 in pairwise semantic distance, the best diversity gain per token | Same study, same bounds |
| Defixation prompting | "Simple prompting strategies can boost the originality" of solutions, while homogenization persists across models | IDEAFix 2026 (arXiv 2606.00875). Figures not seen |
| Pooling across vendors, CoT, injected personas or constraints | Diversity "almost to the level of human idea generation" | Terwiesch et al. 2026, figures not seen |

- **Which cause each remedy leaves intact.**
  - Verbalized sampling asks for the distribution rather than its mode, so it acts on the typicality-sharpened output of post-training (Zhang et al. 2025).
  - Chain-of-thought and stratification act on repetition within a list.
  - None of them changes which ideas the shared prior makes likely. "Creative" prompts left LLM populations far below human variability (Wenger & Kenett 2025), and the dominant metaphor survived every decoding change in Fortier et al. (2026).
  - This mapping of remedies to causes is an inference from the designs above. No study tested it directly.
- **Transfer across domains.** Chain-of-thought was tested in one product domain only. Rewordings were tested across 12 metaphor topics and verbalized sampling across several creative genres. **No test found** of whether a remedy tuned on consumer products carries over to research hypotheses.

### Q6. Deleting what matches "self" against rewarding distance

**Finding: no head-to-head test found.** The nearest evidence is mixed. Showing the model its own earlier output cut duplication in one study, while feeding similarity information back made pools less diverse in another. Diversity-aware *selection* beat plain refinement on a proxy rubric.

- **Appending titles of previously generated ideas** and asking the model to avoid them significantly reduced idea duplication (Si et al. 2024, their Table 20). Yet only about 5 % of ideas remained unique at 4,000.
- **Telling GPT-4 the cosine similarity of existing ideas** produced the *least* diverse pool of 35 strategies (0.432 against 0.377 for the base prompt) (Meincke et al. 2024).
- **Self-anchored regeneration** (the model sees its own ideas and must diverge) can reach strong final diversity. Its advantage shrank once token costs were counted: 0.157 diversity gain per 100k tokens for self–diverge, against 0.295 for stratification, on GPT-5.4 (Ibrahim et al. 2026).
- **Diversity-aware MMR-k refinement**, which selects candidates for refinement while penalising similarity to those already chosen, gave the highest yield of strong non-duplicate ideas and the lowest cost per such idea. Raw generation plus reranking produced none (Budgeted Subset Refinement, arXiv 2607.14118). The evaluation used a fixed rubric, with an external-judge check on 72 items.
- **Rewarding a scalar outcome without a diversity term collapses ideation.** Reinforcement learning on execution reward raised the average reward but not the upper bound, as models converged on simple ideas (Si et al. 2026).
- **Deletion against the prior literature** depends on a working novelty check, and the AI Scientist's check failed (Beel et al. 2025).
- **The immune-system framing** (delete what matches self) has no test in LM ideation that this pass could find. The human evidence in Kornish & Ulrich (2011) warns that the most distinct ideas are not the most valuable. A deletion rule should therefore remove *matches to known work*, not reward distance as such. This rule is an inference from the evidence, not a tested result.

### Q7. Novelty pressure, incoherence and feasibility

**Finding.** Raising temperature buys a little novelty and a comparable amount of incoherence. Steering for novelty costs feasibility. The only technique that raised novelty *and* held feasibility in a blinded expert review was a person selecting from many LLM ideas, which is a selection step, not a generation technique.

- **Temperature** (Peeperkorn et al. 2024, ICCC):
  - Setup: Llama-2-Chat 70B, temperatures 0.001–2.0, 31 stories rated by 36 people (Cronbach's α = .639).
  - Novelty β = 0.308 (SE 0.138) and incoherence β = 0.240 (SE 0.122), both p < .05. No effect on cohesion or typicality.
  - The authors find temperature a weak "creativity parameter".
- **Min-p** sampling, claimed to improve quality and diversity, showed no advantage on reanalysis of its own human data (Schaeffer et al. 2025).
- **Novelty steering** (LDC): novelty 6.4 → 7.3 while feasibility fell 6.1 → 4.9 as the novelty weight rose from 1 to 4.
- **Instructions to be creative.**
  - **Test on people** (Nusbaum, Silvia & Beaty 2014): within-person design, n = 141, "be creative" vs "be fluent". Creativity ratings rose by a large standardized effect (β = .47), and people produced about 2.1 fewer ideas (β = −.32). The authors cite about 20 earlier replications of the effect. People traded quantity for quality. Feasibility was not measured.
  - **LM test** (Wenger & Kenett 2025): "very creative" prompts raised population variability (0.459 → 0.576) without reaching humans.
- **Generation separated from evaluation.**
  - Si et al. (2024): in the "AI ideas + human rerank" condition, the study's first author chose the top ideas from the LLM pool, and blind reviewers rated them. The selected ideas scored novelty 5.81 and feasibility 6.44, against 5.64 and 6.34 for LLM-ranked AI ideas. Only 17 of its 49 ideas overlapped with the LLM ranker's choice.
  - Ibrahim et al. (2026): the diverge instruction raised automatic quality proxies (+0.25 to +0.38 SD) alongside diversity. There was no human evaluation, and feasibility was not measured.
  - **No test found** of an LM technique that separates generation from evaluation in time and shows, with human or execution measures, that novelty rose while feasibility held.

### Q8. Does the novelty advantage survive execution

**Finding: no.** In the one randomised execution study, the advantage of LLM ideas disappeared and per-review scores reversed. The per-idea reversal was not statistically significant.

- **Ideation stage** (Si, Yang & Hashimoto 2024; ICLR 2025): 49 expert writers, 79 expert reviewers, 49 ideas per condition. Novelty per idea was 5.62 (AI) vs 4.86 (human), p = 0.03, and 5.78 for AI + human rerank, p < 0.01.
- **Execution stage** (Si, Hashimoto & Yang 2025, arXiv 2506.20803; ICLR 2026):
  - Design: blinded, pre-registered randomised trial. 43 executors (from 66 onboarded) each carried out one randomly assigned idea within a three-month window, averaging about 103 hours (112.6 on human ideas, 93.7 on AI ideas). 19 human and 24 AI ideas, all prompting methods in NLP. 58 blinded reviewers wrote 181 reviews.
  - Change from ideation to execution score: novelty AI −1.049 vs human −0.010 (p = 0.025), excitement −1.760 vs +0.078 (p = 0.001), effectiveness −1.879 vs −0.052 (p = 0.003), overall −1.976 vs −0.628 (p = 0.004).
  - After execution, human ideas scored higher per review on excitement (4.52 vs 3.90), effectiveness (4.84 vs 4.12), soundness (5.38 vs 4.73) and overall (4.00 vs 3.41), all p = 0.01 after FDR correction. Novelty was not significant (4.93 vs 4.73, p = 0.21). Per idea, no metric differed significantly (p = 0.175–0.586).
  - Executors made a similar number of changes (2.9 human, 3.1 AI). Excluding the six AI ideas whose human evaluation was replaced by an automatic one left the conclusions unchanged.
- **Under which reviewers, domains and baselines the ranking changes:**
  - *LLM judges*: near chance on research ideas (Si et al. 2024). Across 25,139 expert rating sets, LLM judges' ratings clustered in the upper-moderate range and strongly favoured LLM hypotheses on novelty (Bao et al. 2026).
  - *Domain experts* (Bao et al. 2026): scientists favoured probable, familiar hypotheses over novel ones. They rated LLM hypotheses lowest in the social sciences, and senior respondents were less willing to pursue any LLM hypothesis. Respondents knew the hypotheses were AI-generated.
  - *Consumer products*: in product ideation, LLM ideas had higher average purchase intent and were 7 times more likely to rank in the top 10 %. Rephrasing human ideas in the AI's writing style did not change purchase intent (Terwiesch et al. 2026). Purchase intent is still a reading judgement, not a market outcome.
  - **No study found** that executes ideas outside NLP prompting methods.

### Q9. What misleads a judgement made by reading

**Finding.** Excitement at the ideation stage did not predict execution and, for AI ideas, ran against it. Reviewers' complaints point to missing implementation detail, which models are poor at spotting. One trained predictor of empirical outcomes beat experts.

- **Excitement misleads.** For AI ideas, ideation-stage excitement was moderately negatively correlated with execution (r = −0.321). Overall, ideation and execution scores were weakly correlated (Si et al. 2025).
- **Reviewers named specific weaknesses** in AI ideas: vague implementation details, misused or too-easy datasets, missing or unsuitable baselines, unrealistic assumptions, resource-heavy plans, weak motivation, and unawareness of prior attempts and best practice (Si et al. 2024). Execution reviews weighed rigour, missing baselines and ablations, compute cost and generality, while ideation reviews largely speculated about whether the method would work (Si et al. 2025).
- **Models do not find missing detail.** IdeaAMBIG (arXiv 2609.10539) covers 660 instances, 163 of them real-world gaps in research-method specifications. On the real-world gaps, the best of 13 LLMs reached a defect recovery rate of 9.6 %. Once the defect was annotated, the best model formulated a successful clarification 80.6 % of the time.
- **Fluent pitching did not explain the advantage in products.** Rephrasing human product ideas in AI style left purchase intent unchanged (Terwiesch et al. 2026).
- **Properties visible before execution that predict outcome:**
  - Wen et al. (2025, NeurIPS) predicted which of two ideas performs better on benchmarks. A fine-tuned GPT-4.1 with paper retrieval reached 77 % on 1,585 pairs published after its cutoff, and 64.4 % against 48.9 % for 25 human experts in NLP. It reached 63.6 % on unpublished ideas, including ideas from an AI ideation agent. Off-the-shelf models such as o3 performed about as well as random guessing.
  - Bao et al. (2026): a Qwen3-14B reward model trained on expert preferences beat state-of-the-art judge models by up to 27 % and exceeded agreement between reviewers.
  - Both are trained models, not a feature a reader can check. The only checkable feature with evidence is completeness of the implementation specification, and models are poor at checking it.

### Q10. Where a cheap test fits in the generate–rank–present pipeline

**Finding.** Ranking by reading is the weakest link in the typical pipeline. Putting execution before ranking produced large gains in machine-learning environments with automatic evaluators. Outside such environments, no test found.

- **The typical pipeline.** The Si et al. (2024) agent generated seed ideas, removed duplicates, ranked them with an LLM and presented the top ones. When the first author reranked the same pool instead, only 17 of the 49 selected ideas overlapped with the LLM ranker's choice, and the reranked set scored higher on every metric.
- **The AI Scientist** includes execution, but 42 % of experiments failed on coding errors and others produced flawed or misleading results (Beel et al. 2025).
- **Execution-guided search** (Si, Yang, Choi, Candès, Yang & Hashimoto 2026, arXiv 2601.14525; ICML 2026):
  - An automated executor implements and runs model-generated ideas in parallel.
  - Evolutionary search guided by execution results reached 69.4 % on a post-training task against 48.0 % for the GRPO baseline, and cut pre-training time to 19.7 minutes from 35.9 for the nanoGPT baseline, within ten search epochs.
  - Gains tended to saturate early. Reinforcement learning from execution reward improved the average but not the upper bound, because ideas collapsed onto simple ones.
- **Refinement and selection before any execution** (Budgeted Subset Refinement): raw generation plus reranking produced no research-strong non-duplicate idea under the rubric, and refinement was necessary. The authors state that their claims "do not substitute for expert review or execution-grounded validation".
- **Test on people** (Girotra, Terwiesch & Ulrich 2010; 44 students, 443 ideas, within-subjects):
  - Groups that first worked alone (hybrid structure) produced more ideas (28.45 vs 11.82 per group in 30 minutes) and better top-five *generated* ideas (business value 6.03 vs 5.18, purchase intent 6.20 vs 5.30).
  - In the top five ideas they *selected*, the business-value advantage disappeared (4.63 vs 4.77, not significant), and the purchase-intent advantage shrank (4.95 vs 4.63).
  - Selection lost much of the advantage gained at generation.
- **Where a cheap check fits.** It belongs between generation and ranking: a code pilot where an evaluator exists, and a prior-art search (Q11) and a specification-completeness check (Q9) everywhere. Only the code pilot has a controlled LM result.

### Q11. Restated published work presented as new

**Finding.** In the one direct audit, at least 24 % of LLM research proposals restated existing work. In the mathematical case, most AI "solutions" to open Erdős problems in one systematic study were literature finds. No study measured the share of a scientist's batch of hypotheses that are already published or untestable with the lab's resources.

- **Gupta & Pruthi (2025, ACL 2025 outstanding paper):**
  - 13 experts examined 50 LLM-generated research documents.
  - 24 % were paraphrased with a one-to-one methodological mapping or substantially borrowed, and the source authors confirmed the cases. The documents did not cite their original sources.
  - The rest showed varying degrees of similarity to existing work, with only a small fraction completely novel.
  - Automated plagiarism detectors were inadequate in controlled experiments.
- **Erdős problems:**
  - Gemini evaluated 700 "open" problems and resolved 13. By the arXiv abstract, 5 of the 13 were solved with apparently novel solutions and 8 by finding earlier solutions in the literature. Quanta reports four and nine.
  - The authors name literature identification at scale and "subconscious plagiarism" as risks (arXiv 2601.22401).
  - One claimed AI solution (Problem 333) had already been given by Erdős in a 1977 paper (Quanta 2026).
- **What tells a reviewer that an idea is new:**
  - The audit method that worked was an expert search for the closest prior work, confirmed with that work's authors (Gupta & Pruthi 2025). The AI Scientist's automated novelty assessment labelled known techniques as novel (Beel et al. 2025).
  - **No validated sign found** that a reviewer can read off an idea itself.
  - The question's figure of "twenty hypotheses handed to a scientist": **no study found**.

### Q12. Why models have made few discoveries from new connections

**Finding.** The premise needs updating. As of 2026, verified results exist that came from importing a method from a distant field. All verified cases sit where a strong external check exists. The evidence points at selection and testing as the larger bottleneck, but no controlled study separates generation, selection and test.

- **Against the premise:**
  - In May 2026 an unreleased OpenAI model produced a counterexample to Erdős's 1946 unit distance conjecture, which mathematicians had generally believed true. It used algebraic number theory, not previously applied to the problem.
  - A companion paper by nine mathematicians assessed the proof's correctness and importance. Gowers said that, had a human written it, he would have recommended it for the *Annals of Mathematics*. Related techniques then disproved a version of the sum-product conjecture for real numbers (Quanta, 3 Aug 2026).
  - Erdős Problem #728 is described as "the first Erdős problem … regarded as fully resolved autonomously by an AI system". GPT-5.2 Pro and Harmonic's Aristotle produced a formal proof in Lean (arXiv 2601.07421).
  - Quanta notes that Erdős problems vary widely in difficulty and significance, and cluster in number theory, combinatorics and graph theory, fields more accessible to LLMs.
- **Evidence for each locus:**
  - *Generation*: convergence and duplication (Q1–Q4). Models rarely propose null hypotheses (Bao et al. 2026).
  - *Selection*: LLM judges near chance (Si et al. 2024) and biased toward LLM ideas (Bao et al. 2026). People are weak selectors too (Girotra et al. 2010).
  - *Test*: rated quality reverses after execution (Si et al. 2025), and execution feedback gives large gains where it exists (Si et al. 2026).
  - The math successes used expert or formal verification, which is consistent with the testing account. This is an inference, not a tested comparison.
- **Gwern's diagnosis** ("LLM Daydreaming", 2025):
  - LLMs lack a background "default mode" process.
  - He proposes a loop that samples pairs of concepts, has a generator explore links between them and a critic filter the results, and promotes survivors into memory.
  - He gives no empirical test. He calls the process "highly expensive, because almost all combinations are useless", and leaves external "oracles" open because such a search is "dangerously self-adversarial".
  - **No test found** of the loop.

## 4. Techniques this cluster touches and the tests behind them

| Technique | Test on people | LM test |
|--|--|--|
| Chain-of-thought list-then-diversify | No test found | Meincke et al. 2024. Cosine 0.255 vs 0.377 base. Confounded by model version and dropped runs. Advantage gone after about 750 ideas |
| Persona prompts | No test found | Meincke 2024: small (0.368 vs 0.377). Schaeffer 2026: participation ratio ×3, effective ideas unchanged |
| Randomly assigned heterogeneous personas or constraints | No test found | Terwiesch et al. 2026: "effective", figures not seen |
| Instruction to be creative or original | Nusbaum et al. 2014, n = 141, within-person: creativity β = .47, fluency β = −.32, about 20 earlier replications cited | Wenger & Kenett 2025: 0.459 → 0.576 vs human 0.738 |
| Verbalized sampling | No test found | Zhang et al. 2025: 1.6–2.1× diversity. Human-rated diversity gains. Quality comparable by LLM judge |
| Semantic direction stratification | No test found | Ibrahim et al. 2026: +0.13 to +0.25 distance, best per token. Automatic proxies only |
| Population-referential "diverge" instruction | No test found | Ibrahim et al. 2026: +0.04 to +0.06 distance, quality proxies up |
| Showing prior ideas and forbidding repeats | No test found | Si 2024: duplication down, about 5 % unique at 4,000. Meincke 2024: similarity feedback made pools *less* diverse |
| Pooling across models or vendors | Girotra et al. 2010 (individual-then-group: 28.45 vs 11.82 ideas; best generated 6.03 vs 5.18). Kornish & Ulrich 2011 (low redundancy among parallel ideators) | Terwiesch 2026: "almost to the level of human idea generation", figures not seen. Wenger & Kenett: cross-family population still far below humans |
| Raising temperature | Not applicable | Peeperkorn 2024: novelty β 0.31, incoherence β 0.24. West & Potts 2025: does not restore base randomness |
| Min-p sampling | Not applicable | No advantage on reanalysis (Schaeffer et al. 2025). 61.2 % of pairs > 0.8 (Jiang 2025) |
| Base model or completion framing | Not applicable | West & Potts 2025: base won every originality contest. Fortier 2026: assistant framing most homogeneous |
| Diversity-aware selection (MMR) before refinement | No test found | Budgeted Subset Refinement 2026: best strong non-duplicate yield. Rubric proxy |
| Human or independent rerank of LLM ideas | Girotra 2010: group selection lost much of the generation gain | Si 2024: novelty 5.81, feasibility 6.44, overall 5.34 vs human 4.68. LLM ranker near chance |
| Execution before ranking | No test found in this pass | Si et al. 2026: 69.4 % vs 48.0 %. 19.7 vs 35.9 min |
| Outcome-prediction model as judge | Experts 48.9 % (Wen 2025) | Wen et al. 2025: 77 %, 64.4 % in NLP, 63.6 % on unpublished ideas |
| Prior-art check before claiming novelty | Expert audit found ≥ 24 % restated (Gupta & Pruthi 2025) | AI Scientist novelty assessment mislabelled known ideas (Beel 2025). Detectors inadequate |
| Implementation-completeness check | No test found | IdeaAMBIG 2026: best model's defect recovery 9.6 % on real gaps |
| Daydreaming loop (pairwise recombination plus critic) | No test found | No test found |
| Generating more ideas | Kornish & Ulrich 2011 | Si 2024 plateau. Terwiesch 2026 coverage still rising at 1,000 |
| Proposing null hypotheses | No test found | Bao 2026: models propose them far less than humans. Effect of an instruction to do so: no test found |

## 5. Open questions / further work

- **Diversity judged by people.** No study had people rate the diversity of research ideas from an LLM population against a human population. All population comparisons found use embeddings, which track human meaning judgements only moderately (Qiu et al. 2026).
- **Deletion against rewarding distance.** No head-to-head test exists of deleting matches to known ideas or prior literature against rewarding embedding distance, with human or execution outcomes.
- **Execution beyond machine learning.** Execution studies exist only for NLP prompting methods (Si 2025) and ML training environments (Si 2026). No test found in other sciences, in engineering design or in product ideation.
- **Untestable or already-published shares.** No study measured the share of a scientist's batch of LLM hypotheses that are already published or untestable with the lab's resources.
- **Separating generation, selection and test.** No controlled study separates the three as the cause of missing discoveries. The 2026 math cases are uncontrolled case reports.
- **Figures not read.** The body of Terwiesch et al. (2026), which holds the figures for vendor pooling, personas and constraints, was not read in this pass.
- **Conflict on scaling.** Si et al. 2024 report a plateau of unique ideas, while Terwiesch et al. 2026 report coverage still rising at 1,000 ideas. The conflict is unresolved.
- **Tool permissions.** No test found of tool permissions as a lever on convergence.

## 6. Sources

- Jiang et al. 2025, Artificial Hivemind — https://arxiv.org/abs/2510.22954 ; full text https://arxiv.org/html/2510.22954
- Schaeffer, Miranda, Kazdan, Chudnovsky & Koyejo 2026, How Strong Is the Evidence for the Artificial Hivemind? — https://arxiv.org/abs/2609.33936 ; https://arxiv.org/html/2609.33936
- Qiu, Hu, Ding & Underwood 2026, Revisiting LLM Homogeneity Through a Multidimensional Lens — https://arxiv.org/abs/2611.01549
- The Multilingual Artificial Hivemind 2026 — https://arxiv.org/abs/2610.16755
- Fortier, Chen & West 2026, Is Convergence Inevitable? — https://arxiv.org/abs/2608.11426 ; https://arxiv.org/html/2608.11426
- West & Potts 2025, Base Models Beat Aligned Models at Randomness and Creativity — https://arxiv.org/abs/2505.00047 ; https://arxiv.org/html/2505.00047
- Kirk et al. 2024, Understanding the Effects of RLHF on LLM Generalisation and Diversity — https://arxiv.org/abs/2310.06452
- Zhang et al. 2025, Verbalized Sampling — https://arxiv.org/abs/2510.01171 ; https://arxiv.org/html/2510.01171v3
- Peeperkorn, Kouwenhoven, Brown & Jordanous 2024, Is Temperature the Creativity Parameter of LLMs? — https://arxiv.org/abs/2405.00492 ; https://arxiv.org/html/2405.00492
- Schaeffer, Kazdan & Denisov-Blanch 2025, Min-p, Max Exaggeration — https://arxiv.org/abs/2506.13681
- LDC: Learning to Generate Research Ideas with Dynamic Control — https://arxiv.org/html/2412.14626v2
- Meincke, Mollick & Terwiesch 2024, Prompting Diverse Ideas — https://arxiv.org/pdf/2402.01727
- Terwiesch, Meincke, Girotra, Mollick, Nave & Ulrich 2026, AI and Its Impact on Creativity and Diversity — https://arxiv.org/abs/2607.27553 ; https://arxiv.org/pdf/2607.27553
- Wenger & Kenett 2025, We're Different, We're the Same — https://arxiv.org/abs/2501.19361 ; https://arxiv.org/html/2501.19361v1
- Ibrahim, Azad & Baten 2026, Anchorless Diversification for Parallel LLM Ideation — https://arxiv.org/abs/2605.30150 ; https://arxiv.org/html/2605.30150v1
- Budgeted Subset Refinement for Execution-Aware LLM Research Ideation 2026 — https://arxiv.org/abs/2607.14118
- Carichon et al. 2026, IDEAFix — https://arxiv.org/abs/2606.00875
- Si, Yang & Hashimoto 2024, Can LLMs Generate Novel Research Ideas? — https://arxiv.org/abs/2409.04109 ; https://arxiv.org/html/2409.04109
- Si, Hashimoto & Yang 2025, The Ideation–Execution Gap — https://arxiv.org/abs/2506.20803 ; https://arxiv.org/html/2506.20803
- Si, Yang, Choi, Candès, Yang & Hashimoto 2026, Towards Execution-Grounded Automated AI Research — https://arxiv.org/abs/2601.14525
- Wen et al. 2025, Predicting Empirical AI Research Outcomes with Language Models — https://arxiv.org/abs/2506.00794
- IdeaAMBIG 2026 — https://arxiv.org/abs/2609.10539
- Bao et al. 2026, Thousands of scientists find AI rarely says no in science / Contemporary AI lacks the imagination to diverge or negate in science — https://arxiv.org/abs/2606.08251
- Gupta & Pruthi 2025, All That Glitters is Not Novel — https://arxiv.org/abs/2502.16487 ; https://aclanthology.org/2025.acl-long.1249/
- Beel, Kan & Baumgart 2025, Evaluating Sakana's AI Scientist — https://arxiv.org/abs/2502.14297
- Semi-Autonomous Mathematics Discovery with Gemini: A Case Study on the Erdős Problems 2026 — https://arxiv.org/abs/2601.22401
- Resolution of Erdős Problem #728: a writeup of Aristotle's Lean proof 2026 — https://arxiv.org/abs/2601.07421
- Quanta Magazine, Why the Legendary Erdős Problems Are Falling to AI, 3 Aug 2026 — https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/
- Gwern 2025, LLM Daydreaming — https://gwern.net/ai-daydreaming
- Girotra, Terwiesch & Ulrich 2010, Idea Generation and the Quality of the Best Idea, Management Science 56(4) — https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Girotra-Terwiesch-Ulrich-(MS-2010).pdf
- Kornish & Ulrich 2011, Opportunity Spaces in Innovation, Management Science 57(1) — https://leeds-faculty.colorado.edu/kornish/LKpapers/Kornish-Ulrich-Opportunity-Spaces-MgtSci-2011.pdf
- Nusbaum, Silvia & Beaty 2014, Ready, Set, Create, Psychology of Aesthetics, Creativity, and the Arts — https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/122043/files/2020/08/2014b_Nusbaum_PACA.pdf

## 7. Candidate techniques

Each technique below is one the evidence supports or leaves open. Untested items appear only where this cluster's evidence bears on them directly.

**1. Plan the directions before generating (semantic stratification).**
- **Test on people:** no test found.
- **LM test:** Ibrahim et al. 2026. Three frontier models, stories, alternate uses and slogans, 150 outputs per cell. Pairwise semantic distance rose by +0.13 to +0.25, the best gain per token. Bounds: automatic quality proxies, no human evaluation.
- **Instruction:** "Before generating ideas, list five distinct directions the solution could take, then generate ideas within each direction separately."
- **Refuted if:** on research or product ideas rated blind by experts, stratified pools show no more distinct ideas (by human labelling) or no better best idea than an equal-token unstratified pool.

**2. Ask for a distribution, not an answer (verbalized sampling).**
- **Test on people:** no test found.
- **LM test:** Zhang et al. 2025. Creative writing, dialogue and open QA. Diversity 1.6–2.1× direct prompting, with gains confirmed by 30 human raters. Kept 66.8 % of base diversity vs 23.8 %. Bounds: quality judged by an LLM, creative genres only.
- **Instruction:** "Generate k candidate ideas with your estimated probability for each, and include low-probability candidates."
- **Refuted if:** on idea-generation tasks, human-labelled distinct ideas or blind-rated best-idea quality do not exceed direct prompting at equal cost.

**3. Delete matches to known work before ranking, rather than reward distance.**
- **Test on people:** no test found. Kornish & Ulrich 2011 found the least-similar ideas were not the most valuable, which argues against rewarding distance as such.
- **LM test:** partial. Appending earlier ideas cut duplication (Si et al. 2024). Similarity feedback made pools less diverse (Meincke et al. 2024). No head-to-head test found.
- **Instruction:** "Keep a list of ideas already generated and of the closest published work you found. Drop any candidate that matches an entry in substance, and record the match."
- **Refuted if:** at equal budget, deletion yields no more ideas that survive expert prior-art review, or no better execution outcomes, than plain generation.

**4. Check prior art before calling an idea new.**
- **Test on people:** an expert prior-art audit found at least 24 % of 50 LLM proposals restated existing work (Gupta & Pruthi 2025).
- **LM test:** automated novelty checks failed. The AI Scientist labelled known ideas novel (Beel et al. 2025), and detectors were inadequate (Gupta & Pruthi 2025).
- **Instruction:** "For each idea you would present as new, search for the closest prior work by mechanism, not by wording. State the closest match and the material difference, or drop the idea."
- **Refuted if:** ideas that passed the agent's check are flagged as restated by expert audit at the same rate as unchecked ideas.

**5. Run a cheap execution test before ranking, where an evaluator exists.**
- **Test on people:** no test found in this pass.
- **LM test:** Si et al. 2026. Execution-guided evolutionary search reached 69.4 % vs a 48.0 % GRPO baseline, and pre-training time fell to 19.7 vs 35.9 minutes, within ten epochs. Bounds: two ML environments, early saturation. RL on the same reward collapsed onto simple ideas.
- **Instruction:** "Before ranking ideas, implement the cheapest runnable version of each top candidate, record the result, and rank by results, not by how the idea reads."
- **Refuted if:** outside environments with an automatic evaluator, ideas ranked after pilots do no better in full execution than ideas ranked by reading, at equal cost.

**6. Do not rank by reading alone, and use an independent or outcome-trained judge.**
- **Test on people:** groups that generated better ideas lost much of that advantage when they selected (Girotra et al. 2010: selected business value 4.63 vs 4.77, not significant, against generated 6.03 vs 5.18).
- **LM test:** off-the-shelf LLM judges scored 43–53 % (Si et al. 2024). A judge trained on outcomes reached 77 %, against 48.9 % for experts in NLP (Wen et al. 2025).
- **Instruction:** "Never let the model that generated an idea be its only judge. Treat excitement at the reading stage as uninformative, and prefer evidence from a test or a judge validated on outcomes."
- **Refuted if:** self-judged rankings predict execution outcomes as well as independent or outcome-trained judges.

**7. Check the implementation specification for gaps.**
- **Test on people:** no test found.
- **LM test:** IdeaAMBIG 2026. The best model's defect recovery rate on real gaps was 9.6 % unaided, and its clarification success was 80.6 % once a gap was annotated.
- **Instruction:** "For each idea, write the dataset, baseline, metric and compute it needs. Mark every point where an implementer would have to guess."
- **Refuted if:** ideas that pass this check lose as much score from ideation to execution as ideas that skip it.

**8. Pool across models and inject heterogeneous personas or constraints at random.**
- **Test on people:** Girotra et al. 2010, independent work before pooling: 28.45 vs 11.82 ideas, best generated 6.03 vs 5.18. Kornish & Ulrich 2011: low redundancy among parallel ideators.
- **LM test:** Terwiesch et al. 2026 report diversity "almost to the level of human idea generation" (figures not seen). Wenger & Kenett 2025 found cross-family populations still far below humans.
- **Instruction:** "Generate candidate ideas in independent calls that differ in model, assigned persona and an imposed constraint, then pool them."
- **Refuted if:** pooled sets show no more human-labelled distinct ideas or no better best idea than one model at equal cost.

**9. Chain-of-thought list-then-diversify.**
- **Test on people:** no test found.
- **LM test:** Meincke et al. 2024. Cosine 0.255 vs 0.377, with confounds (model version, about 15 % of runs dropped). The advantage was gone after about 750 ideas.
- **Instruction:** "First list many short idea titles, then revise the list so that no two are alike, then expand each."
- **Refuted if:** with model version held constant and no runs dropped, the gain over the base prompt disappears.

**10. Instruct the model to be original, and expect fewer, better ideas.**
- **Test on people:** Nusbaum et al. 2014. n = 141, creativity β = .47, fluency β = −.32, about 20 earlier replications cited.
- **LM test:** Wenger & Kenett 2025. Population variability 0.459 → 0.576, still below humans (0.738).
- **Instruction:** "Aim for original ideas over many ideas."
- **Refuted if:** for an agent, blind-rated originality of its ideas does not rise relative to a "generate many" instruction.

**11. Do not rely on temperature or min-p for novelty.**
- **Test on people:** not applicable.
- **LM test:** temperature: novelty β 0.31 and incoherence β 0.24 (Peeperkorn et al. 2024). Min-p showed no advantage (Schaeffer et al. 2025). No aligned decoding setting restored base randomness (West & Potts 2025).
- **Instruction:** "Keep default sampling, and get variety from prompts and pooling rather than from higher temperature."
- **Refuted if:** a high-temperature setting yields more human-judged distinct and coherent ideas than the prompt techniques above at equal cost.

**12. State a null hypothesis beside each substantive one.**
- **Test on people:** no test found.
- **LM test:** models propose substantive nulls far less often than human authors (Bao et al. 2026). The effect of an instruction to do so: none found.
- **Instruction:** "For each hypothesis, state the null outcome and what result would favour it."
- **Refuted if:** the instruction does not change scientists' ratings of the hypotheses' probability or usefulness, or the rate at which they survive a test.

**13. Daydreaming loop (sample concept pairs, generate links, filter by a critic, then check externally).**
- **Test on people:** no test found.
- **LM test:** none found. Proposed by Gwern (2025), who calls it highly expensive.
- **Instruction:** "In idle budget, pair two unrelated concepts from your notes, look for a non-obvious link, and keep it only if an external check (code, derivation, prior-art search) supports it."
- **Refuted if:** at a fixed budget, the loop yields no idea that survives external checking at a higher rate than direct generation on the same problem.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route — the cluster's twelve questions were researched as one unit on the direct path -->
<!-- COMPLETE -->
