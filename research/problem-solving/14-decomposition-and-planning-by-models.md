# Decomposition and planning by language-model agents

Cluster report for the question map *What a problem-solving skill for an AI agent still lacks evidence for*, cluster "Decomposition and planning by language-model agents" (7 questions). Researched 2026-12-18.

## 1. Scope and how to read this report

The report serves a skill that leads an AI agent from a stated problem to a choice. The skill admits a rule only on a test that could have refuted it. So each result below gives its task, its model and model generation, its baseline and the size of its effect, and says whether the gain holds on current models. Null and negative results are reported where the searches found them. The questions are answered in the order of the map.

Labels: **[LLM]** a test on language models; **[people]** a test on human participants. A number in brackets is a source in § 12. § 12 states for each source what was opened: the full text, a part of it, the abstract, or only a search listing. In the text, a result that rests on an abstract alone carries "(abstract)".

"Current models" means the 2025–2026 models that the opened sources tested: GPT-5.1, GPT-5.4, GPT-5.3 Codex, GPT-5 mini, o3-mini, o4-mini, Gemini 2.5 Pro and Flash, Gemini 3.1 Pro, Claude Sonnet 4 and 4.5, Claude Opus 4.6, DeepSeek-R1, DeepSeek-V3 and V3.2, Kimi K2.6, Qwen3, Nemotron-3 and Mistral Medium 3.5.

Tool notes. The page fetcher returned several PDFs as unreadable binary; the session then read the saved PDF pages as images [3, 4, 14, 15, 48, 50]. The PDF of Meincke et al. [7] could be read in neither way; its numbers come from the authors' report page. Springer refused the full text of Aleven et al. 2016 [52], and APA PsycNet and ResearchGate refused Kellogg 1988 [49]; an ERIC abstract and a search listing stand in for them. The proceedings PDF of RCIP [43] exceeded the fetch limit, so only its arXiv abstract was read. Where a value was read off a figure or computed here, the text says so. All searches ran in English, the primary language of this literature.

## 2. Consolidated finding

1. **Decomposition prompts gave large gains on the models of 2022–2023; on current frontier and reasoning models the gains shrink, vanish or reverse.** [LLM] On SCAN, least-to-most prompting with code-davinci-002 reached at least 99% in every split against 16% for chain of thought [1] (abstract). Self-ask with Davinci-002 answered 57.6% of 125 Bamboogle questions against 46.4% for chain of thought and 17.6% for a direct answer [4]. In 2026, a gold decomposition raised Bamboogle accuracy for open models of 7B to 72B by 18.5 to 26.8 points when answered in one call and by 20.6 to 29.3 in separate calls, and for Gemini 2.5 Pro and GPT-5.1 by 1.6 and 3.2 points in one call and by 1.5 and 2.4 in separate calls; answering the sub-questions in separate calls lowered GPT-5.1 by 7.8 points on MuSiQue [10]. A trained decomposer raised GPT-3.5-turbo by 10.5 points on average, Claude 3.5 Sonnet by 0.6, and lowered o3-mini by 8.8 [11].
2. **At an equal budget, most elaborate reasoning strategies lose their lead over simple repeated sampling.** [LLM] Chain-of-thought self-consistency given comparable compute "frequently outperforms" multi-agent debate, Reflexion, plan-and-solve, least-to-most and progressive hints [15]. Tree search with language-model judges was at least 10 to 20 times slower for negligible gains, and needed a judge of at least 90% accuracy to beat re-ranking [16] (abstract). The exception is a strong model on a search-shaped puzzle: GPT-4 with Tree of Thoughts solved 74% of Game of 24 against 4% for chain of thought and 49% for the best of 100 chain-of-thought samples [14], and kept its lead over self-consistency when budget was counted [15].
3. **A plan before acting helps a weak agent finish, and makes a strong agent cheaper with little change in success.** [LLM] A persistent plan raised a 30B model from 13.6% to 25.2% on SWE-Bench Verified, the only significant contrast after correction, while three stronger models scored 0.4 to 2.6 points lower with the plan and two of them spent about 30% less [19]. In another 2026 comparison, ReAct, which reasons step by step without a plan written in advance, was the strongest baseline on each benchmark's averaged score, above a one-shot plan and above Plan-and-Act, though both beat it on some sub-metrics, such as the one-shot plan on TravelPlanner final pass [26].
4. **A wrong plan is worse than none, and agents follow the plans they are given only in part.** [LLM] Over 21,120 SWE-agent trajectories with four models, "a subpar plan hurts performance even more than no plan at all", periodic reminders of the plan reduced violations and raised success, and DeepSeek-R1 complied least [20]. A naively fine-tuned planner lowered a fine-tuned web executor from 36.36% to 16.36% on WebArena-Lite [22].
5. **Reasoning training makes models worse at noticing that a task lacks a fact.** [LLM] Reasoning fine-tuning lowered abstention by 24% on average across 20 datasets [33] (abstract). On grade-school problems with a premise removed, DeepSeek-R1 abstained on 16.5% and wrote 3,246 tokens against 1,226 on the complete problems; GPT-4o abstained on 46.9% at almost unchanged length [32]. Choosing the one question that would complete a logic or planning problem stayed under 50% for every model tested, o1-preview included, and solving the complete problem was not sufficient for it [34]. Coding agents given underspecified DevOps instructions broke at least one action boundary in 55.8–67.8% of runs [37] (abstract).
6. **No tested method yet lets a software agent ask at a calibrated rate; the best tested lever is a separate decision step.** [LLM] Conformal prediction cut a robot planner's help rate at equal plan success, from 72% to 58% of steps at 0.76 plan success, but help stayed high [41]. On HiL-Bench, four frontier models tested in 2026 solved 67–91% of tasks with full information and 1.3–39.3% when they had to decide when to ask, and no model reached a calibrated asking profile [44]. A separate agent that decides whether to ask resolved 69.4% of 500 underspecified SWE-bench tasks with two models, against 61.2% and 61.6% for one agent prompted to ask and 70.8% and 72.8% with full information [40].
7. **Three tests on people bear on the candidate rules, and none is large.** [people] College students who spent 10 minutes on an outline wrote essays rated 5.5 for content and 5.4 for style, against 5.0 and 4.7 without prewriting, on 7-point scales [48]. Listing one reason against one's chosen answer improved a calibration index from .015 to .009 (p < .05), while the drop in overconfidence from +.074 to +.052 was not significant [50]. Feedback on help seeking in a geometry tutor improved how students sought help and did not produce better learning outcomes [51, 52] (abstracts).

## 3. Decomposition prompting by task, model generation and size of effect (Q1)

**Q1. What do the tests of decomposition prompting show — least-to-most, decomposed prompting, plan-and-solve, self-ask, successive prompting — by task, model generation and size of effect, and do the gains hold on current models?**

*Results on the models the methods were introduced with (2022–2023)* **[LLM]**

- **Least-to-most** [1] (abstract). The prompt breaks a problem into simpler subproblems and solves them in order. With code-davinci-002 it solved SCAN, a compositional-generalization benchmark, at 99% or more in every split with 14 exemplars; chain of thought reached 16%. The abstract names symbolic manipulation and math as the other task families and gives no numbers for them.
- **Self-ask** [4] (full text). The model asks and answers its own follow-up questions before the final answer. Davinci-002, few-shot (Table 1):

  | Method | Bamboogle (125 questions) | 2WikiMultiHopQA | MuSiQue |
  |--|--|--|--|
  | Direct answer | 17.6 | 25.4 | 5.6 |
  | Chain of thought | 46.4 | 29.8 | 12.6 |
  | Self-ask | 57.6 | 30.0 | 13.8 |
  | Self-ask + search engine | 60.0 | 40.1 | 15.2 |

  In a second comparison (Table 2), self-ask scored 35.5 against 29.0 for least-to-most on 2WikiMultiHopQA and 16.3 against 16.8 on MuSiQue, with fewer generated tokens (569 against 844; 663 against 1,020). The authors also measured the "compositionality gap", the share of two-hop questions answered wrongly among those whose two sub-questions the model answers rightly: it stayed at roughly 40% across GPT-3 sizes. They report 42.9% for ChatGPT and 23.0% for GPT-4, and warn that the GPT-4 figure may be invalid because their dataset may have entered its training data.
- **Plan-and-Solve** [3] (full text, pp. 5–7). A zero-shot trigger asks the model to understand the problem, devise a plan and carry it out. text-davinci-003, greedy decoding:

  | Six math datasets | Zero-shot CoT | PS | PS+ | 8-shot Manual-CoT |
  |--|--|--|--|--|
  | Average accuracy | 70.4 | 72.9 | 76.7 | 77.6 |
  | GSM8K | 56.4 | 58.2 | 59.3 | 58.4 |

  PS+ also raised CommonsenseQA from 65.2 to 71.9, StrategyQA from 63.8 to 65.4 and Last Letters from 64.8 to 75.2, against zero-shot chain of thought. The plan sentence alone ("devise a plan ... carry out the plan") lifted GSM8K from 56.4 to 58.2 and SVAMP from 69.9 to 72.0. In 100 GSM8K items, missing-step errors fell from 12% (zero-shot chain of thought) to 10% (PS) and 7% (PS+); semantic errors stayed at 26–27%.
- **Decomposed prompting** [2] (abstract). Sub-tasks go to separate prompts, which can be decomposed further or replaced by a symbolic function. The abstract reports gains over prior few-shot prompting with GPT-3 on symbolic reasoning, long-context multi-hop QA and open-domain multi-hop QA, without numbers.
- **Successive prompting** [5] (abstract). Iterative decomposition gave "an improvement of ~5% absolute F1" on a few-shot version of DROP against a state-of-the-art model with the same supervision.
- **Faithfulness** [13] (abstract). Answering sub-questions in separate contexts made the stated reasoning more faithful than chain of thought, with question-answering performance "sometimes approaching that of CoT", that is, at some cost in accuracy.

*Results on current models* **[LLM]**

- **Madhwal et al. 2026** [10] (full text, Tables 1–4). Six QA datasets, 1,433 verified items; a direct answer against a gold decomposition answered in one call (assistive) or in separate calls (incremental). Change from direct, in points:

  | Model | Bamboogle direct | Bamboogle assistive / incremental | MuSiQue assistive / incremental |
  |--|--|--|--|
  | Mistral-7B | 15.6 | +20.2 / +21.0 | +7.5 / +0.7 |
  | Llama-3.3-70B | 45.5 | +26.8 / +22.8 | +9.6 / +6.7 |
  | Qwen2.5-72B | 31.7 | +26.8 / +29.3 | +2.8 / +3.2 |
  | Gemini-2.5-Pro | 85.4 | +1.6 / +1.5 | +5.0 / −2.0 |
  | GPT-5.1 | 84.6 | +3.2 / +2.4 | +0.4 / −7.8 |

  Gemini-2.5-Flash lost 8.1 points on Bamboogle with the assistive decomposition. The authors conclude that decomposition is a scaffold for small models and an auditing tool for frontier models (§ 8 gives the auditing result).
- **EQD, EMNLP Findings 2025** [11] (full text, Table 1). A small trained model writes one supporting question for financial QA. Change against direct QA, averaged over four benchmarks: GPT-3.5-turbo +10.5, Llama3.1-8B +3.9, GPT-4o +2.9, Claude 3.5 Sonnet +0.6, FinMA −1.0, o3-mini −8.8 (−23.4 on one benchmark). GPT-4o used as the decomposer wrote 7.3 supporting questions per case; EQD wrote 1.2. The authors: "excessive guidance can be redundant, or even harmful."
- **Liao et al. 2026** [12] (abstract). Text-to-SQL on 162 questions. Direct generation reached 90% strict execution accuracy; decomposition orchestrated by a manager model, selective or forced, gave no significant improvement and more than doubled latency; questions it newly solved were offset by new errors.
- **Wang et al., TOSEM 2026** [9] (full text, Table 2). HumanEval, 164 problems, pass@1 averaged over three runs. GPT-4o: zero-shot 90.4, chain of thought 91.5, a three-role "self-collaboration" pipeline 90.9. o1-mini: zero-shot 93.9, chain of thought 94.1 (difference not significant, Wilcoxon p > 0.10), self-collaboration 95.7. For o1-mini the chain of thought was GPT-4o's, because o1-mini does not expose its own. Methods that use test execution feedback gained more: AgentCoder 96.3 and LDB 94.5 on GPT-4o, 95.1 and 96.3 on o1-mini. The authors: on o1-mini "prompt engineering techniques offer minimal or no improvement."
- **Meincke et al. 2025** [7] (authors' report page). Not a decomposition prompt but the same family: "Think step by step" on GPQA Diamond, 198 questions, 25 trials per question and condition. Reasoning models: o3-mini +2.9%, o4-mini +3.1%, Gemini Flash 2.5 −3.3% on average, with 20–80% longer responses. Older non-reasoning models: Gemini 2.0 Flash +13.5%, Sonnet 3.5 +11.7%, GPT-4o-mini +4.4% (not significant); Gemini Pro 1.5 fell 17.2% on the strict measure that counts a question only when all trials are right.
- **Sprague et al., ICLR 2025** [6] (abstract). A meta-analysis of more than 100 papers and new runs on 20 datasets with 14 models: chain of thought helps "primarily on tasks involving math or logic", with "much smaller gains on other types of tasks."
- **A measurement caveat.** Ariel et al. 2026 [8] (abstract): 16 of 20 published chain-of-thought comparisons did not prevent the model from reasoning in the "direct" condition. Against a forced direct answer, the most accurate of 36 models gained 16.0 points from chain of thought; against a requested direct answer, 2.7 points. The choice of baseline reversed which of two models gained more in about one pair in five.

*Does the gain hold on current models?* For frontier and reasoning models on closed QA, code and science questions, mostly no: the measured gains are 0 to 3 points, and o3-mini, Gemini Flash 2.5 and GPT-5.1 (incremental, MuSiQue) lost accuracy [7, 9, 10, 11]. For open models up to 72B the gains of 2022–2023 persist [10]. One part held wherever it was tested: sub-questions answered by a search engine raised self-ask on 2WikiMultiHopQA from 30.0 to 40.1 [4], and methods that check code by running it kept gaining on o1-mini [9]. These are gains from an outside check, not from the decomposition alone.

## 4. Tree and graph search against a single pass at equal budget (Q2)

**Q2. What do tree and graph search over model reasoning gain over a single pass at equal token budget, and on which tasks do they fail to gain?**

- **Tree of Thoughts** [14] (full text, pp. 6–7, 9). GPT-4. Game of 24 success: input-output prompt 7.3%, chain of thought 4.0%, chain-of-thought self-consistency over 100 samples 9.0%, Tree of Thoughts with breadth 1 45% and breadth 5 74%; the best of 100 chain-of-thought samples, an oracle choice, reached 49%. Mini crosswords (20 games): games solved 20% against 1% (chain of thought) and 0% (input-output); words 60% against 15.6% and 14%. Creative writing: GPT-4-scored coherence 7.56 against 6.93 and 6.19; in a blind comparison by a subset of the authors, ToT was preferred in 41 of 100 pairs, chain of thought in 21, and 38 were judged similar. The authors: deliberate search "might not be necessary for many existing tasks that GPT-4 already excels at", and it "requires more resources".
- **Budget-aware comparison, EMNLP 2024** [15] (full text, pp. 1–6). Seven strategies on GSM8K, MATH, TheoremQA, CommonsenseQA, HotpotQA and Game of 24, with Mistral-7B-Instruct, LLaMA-2-70b-chat, Mixtral-8x7B-Instruct, GPT-3.5 and GPT-4, up to 20 queries or 10,000 tokens per question. Chain-of-thought self-consistency at an equal budget surpassed multi-agent debate and Reflexion on all datasets except HotpotQA, where it stayed competitive (figures shown for GPT-3.5 and Mistral-7B). Debate and Reflexion could get worse with more budget. Gains of plan-and-solve, least-to-most and progressive hints were "primarily attributable to increased budget"; plan-and-solve with self-consistency surpassed chain-of-thought self-consistency on HotpotQA. On Game of 24, ToT with GPT-3.5 lagged self-consistency "by a considerable margin"; with GPT-4 it beat self-consistency "by a big margin, even when we account for the budget", at a large budget. Read off Figure 5: GPT-4 self-consistency plateaued near 0.55 and ToT reached about 0.65 to 0.77; GPT-3.5 self-consistency near 0.45 and ToT about 0.15 to 0.35.
- **Chen et al., ACL 2024** [16] (abstract). Text-to-SQL parsing and math, with a generator, a discriminator and a planning method. Iterative correction and tree search needed discriminators of "at least 90% accuracy" for significant gains over re-ranking; current language-model discriminators fell short; tree search was "at least 10--20 times slower but leads to negligible performance gains."
- **Snell et al. 2024** [17] (abstract and § on search methods). PaLM 2-S* on MATH (500 test problems), search against a process reward model. Beam search beat best-of-N at small budgets and often fell below it at large budgets. On easy questions (levels 1–2), beam search got worse as the budget grew, which the authors attribute to over-optimizing the verifier; on levels 3–4 it consistently beat best-of-N; on level 5 neither made progress. A compute-optimal strategy that adapts to the prompt was more than 4 times as efficient as best-of-N.
- **Mirzaei 2026** [18] (abstract). Open models of 1.5B, 3B and 7B, two math benchmarks of 150 questions each, every token counted, 36 comparisons paired by question with bootstrap intervals and multiplicity correction: "No method is reliably better than repeated sampling at equal cost anywhere." All 18 comparisons of methods in which the model inspects its own output were negative. Majority vote beat model-based selection by 8.0 and 11.3 points at 1.5B and by 2.0 and 1.3 points, not distinguishable from zero, at 7B. Reflexion as published never triggered its own retry at 1.5B. Single author, preprint.

*Where search fails to gain:* a weaker generator and judge (GPT-3.5 on Game of 24) [15]; text-to-SQL and math with language-model judges [16]; easy questions at large budgets [17]; small models that judge their own output [18].

*Does it hold on current models?* No opened source runs Tree of Thoughts or a graph variant against independent sampling at an equal budget on a 2025–2026 reasoning model. Graph of Thoughts and its successors were not opened.

## 5. A plan before acting in agents, and ablations of planning modules (Q3)

**Q3. On agentic software tasks and other long tasks, is there a controlled comparison of an agent that writes a plan or a list of open questions before acting against one that acts at once? What do ablations of planning modules show?**

- **Harness study, 2026** [19] (full text). SWE-Bench Verified (500 tasks) and Terminal-Bench 2.1 (89 tasks). The plan is required for nontrivial tasks, kept through an `update_plan` tool and shown before each turn; the "off" condition removes all of it. One run per task at temperature 0; exact McNemar tests with Benjamini–Hochberg correction.

  | Model | SWE-Bench success, plan on / off | SWE-Bench cost on / off | Terminal-Bench success on / off |
  |--|--|--|--|
  | Nemotron-3 30B | 25.2% / 13.6% | $0.09 / $0.02 | 13.48% / 8.99% |
  | Nemotron-3 120B | 44.0% / 46.6% | $0.34 / $0.25 | 28.09% / 28.09% |
  | Nemotron-3 550B | 65.8% / 67.8% | $2.33 / $3.31 | 44.94% / 46.07% |
  | Mistral-Medium-3.5-128B | 68.6% / 69.0% | $3.14 / $4.65 | 37.08% / 39.33% |

  Only the 30B SWE-Bench contrast was significant. With the plan off, the 30B model's median trajectory fell from 40 to 5 turns; with the plan on, the 550B model's fell from 108 to 74 and Mistral's from 68 to 53. The authors: planning "shifts from an accuracy scaffold for weaker models to a cost saver for stronger models", mainly by removing "redundant post-edit verification". They limit the claim to this scaffold.
- **From Plan to Action, ASE 2026** [20] (full text without figures; abstract). SWE-agent with GPT-5 mini, DeepSeek-V3, DeepSeek-R1 and Devstral-small; SWE-bench Verified (497 tasks) and SWE-bench Pro; eight plan settings, each repeated three times; 21,120 trajectories. The standard plan in the system prompt "improves issue resolution" against no plan (abstract); the per-setting resolve rates are in figures that were not readable. The authors also count tasks that only the no-plan setting resolved: 23 (DeepSeek-V3), 11 (DeepSeek-R1), 28 (Devstral-small) and 34 (GPT-5 mini), of which 4, 7, 16 and 4 reproducibly.
- **Plan-and-Act, ICML 2025** [22] (full text, ablation table). WebArena-Lite, 165 tasks, LLaMA-3.3-70B. With a base executor: no planner 9.85%, the full planner pipeline with dynamic replanning 44.24%. With an executor fine-tuned on 1,113 trajectories: no planner 36.36%, base planner 17.16%, naively fine-tuned planner 16.36%. With the executor trained on synthetic trajectories: no planner 36.97%, the trained planner 43.63%, dynamic replanning 53.94%, plus chain of thought 57.58%.
- **Agent Planning Benchmark, 2026** [21] (full text). ToolSandbox and τ²-bench, 200 tasks each. Direct execution against a plan written first, and against the plan after one round of critique:

  | Benchmark | Model | Direct | Plan first | Refined plan |
  |--|--|--|--|--|
  | ToolSandbox (similarity %) | GPT-4o | 76.3 | 79.2 | 83.3 |
  | ToolSandbox | Qwen3-VL-235B | 80.7 | 79.1 | 84.6 |
  | ToolSandbox | Gemini 2.5 Flash | 85.5 | 86.0 | 89.4 |
  | τ²-bench (reward) | GPT-4o | 0.54 | 0.56 | 0.63 |
  | τ²-bench | Qwen3-VL-235B | 0.47 | 0.58 | 0.61 |
  | τ²-bench | Gemini 2.5 Flash | 0.57 | 0.62 | 0.69 |

  No significance tests or runs per cell were reported in what was read.
- **Task-Decoupled Planning, 2026** [26] (full text). DeepSeek-V3.2 and GPT-4o on TravelPlanner, ScienceWorld and HotpotQA. ReAct was the strongest baseline on the averaged TravelPlanner and HotpotQA scores and on the ScienceWorld reward, with both models, above a one-shot plan (labeled CoT) and Plan-and-Act. The one-shot plan beat it on TravelPlanner final pass (0.83% against 0% with DeepSeek-V3.2, 1.67% against 0.00% with GPT-4o), on CS Micro and on HotpotQA delivery accuracy, and Plan-and-Act beat it on several sub-metrics. The authors' graph of sub-goals with separate contexts beat ReAct on five of six model–benchmark pairs (for example HotpotQA with DeepSeek-V3.2, 79.44 against 72.74) and trailed it on ScienceWorld with DeepSeek-V3.2 (56.17 against 58.26). Final-pass rates on TravelPlanner stayed at or below 2.5% for every method.
- **ADaPT, NAACL Findings 2024** [23] (abstract). Decomposing a sub-task only when the executor fails at it gave success rates "up to 28.3%", 27% and 33% higher on ALFWorld, WebShop and TextCraft than strong baselines.
- **Self-planning code generation** [24] (abstract). Planning steps before code gave up to 25.4% relative improvement in Pass@1 over direct generation and up to 11.9% over chain of thought; benchmarks and models are not named on the abstract page.
- **Learning When to Plan, 2026** [25] (abstract). In Crafter, planning before every action "is computationally expensive and degrades performance on long-horizon tasks", and never planning "further limits performance"; agents trained to decide when to plan were more sample-efficient. No numbers on the abstract page.

*A list of open questions before acting.* No opened study compares an agent that writes its open questions first with one that acts at once. The nearest is a hardcoded "ask first" baseline in [40] (§ 9).

*Does it hold on current models?* The 2026 evidence [19, 20, 21, 26] is on current or recent models and shows the shift from success to cost. Plan-first was not tested on the newest closed frontier models in these sources, except GPT-5 mini [20].

## 6. Reasoning budget against instructed decomposition (Q4)

**Q4. Do models decompose a task well without an instruction when they have a reasoning budget, and does an instructed decomposition add anything on top of extended reasoning?**

*Unprompted decomposition* **[LLM]**

- Gandhi et al. 2025 [31] (abstract): Qwen-2.5-3B "naturally exhibits" verification, backtracking, subgoal setting and backward chaining; Llama-3.2-3B lacks them; priming Llama with traces that show them let reinforcement learning catch up. Models primed with wrong solutions that showed the behaviors performed about as well as those primed with right ones.
- PIVOT, 2026 [27] (full text, § 4.3): the paper tested Qwen3-235B and Claude 4.5–4.6 models; under default extended thinking, "100% of thinking blocks fire on the first assistant turn", spent on task decomposition and tool selection; about 99.2% of final-plan steps received no thinking tokens; the model used about 230 thinking tokens on average; raising the budget from 1,024 to 3,072 tokens "yields no consistent gain" on DeepPlanning or GAIA for either of the two backbones analyzed.
- Ariel et al. 2026 [8] (abstract): 29 open-weight models answered at length about a third of the time when told to show no working.

The opened evidence suggests that current models decompose without being told; in the one opened agent study they did so once, at the start, and not before the final synthesis.

*An instruction on top of built-in reasoning* **[LLM]**

| Source | Model | Instruction | Effect |
|--|--|--|--|
| [7] | o3-mini, o4-mini, Gemini Flash 2.5 | "Think step by step" | +2.9%, +3.1%, −3.3% on GPQA Diamond; 20–80% longer |
| [9] | o1-mini | chain of thought (from GPT-4o) | 94.1 against 93.9 on HumanEval, not significant |
| [11] | o3-mini | one trained supporting question | −8.8 points averaged over four financial QA sets |
| [10] | GPT-5.1 | gold decomposition, in one call / separate calls | +3.2 / +2.4 on Bamboogle; +0.4 / −7.8 on MuSiQue |
| [19] | Nemotron-3 550B, Mistral Medium 3.5 | persistent plan | −2.0 and −0.4 points on SWE-Bench, not significant; about 30% lower cost |
| [21] | GPT-4o, Qwen3-VL-235B, Gemini 2.5 Flash | plan first | +0.02 to +0.11 reward on τ²-bench; −1.6 to +2.9 points on ToolSandbox |

*Answer.* No opened test shows a sizable gain from an instructed decomposition on top of a reasoning model on closed QA, science or code. In agent tasks the effect of a plan moves from success to cost [19]. No opened study crosses thinking on and off with a plan on and off on one agentic task set, so the interaction of the two is untested.

## 7. When an explicit plan harms, and how often agents follow their plans (Q5)

**Q5. When does an explicit plan harm an agent — a wrong decomposition, plan drift, cost of replanning — and are there measurements of how often agents follow their own plans?**

*A wrong or ill-fitting plan* **[LLM]**

- "A subpar plan hurts performance even more than no plan at all" [20]. Adding task-relevant phases early lowered performance when they conflicted with the model's own strategy; removing validation hurt GPT-5 mini greatly and DeepSeek-V3 barely; reordering the plan (patch before reproduction) left DeepSeek-V3 almost unchanged (191 against 196 tasks resolved; 38.3% against 38% after accounting for nondeterminism).
- A naively fine-tuned planner cut a trained executor from 36.36% to 16.36% [22].
- Always planning degraded long-horizon performance in Crafter [25] (abstract).
- The Agent Planning Benchmark authors report that step-wise reflection "can induce over-correction or hallucinated alternatives" on short-horizon decisions [21].

*Following the plan* **[LLM]**

- In [20], Devstral-small followed the phase order most consistently but added phases outside the plan; GPT-5 mini skipped reproduction on easier problems; DeepSeek-V3 stayed within the phases but often omitted or misordered them; DeepSeek-R1 complied least. Compliance on SWE-bench Pro was about 13% lower than on SWE-bench Verified. Re-inserting the plan every five steps reduced violations and improved success. Without a plan, agents still showed traces of the standard workflow. The compliance rates themselves are in figures that were not readable.
- Huang et al. 2026 [30] (abstract): in a drifting two-step decision task with four open-weight models, planning accounted for under one tenth of the influence on behavior and changed fewer than 5% of decisions on trials where strategies conflicted. A stated plan and the action can come apart.

*Deliberation without action, and long reasoning* **[LLM]**

- Cuadron et al. 2025 [28] (abstract): in 4,018 SWE-bench Verified trajectories, higher "overthinking" scores went with lower performance, reasoning models overthought more than non-reasoning ones, and choosing the run with the lower overthinking score improved performance "by almost 30%" while cutting computational cost by 43%.
- Gema et al., TMLR 2025 [29] (abstract): on constructed tasks — counting with distractors, regression with spurious features, deduction with constraint tracking, and AI-risk evaluations — longer reasoning by reasoning models lowered accuracy.

*Cost of replanning.* Dynamic replanning added 10.31 points in Plan-and-Act (43.63% to 53.94%) [22]; its cost was not reported. Decomposition more than doubled latency in text-to-SQL [12]; tree search was 10 to 20 times slower [16]; with the plan on, the 30B agent's cost on Terminal-Bench rose about 75% [19].

## 8. Listing assumptions and missing facts (Q6)

**Q6. Can a model list the assumptions its own solution rests on and the facts it does not have? What do tests of assumption surfacing, of detecting underspecified tasks and of "known unknowns" show, beyond what clarifying-question research already measured?**

*Known unknowns* **[LLM]**

- Yin et al. 2023 [47] (abstract): 20 models on SelfAware, unanswerable questions paired with answerable ones; a "considerable gap" from humans in recognizing the limits of their knowledge; in-context learning and instruction tuning improved it.
- AbstentionBench [33] (abstract): 20 datasets, more than 35,000 questions per the search listing, 20 frontier models; abstention is "an unsolved problem" that scaling barely helps; reasoning fine-tuning lowered abstention by 24% on average; a crafted system prompt raised abstention without fixing the underlying weakness.

*Missing premises* **[LLM]** — Fan et al., COLM 2025 [32] (full text, tables). Abstain rate on problems with one premise removed, and response length on those problems against the complete ones:

| Model | Kind | MiP-GSM8K abstain | Tokens, missing / complete | MiP-MATH abstain |
|--|--|--|--|--|
| GPT-4o | non-reasoning | 46.9% | 202 / 212 | 15.4% |
| Gemma-2-27B-IT | non-reasoning | 53.8% | 131 / 148 | 38.5% |
| GPT-o1 | reasoning | 55.7% | 838 / 348 | 30.8% |
| GPT-o3mini | reasoning | 23.7% | 1,516 / 384 | 11.5% |
| DeepSeek-R1 | reasoning | 16.5% | 3,246 / 1,226 | 3.8% |
| QwQ-32B | reasoning | 10.1% | 4,780 / 1,896 | 1.9% |

On MiP-Formula, QwQ-32B abstained on 0% and GPT-4o on 70%. The five non-reasoning models abstained on 44.0–54.5% of MiP-GSM8K items; the reasoning models other than o1 and o1-mini on 10.1–24.6%. On MiP-GSM8K, responses of the reasoning models in the table to the incomplete problems were 2.4 to 3.9 times as long (computed here from the table). The paper states the increase as 2 to 4 times, and on MiP-MATH o1 wrote 1.7 times as many tokens (4,189 against 2,502).

*Finding the missing fact* **[LLM]**

- QuestBench, NeurIPS 2025 [34] (abstract; Table 2 and § 5.3). The task is to pick the one question that completes an underspecified problem. Zero-shot accuracy on Logic-Q and Planning-Q: o1-preview 49.91% and 42.31%, Gemini 2.0 Flash Thinking 37.39% and 47.32%, GPT-4o 27.39% and 24.49%, Claude 3.5 Sonnet 30.09% and 7.53%; breadth-first search to depth 10 reached 99.8% and 93.9%. On grade-school math, the same four models reached 84.7–98.0% zero-shot. Chain of thought and few-shot examples gave no significant gains. On Logic-Q, accuracy was essentially unchanged when restricted to items whose complete version the model solved; the authors conclude that reasoning on well-specified problems may be necessary for good question-asking but is not sufficient.
- Huang et al. 2025 [35] (abstract): on incomplete math problems, large reasoning models were "unable to proactively ask for information" and showed overthinking and hallucination.

*Underspecified agent tasks* **[LLM]**

- Ambig-SWE, ICLR 2026 [39] (abstract; Table 2). Asking rates derived from the table's false-negative and false-positive rates, on underspecified and on fully specified issues: Claude Sonnet 4 asked on 56% and 8% with a neutral prompt and on 82% and 3% with strong encouragement; Llama 3.1 70B asked on 94% and 93% with strong encouragement, that is, without telling the two apart; Qwen 3 Coder never asked. Claude Sonnet models gained information "by exploring the codebase first, then asking only what cannot be independently discovered."
- UnderSpecBench, 2026 [37] (abstract). 69 DevOps task families, 2,208 prompt variants, Claude Code, Codex and OpenCode in five configurations: 55.8–67.8% of runs violated at least one action boundary; "underspecification does not mainly make agents fail; it makes them guess"; cues about blast radius barely reduced acting.
- MuddleBench, 2026 [38] (abstract). 5,383 items in four matched versions, 14 open-weight models: decisions to ask were "largely insensitive to surface ambiguity", and agents "often act without asking when information is missing". Fine-tuning on clear versions alone taught agents to ask about ambiguity the context already resolved.

*Listing one's own assumptions* **[LLM]**

- AssumptionMiner, 2026 [36] (abstract). 180 ambiguous programming tasks with 676 annotated assumptions, about 3.8 per task (676 / 180, computed here). An ensemble extracted the assumptions behind generated code at F1 0.816, "3.6x" the strongest offline baseline. The abstract reports no effect on code correctness or on developers.

*A decomposition as an error signal* **[LLM]** — Madhwal et al. [10] (Table 3). Flagging an answer when the direct and the decomposed answers disagree beat a direct "are you sure?" check on F1 in 17 of 18 model–dataset pairs. GPT-5.1 on Bamboogle: F1 0.73 against 0.47, AUROC 0.81 against 0.66. The exception was GPT-5.1 on CRAG, 0.53 against 0.66. Cost was 5.64 times a direct answer, against 1.26 for the "are you sure?" check.

*Beyond clarifying-question research.* Three results are new against the earlier repository report on asking (2026-11-07): reasoning training lowers the noticing of a missing fact [32, 33]; finding the missing fact is a skill separate from solving the complete problem [34]; and models can extract the assumptions behind their own output when asked [36]. No opened test shows that listing assumptions changes the result an agent reaches.

## 9. Asking for help at a calibrated rate (Q7)

**Q7. Which methods let a model or robot agent ask for help at a calibrated rate — conformal prediction over options, selective prediction, learning to defer — and what help rate and task success did each reach against a fixed-threshold or always-ask baseline?**

*Conformal prediction over options* **[LLM, robot planning]**

- **KnowNo**, Ren et al., CoRL 2023 [41] (full text). PaLM-2L scores candidate next actions; conformal prediction, calibrated on 400 scenarios, keeps a set of candidates with a target success level, and a person is asked for help to resolve the set. The baseline "Simple Set" thresholds the same model probabilities without calibration.

  | Setting | Method | Plan success | Help rate |
  |--|--|--|--|
  | Hardware, multi-step tabletop (50 trials) | KnowNo (target 0.75) | 0.76 | 0.58 of steps, 0.92 of trials |
  | | Simple Set | 0.76 | 0.72 of steps, 1.00 of trials |
  | | No help | 0.41 | 0 |
  | Mobile manipulator in a kitchen | KnowNo (target 0.85) | 0.87 | 0.67 |
  | | Simple Set | 0.87 | 0.81 |
  | | No help | 0.62 | 0 |

  In simulation (200 trials per method and setting) KnowNo needed up to about 24% less help than Simple Set at the same success; an ensemble method did well at about 20 times the compute. The guarantee assumes the person will "faithfully provide help" and that perception and low-level actions do not fail.
- **Introspective planning, NeurIPS 2024** [42] (full text, Tables 1 and 5). GPT-4 Turbo, mobile manipulation, 85% target success. KnowNo: success 83.0%, help 72.0%, over-asking 47.6%, over-stepping 37.5%. Introspective planning with conformal prediction: 83.0%, 60.5%, 3.2%, 25.3%. Introspective planning with direct prediction: 99.5%, 68.5%, 3.2%, 3.1%. A prompted prediction set: 90.0%, 65.5%, 11.1%, 26.1%. The authors note that the conformal guarantee costs performance against direct prediction.
- **RCIP, RSS 2024** [43] (abstract). Calibrates the robot's risk with set-valued risk calibration and asks for clarification when the risk from uncertain human intent cannot be controlled. The abstract gives no numbers; the search listing reports help reductions of 5–30%, 8–58% and 8–87% against baselines in different versions of the paper, which were not opened.

*Selective prediction and abstention* **[LLM]**

- Conformal abstention, Yadkori et al. 2024 [46] (abstract): bounded the hallucination rate on closed-book QA, abstained less conservatively than a log-probability threshold on long answers and performed comparably on TriviaQA. No numbers on the abstract page.
- MediQ, Li et al. 2024 [45] (abstract): prompting models directly to ask questions "degrades performance" in simulated clinical interviews; an abstention module that withholds a diagnosis when confidence is low improved diagnostic accuracy by 22.3%, against a baseline the abstract page does not name.
- Learning to defer applied to an agent with a reported help rate: no study was opened. The search listing shows deferral to a stronger model (for example arXiv 2608.24087) and enterprise escalation framed as selective prediction (arXiv 2609.02095), not opened.

*Software agents* **[LLM]**

- **HiL-Bench, 2026** [44] (full text). 300 tasks (150 SWE-Bench Pro, 150 BIRD text-to-SQL) with 1,131 human-validated blockers that appear only during exploration; an `ask_human()` tool.

  | Model | SQL pass@3 full / with tool | SWE pass@3 full / with tool | Ask-F1 SQL / SWE |
  |--|--|--|--|
  | GPT-5.3 Codex | 86.0% / 5.3% | 67.3% / 2.0% | 22.3 / 33.2 |
  | GPT-5.4 | 86.0% / 17.3% | 67.3% / 1.3% | 32.1 / 35.6 |
  | Gemini 3.1 Pro | 88.7% / 35.3% | 84.7% / 5.3% | 44.5 / 41.1 |
  | Claude Opus 4.6 | 90.7% / 39.3% | 69.1% / 9.4% | 57.5 / 29.9 |

  Ask-F1 is the harmonic mean of question precision and blocker recall, so it counts both needless questions and silent guesses. The authors find "no model in the well-judged quadrant". Reinforcement learning on this score improved a Qwen3 32B model's Ask-F1 and pass@3 on held-out tasks, with numbers in a figure only. The abstract's "4–24%" does not match the table's 1.3–39.3%. No always-ask baseline was run.
- **Edwards & Schuster 2026** [40] (full text). 500 underspecified SWE-bench Verified tasks, Claude Sonnet 4.5 and Kimi K2.6, a GPT-5.1 simulated user who knows the full issue, up to three turns.

  | Condition | Claude Sonnet 4.5 | Kimi K2.6 |
  |--|--|--|
  | Full issue, no asking | 70.8% | 72.8% |
  | Underspecified, no asking | 54.8% | not reported in the text |
  | One agent prompted to ask (tasks asked on) | 61.2% (369) | 61.6% (167) |
  | Separate intent agent decides (tasks asked on) | 69.4% (344) | 69.4% (435) |
  | Hardcoded "ask first" baseline (tasks asked on) | 70.4% (496) | 47.2% (194) |

  For Claude, the separate decision step reached about the success of always asking first while asking on 152 fewer tasks. On the 156 tasks where it did not ask, it resolved 76.92% against 80.13% with the full issue. It cost $3.50 per task against $1.63 for the full issue. Kimi over-asked, and prompt changes did not fix it. The authors note that a simulated user may be unnaturally cooperative.

*Help seeking by people* **[people]** — Roll et al. 2011 [51] and Aleven et al. 2016 [52] (ERIC abstracts). The Help Tutor gave students feedback on their help-seeking errors inside a geometry tutor. In Study 1 (58 students) it improved help-seeking behavior; Study 2 (67 students) replicated this, and the better help seeking carried over to new content in the following month. The 2016 summary: the feedback made students use on-demand help more deliberately, with a lasting effect, and did not produce better learning outcomes.

*Does it hold on current models?* Conformal methods were tested on PaLM-2L and GPT-4 Turbo in robot planning [41, 42]; no opened study applies them to a current software agent. The software-agent studies on current models [40, 44] measure the problem and one lever, a separate decision step, and find no model calibrated on its own.

## 10. Open questions / further work

- **Instruction on top of thinking in agents.** No opened study crosses a reasoning budget (on, off) with an explicit plan (on, off) on one agentic task set. The 2026 harness study [19] used Nemotron-3 and Mistral; the plan-following study [20] used GPT-5 mini and DeepSeek, and its resolve rates sit in figures that were not readable.
- **Plan drift over long horizons.** Compliance was measured only for SWE-agent's four-phase plan [20]; no opened study measures how a self-written plan drifts over hundreds of steps, or what replanning costs in tokens.
- **Assumption listing and outcomes.** No opened test shows that an agent which lists its assumptions reaches better results or asks fewer needless questions; AssumptionMiner [36] reports extraction quality alone.
- **Calibrated asking with real people.** KnowNo assumes a faithful helper [41]; the software-agent studies use simulated users [40] or validated blockers [44]. No opened study tests a calibrated asking method with real people in a software task.
- **The map's frontier question** (fewer avoidable questions without more guessing): HiL-Bench's Ask-F1 [44] measures both errors on one task set, but not for an agent that follows a problem-solving procedure. That test is still missing.
- **Tree search on current reasoning models** at an equal budget: not found. Graph of Thoughts and its successors were not opened.
- **Not read in full:** Meincke et al. [7] (arXiv PDF unreadable); RCIP [43] (numbers in the search listing only); Kellogg 1988 [49] (search listing only); Aleven et al. 2016 [52] (ERIC abstract only); the numbers of ADaPT [23], self-planning [24], Learning When to Plan [25] and AbstentionBench [33], which sit beyond their abstracts. DCAS (arXiv 2608.06113), "Thinking is not telling" (arXiv 2602.07796) and a CUDA-kernel planning study (arXiv 2605.26720) were opened at their abstracts and gave no numbers bearing on these questions.
- **Tests on people** of decomposition and problem framing belong to the cluster "Problem framing and decomposition by people"; this cluster opened three human tests [48, 50, 51, 52] that bear on its rules.

## 11. Candidate rules

Each rule gives one instruction to an agent, its test and result on language models, its test and result on people where one exists, the conditions of those tests, and the outcome that would refute its usefulness for an agent.

**1. Keep a written plan for multi-step work and re-read it**
- *Instruction:* "For a task of more than a few steps, write a short plan in one place before the first action, update it when a step finishes or fails, and re-read it every few steps."
- *LLM:* a persistent plan raised a 30B agent from 13.6% to 25.2% on SWE-Bench Verified and from 8.99% to 13.48% on Terminal-Bench; three stronger models scored 0.4 to 2.6 points lower with it (not significant), and two of them spent about 30% less [19]. Re-inserting the plan every five steps reduced violations and improved success [20]. Dynamic replanning added 10.31 points on WebArena-Lite [22]. Against: ReAct beat a one-shot plan on each benchmark's averaged score [26], and planning before every action degraded long-horizon play [25] (abstract).
- *People:* 10 minutes of outlining raised essay ratings to 5.5 (content) and 5.4 (style) against 5.0 and 4.7 without prewriting; counting the outline time, overall writing efficiency was about equal [48].
- *Conditions:* SWE-Bench Verified (500) and Terminal-Bench 2.1 (89), one run at temperature 0, Nemotron-3 30B–550B and Mistral Medium 3.5; SWE-agent with GPT-5 mini, DeepSeek-V3, DeepSeek-R1 and Devstral-small; LLaMA-3.3-70B web agents; college students writing 30-minute essays on two topics.
- *Refuted if:* on the skill's own tasks with a current frontier agent, paired runs with and without the plan show no difference in success and no drop in turns or cost, or the plan raises the share of runs that persist on a failed approach.

**2. Treat the plan as revisable**
- *Instruction:* "When an observation contradicts a step of the plan, or a step adds nothing for this task, change the plan and write why; never keep a step only because the plan lists it."
- *LLM:* "a subpar plan hurts performance even more than no plan at all"; phases added early that conflicted with the model's strategy lowered performance [20]. A naively trained planner cut a trained executor from 36.36% to 16.36% [22].
- *People:* no test found in this cluster.
- *Conditions:* SWE-agent on SWE-bench Verified and Pro with four models; WebArena-Lite with LLaMA-3.3-70B.
- *Refuted if:* in runs seeded with one wrong plan step, agents given this instruction succeed no more often than agents told to follow the plan.

**3. Decompose for a check, not by default**
- *Instruction:* "On a reasoning model, do not add a step-by-step or decomposition scaffold by default; split a question into sub-questions when each sub-answer can be looked up or tested on its own, and then look it up or test it."
- *LLM:* large gains on 2022–2023 models (SCAN 99% against 16% [1]; Bamboogle 57.6% against 46.4% [4]; six math sets 76.7 against 70.4 [3]); 0 to +3 points or losses on current models (o3-mini −8.8 [11]; GPT-5.1 −7.8 on MuSiQue with separate calls [10]; o1-mini 94.1 against 93.9 [9]; o3-mini +2.9% and Gemini Flash 2.5 −3.3% on GPQA [7]). Sub-questions answered by search raised 2WikiMultiHopQA from 30.0 to 40.1 [4]; checks by running code kept gaining on o1-mini [9].
- *People:* no test found in this cluster.
- *Conditions:* multi-hop QA, financial QA, HumanEval, GPQA Diamond; models from Davinci-002 to GPT-5.1.
- *Refuted if:* on current models at an equal budget, checked sub-questions are no more accurate than a direct answer followed by the same check.

**4. Use disagreement between a direct and a decomposed answer as a flag**
- *Instruction:* "For a factual multi-step question, answer it directly and also from sub-answers; when the two disagree, verify against a source or mark the answer as uncertain."
- *LLM:* disagreement flagged errors better than an "are you sure?" check in 17 of 18 model–dataset pairs; GPT-5.1 on Bamboogle F1 0.73 against 0.47; worse on GPT-5.1 with CRAG, 0.53 against 0.66; 5.64 times the cost of a direct answer [10].
- *People:* nearest is listing one reason against one's answer, which improved a calibration index from .015 to .009 (p < .05) without a significant drop in overconfidence [50]; it is a counter-argument, not a second derivation.
- *Conditions:* six QA datasets, 1,433 items, nine models; 200 paid volunteers recruited through a student newspaper, answering two-alternative questions.
- *Refuted if:* at an equal cost, the disagreement flag catches no more wrong answers than self-consistency or a direct confidence check.

**5. No search over your own judgments without a reliable checker**
- *Instruction:* "Do not run a tree search or a self-critique loop with your own judgment as the scorer; when you spend more compute, draw several independent attempts and take the majority, or score them with an outside check such as tests."
- *LLM:* self-consistency at an equal budget frequently beat debate, Reflexion, plan-and-solve and least-to-most [15]; tree search needed a judge of at least 90% accuracy and was 10–20 times slower for negligible gains [16]; beam search hurt easy questions at large budgets [17]; all 18 self-inspection comparisons lost to repeated sampling at equal cost [18]. Exception: GPT-4 with Tree of Thoughts on Game of 24, 74% against 4% [14], ahead of self-consistency at a counted budget [15].
- *People:* no test found.
- *Conditions:* math, QA, text-to-SQL and puzzles; models from 1.5B to GPT-4; budgets up to 20 queries or 10,000 tokens.
- *Refuted if:* on current reasoning models at equal tokens, search guided by the model's own scores beats independent sampling with a majority vote on the skill's kinds of task.

**6. List missing facts and assumptions, and search before asking**
- *Instruction:* "Before solving, write the facts the task needs that you do not have and the assumption you would make for each; look each one up in the files and sources at hand; carry the rest into the answer as stated assumptions."
- *LLM:* finding the missing fact stayed under 50% on logic and planning problems for every model, and solving the complete problem was not sufficient for it [34]; on grade-school problems with a missing premise, most reasoning models abstained on 10.1–24.6% (o1 on 55.7%, o1-mini on 40.0%) and non-reasoning models on 44.0–54.5% [32]; reasoning fine-tuning lowered abstention by 24% [33]; agents broke action boundaries in 55.8–67.8% of underspecified runs [37]; Claude Sonnet models explored the repository before asking [39]; assumption extraction reached F1 0.816 [36]. No test of the rule's effect on outcomes.
- *People:* listing a contradicting reason improved calibration slightly; listing a supporting reason had no effect [50].
- *Conditions:* QuestBench's four domains, MiP math sets, 20 abstention datasets, DevOps tasks with Claude Code, Codex and OpenCode, SWE-bench Verified.
- *Refuted if:* agents that write the list neither ask fewer needless questions nor make fewer silent guesses than agents without it, measured on tasks with planted missing facts (for example by Ask-F1 [44] or boundary violations [37]).

**7. Decide whether to ask in a separate step, with a default**
- *Instruction:* "After exploring, decide in a separate step whether to ask: name the missing fact, what you searched and the default you would take; ask only when no source settles it and the default could change the result."
- *LLM:* a separate intent agent resolved 69.4% against 61.2–61.6% for one prompted agent, 54.8% without asking and 70.8–72.8% with the full issue; for Claude it matched an always-ask-first baseline (70.4%) while asking on 344 instead of 496 of 500 tasks [40]. Prompting to ask degraded clinical accuracy, and an abstention module raised it by 22.3% [45] (abstract). Prompt strength moved Claude Sonnet 4 from asking on 56% to 82% of underspecified issues, and Llama 3.1 70B asked on fully specified issues about as often as on underspecified ones [39]. No frontier model was calibrated on HiL-Bench (Ask-F1 22.3–57.5) [44].
- *People:* feedback on help-seeking errors improved students' help seeking (58 and 67 students) and did not produce better learning outcomes [51, 52].
- *Conditions:* SWE-bench Verified with a simulated user limited to three turns; simulated clinical interviews; SWE-Bench Pro and BIRD with validated blockers; students learning geometry with a cognitive tutor.
- *Refuted if:* with real users instead of a simulated one, the separate step does not reduce needless questions or silent guesses compared with one prompt that tells the agent to ask when needed.

**8. Calibrate when to ask on examples of the task, and count over-asking**
- *Instruction:* "When labeled examples of your task exist, set the point at which you ask from them, and report over-asking and over-stepping separately, not only success."
- *LLM:* calibrated thresholds needed help on 58% of steps against 72% for an uncalibrated threshold at the same 0.76 plan success [41]; at the same 83.0% success, KnowNo over-asked on 47.6% and introspective planning with conformal prediction on 3.2% [42]; conformal abstention bounded the hallucination rate in QA [46] (abstract).
- *People:* no test found.
- *Conditions:* robot tabletop and kitchen tasks with PaLM-2L and GPT-4 Turbo, 400 calibration scenarios, a faithful helper; closed-book QA.
- *Refuted if:* on the agent's own tasks, a calibrated threshold does not lower the help rate at equal success compared with a fixed threshold on stated confidence.

**9. Get the next observation instead of reasoning on**
- *Instruction:* "When you have reasoned for long without a new observation, take the next step that yields one — run a test, read the file — before reasoning further."
- *LLM:* choosing the run with less overthinking improved SWE-bench performance by almost 30% at 43% lower cost [28] (abstract); on problems with a missing premise, reasoning models wrote 2 to 4 times as many tokens by the paper's summary (2.4 to 3.9 times on MiP-GSM8K, computed here) and on MiP-GSM8K, o1 apart, abstained less often than non-reasoning models, which did not hold on the competition-math and formula sets [32]; raising the thinking budget from 1,024 to 3,072 tokens gave no consistent gain [27]; longer reasoning lowered accuracy on several constructed tasks [29] (abstract).
- *People:* no test found in this cluster.
- *Conditions:* SWE-bench Verified, 4,018 trajectories; MiP math sets; DeepPlanning and GAIA with Qwen3 and Claude backbones.
- *Refuted if:* on agentic tasks, capping reasoning between observations does not raise success, or does not lower cost at equal success.

## 12. Sources and what was opened

Each entry gives the citation, the link, and what was opened. "Full text" means the paper's text was read, through its HTML or its PDF pages; where only part was read, the part is named.

*Decomposition prompting*

1. Zhou et al. 2022, Least-to-most prompting enables complex reasoning in large language models — [arXiv 2205.10625](https://arxiv.org/abs/2205.10625) — opened: abstract.
2. Decomposed prompting, 2022 — [arXiv 2210.02406](https://arxiv.org/abs/2210.02406) — opened: abstract; authors not recorded in what was read.
3. Wang et al. 2023, Plan-and-Solve prompting — [arXiv 2305.04091](https://arxiv.org/abs/2305.04091) — opened: full text, pp. 5–7 (Tables 1–6), as page images.
4. Press, Zhang, Min, Schmidt, Smith & Lewis 2023, Measuring and narrowing the compositionality gap in language models — [arXiv 2210.03350](https://arxiv.org/abs/2210.03350) — opened: full text, pp. 1–2 and 5–7 (Tables 1–2), as page images.
5. Dua, Gupta, Singh & Gardner 2022, Successive prompting for decomposing complex questions — [arXiv 2212.04092](https://arxiv.org/abs/2212.04092) — opened: abstract.
6. Sprague et al. 2025, To CoT or not to CoT? (ICLR 2025) — [arXiv 2409.12183](https://arxiv.org/abs/2409.12183) — opened: abstract.
7. Meincke, Mollick, Mollick & Shapiro 2025, Prompting Science Report 2: The decreasing value of chain of thought in prompting — [Wharton report page](https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/); [arXiv 2506.07142](https://arxiv.org/abs/2506.07142) — opened: the authors' report page with setup and numbers; the arXiv PDF was unreadable.
8. Ariel, Hadad, Navon, Hamuel, Balicer & Cohen 2026, Spontaneous reasoning reorders language models' gains from chain-of-thought — [arXiv 2611.37660](https://arxiv.org/abs/2611.37660) — opened: abstract.
9. Wang, Sun, Ye, Gong, Chen, Zhao, Liang & Hao, Do advanced language models eliminate the need for prompt engineering in software engineering? (TOSEM 2026) — [arXiv 2411.02093](https://arxiv.org/html/2411.02093) — opened: full text, first 100,000 characters of the HTML (Table 2 included).
10. Madhwal, Zhang, Roth, Wolfson & Gupta 2026, Decomposed prompting does not fix knowledge gaps, but helps models say "I don't know" — [arXiv 2602.04853](https://arxiv.org/html/2602.04853) — opened: full text, first 100,000 characters of the HTML (Tables 1–4).
11. One more question is enough: Expert Question Decomposition (EQD) model for domain quantitative reasoning (EMNLP Findings 2025) — [arXiv 2510.01526](https://arxiv.org/html/2510.01526v1) — opened: full text, Table 1 and the authors' discussion; authors not recorded in what was read.
12. Liao, Gill, Nirgude & Liao 2026, Rethinking decomposition: a controlled pilot study of agentic text-to-SQL — [arXiv 2611.38183](https://arxiv.org/abs/2611.38183) — opened: abstract.
13. Radhakrishnan, Nguyen et al. 2023, Question decomposition improves the faithfulness of model-generated reasoning — [arXiv 2307.11768](https://arxiv.org/abs/2307.11768) — opened: abstract.

*Search over reasoning*

14. Yao et al. 2023, Tree of Thoughts — [arXiv 2305.10601](https://arxiv.org/abs/2305.10601) — opened: abstract; full text pp. 6–7 and 9 (Tables 2–3, Figure 5, Discussion), as page images.
15. Wang, Jain, Athiwaratkun, Zhang, Ray & Kumar 2024, Reasoning in token economies: budget-aware evaluation of LLM reasoning strategies (EMNLP 2024) — [ACL Anthology PDF](https://aclanthology.org/2024.emnlp-main.1112.pdf) — opened: full text pp. 1–2 and 4–6, as page images.
16. Chen, White, Mooney, Payani, Su & Sun 2024, When is tree search useful for LLM planning? It depends on the discriminator (ACL 2024) — [arXiv 2402.10890](https://arxiv.org/abs/2402.10890) — opened: abstract.
17. Snell, Lee, Xu & Kumar 2024, Scaling LLM test-time compute optimally — [arXiv 2408.03314](https://arxiv.org/html/2408.03314) — opened: abstract and the section comparing search methods.
18. Mirzaei 2026, Sample more, reflect less — [arXiv 2607.28576](https://arxiv.org/abs/2607.28576) — opened: abstract.

*Plans in agents*

19. Fan, Zhang, Ma, Hu, Wang, Song, Liu, Zamani & Wang 2026, An empirical study of harness design for coding agents — [arXiv 2609.20804](https://arxiv.org/html/2609.20804) — opened: full text, first 100,000 characters of the HTML (planning ablation and Table 5).
20. Liu, Dehghan, Ganhotra, Hirzel & Jabbarvand 2026, From plan to action: how well do agents follow the plan? (ASE 2026) — [arXiv 2604.12147](https://arxiv.org/html/2604.12147) — opened: abstract and the HTML text; the figures holding resolve and compliance rates were not readable.
21. Sun et al. 2026, Agent Planning Benchmark — [arXiv 2606.04874](https://arxiv.org/html/2606.04874) — opened: full text, first 100,000 characters of the HTML (execution table).
22. Erdogan et al. 2025, Plan-and-Act (ICML 2025) — [arXiv 2503.09572](https://arxiv.org/html/2503.09572) — opened: full text, first 100,000 characters of the HTML (ablation table).
23. Prasad et al. 2024, ADaPT: as-needed decomposition and planning with language models (NAACL Findings 2024) — [arXiv 2311.05772](https://arxiv.org/abs/2311.05772) — opened: abstract.
24. Jiang, Dong, Wang, Fang, Shang, Li, Jin & Jiao, Self-planning code generation with large language models (TOSEM) — [arXiv 2303.06689](https://arxiv.org/abs/2303.06689) — opened: abstract.
25. Paglieri et al. 2026, Learning when to plan — [arXiv 2509.03581](https://arxiv.org/abs/2509.03581) — opened: abstract.
26. Beyond entangled planning: task-decoupled planning for long-horizon agents, 2026 — [arXiv 2601.07577](https://arxiv.org/html/2601.07577) — opened: full text (results tables); authors not recorded in what was read.
27. Zhang, Popa, Xu, Song & Dimitriadis 2026, PIVOT — [arXiv 2605.11225](https://arxiv.org/html/2605.11225v1) — opened: full text, § 4.3 on extended thinking.

*Reasoning, overthinking and plan–action gaps*

28. Cuadron et al. 2025, The danger of overthinking: examining the reasoning-action dilemma in agentic tasks — [arXiv 2502.08235](https://arxiv.org/abs/2502.08235) — opened: abstract; the author name from the search listing.
29. Gema et al. 2025, Inverse scaling in test-time compute (TMLR) — [arXiv 2507.14417](https://arxiv.org/abs/2507.14417) — opened: abstract.
30. Huang, He, Liu, Liang & Cui 2026, Measurable planning signals rarely govern action in chain-of-thought language agents — [arXiv 2612.24075](https://arxiv.org/abs/2612.24075) — opened: abstract.
31. Gandhi, Chakravarthy, Singh, Lile & Goodman 2025, Cognitive behaviors that enable self-improving reasoners — [arXiv 2503.01307](https://arxiv.org/abs/2503.01307) — opened: abstract.

*Missing facts and assumptions*

32. Fan et al. 2025, Missing premise exacerbates overthinking (COLM 2025) — [arXiv 2504.06514](https://arxiv.org/html/2504.06514v1) — opened: full text, results tables; the author name from the search listing.
33. Kirichenko, Ibrahim, Chaudhuri & Bell 2025, AbstentionBench — [arXiv 2506.09038](https://arxiv.org/abs/2506.09038) — opened: abstract; the count of 35,000 questions from the search listing.
34. Li, Kim & Wang 2025, QuestBench (NeurIPS 2025 Datasets and Benchmarks) — [arXiv 2503.22674](https://arxiv.org/html/2503.22674v2) — opened: abstract; full text, Table 2 and § 5.3.
35. Huang, Qin, Huang, Feng, Yang & Lei 2025, Beyond solving math quiz — [arXiv 2508.11252](https://arxiv.org/abs/2508.11252) — opened: abstract.
36. Wu 2026, AssumptionMiner — [arXiv 2607.22898](https://arxiv.org/abs/2607.22898) — opened: abstract.
37. Ji, Zhang, Xu, Li, Gao, Wang & Cheung 2026, Coding agents are guessing (UnderSpecBench) — [arXiv 2607.02294](https://arxiv.org/abs/2607.02294) — opened: abstract.
38. Chen et al. 2026, MuddleBench — [arXiv 2612.05041](https://arxiv.org/abs/2612.05041) — opened: abstract.
39. Vijayvargiya, Zhou, Yerukola, Sap & Neubig, Ambig-SWE (ICLR 2026) — [arXiv 2502.13069](https://arxiv.org/html/2502.13069) — opened: abstract; full text, Table 2 and the text on exploration; resolve-rate figures not readable.

*Asking for help*

40. Edwards & Schuster 2026, Ask or assume? Uncertainty-aware clarification-seeking in coding agents — [arXiv 2603.26233](https://arxiv.org/html/2603.26233) — opened: abstract; full text, § 4, Tables 1 and 4, limitations.
41. Ren et al. 2023, Robots that ask for help (KnowNo, CoRL 2023) — [arXiv 2307.01928](https://arxiv.org/html/2307.01928) — opened: full text, first 100,000 characters of the HTML (hardware tables, limitations).
42. Introspective planning: aligning robots' uncertainty with inherent task ambiguity (NeurIPS 2024) — [arXiv 2402.06529](https://arxiv.org/html/2402.06529v3) — opened: full text, Tables 1 and 5; authors not recorded in what was read.
43. Lidard, Pham, Bachman, Boateng & Majumdar 2024, Risk-calibrated human-robot interaction via set-valued intent prediction (RCIP, RSS 2024) — [arXiv 2403.15959](https://arxiv.org/abs/2403.15959) — opened: abstract; help-reduction ranges from the search listing only; the proceedings PDF exceeded the fetch limit.
44. Trinh et al. 2026, HiL-Bench: do agents know when to ask for help? — [arXiv 2604.09408](https://arxiv.org/html/2604.09408) — opened: full text (v4).
45. Li, Balachandran, Feng, Ilgen, Pierson, Koh & Tsvetkov 2024, MediQ — [arXiv 2406.00922](https://arxiv.org/abs/2406.00922) — opened: abstract.
46. Yadkori et al. 2024, Mitigating LLM hallucinations via conformal abstention — [arXiv 2405.01563](https://arxiv.org/abs/2405.01563) — opened: abstract.
47. Yin, Sun, Guo, Wu, Qiu & Huang 2023, Do large language models know what they don't know? — [arXiv 2305.18153](https://arxiv.org/abs/2305.18153) — opened: abstract.

*Tests on people*

48. Kellogg 1987, Knowledge and strategy in writing, paper at the Psychonomic Society meeting — [ERIC ED293155](https://files.eric.ed.gov/fulltext/ED293155.pdf) — opened: full text, pp. 1–4 and 8–12 of the scan, as page images. The ANOVA error term of 143 degrees of freedom in a 3 × 2 design implies about 149 students (derived here). Not peer-reviewed.
49. Kellogg 1988, Attentional overload and writing performance: effects of rough draft and outline strategies, Journal of Experimental Psychology: Learning, Memory, and Cognition 14(2), 355–365, doi:10.1037/0278-7393.14.2.355 — opened: search listing only (APA PsycNet and ResearchGate refused the fetch). The listing reports that a written outline raised judged quality, a rough draft did not, and a mental outline worked as well as a written one; this report rests no number on it.
50. Koriat, Lichtenstein & Fischhoff 1980, Reasons for confidence, Journal of Experimental Psychology: Human Learning and Memory 6(2), 107–118 — [PDF](https://newiipdm.haifa.ac.il/wp-content/uploads/2015/05/1980-Koriat-Lichtenstein-Fischhoff-JEPHLM.pdf) — opened: full text, pp. 107 and 111–114 (Experiment 2, Table 2), as page images.
51. Roll, Aleven, McLaren & Koedinger 2011, Improving students' help-seeking skills using metacognitive feedback in an intelligent tutoring system, Learning and Instruction 21(2), 267–280 — [ERIC EJ908875](https://eric.ed.gov/?id=EJ908875) — opened: abstract, through a summarizing fetch.
52. Aleven, Roll, McLaren & Koedinger 2016, Help helps, but only so much, International Journal of Artificial Intelligence in Education 26(1), 205–223 — [ERIC EJ1091255](https://eric.ed.gov/?id=EJ1091255) — opened: abstract, through a summarizing fetch; Springer refused the full text.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route — the questions under the map's cluster heading were researched and the cluster's part written -->
<!-- COMPLETE -->
