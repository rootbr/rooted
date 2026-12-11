# Q2 — When a separate design step pays off for an LLM coding agent, what the plan contains, and how long it is

## Answer

A separate plan pays off when the task is harder than the implementer handles unaided — a weaker model, a harder problem, edits that propagate across dependent files, or a design choice only the human can settle — and for a strong model on a clear, single-module change the measured accuracy gain is near zero while the cost is real (F1, F3, F7, F8). The strongest controlled evidence, a planning ablation on SWE-bench Verified with four models, found that a persistent plan raised success by 11.6 points for the weakest model but moved success by only −2.0 and −0.4 points for the two strongest, where its effect was a 30–32 % cost cut through less redundant post-edit verification (F1). Plan quality outweighs plan presence: across 21,120 SWE-agent trajectories a subpar plan did worse than no plan, and added phases that did not match the model's own workflow lowered performance (F2); on function-level tasks a ground-truth plan lifted pass@1 from 48.1 to 74.4, and a correct sketch of about 10 tokens already raised solve rates (F3, F6). The content that measurably helps is what the implementer cannot reconstruct — the chosen approach and its decisions, constraints that must hold in the result, and acceptance checks — while repository overviews did not help and added about 20 % cost (F15, F16, F20, F31). No study I opened varies plan length on repository-level tasks; on function-level tasks a numbered plan of about 85–110 output tokens did as well as or better than narrative or more detailed variants (F4), practitioner guidance sets 1–3 pages for incremental work (F31), and reviewers skim beyond one page (F20), so a brief of several thousand tokens exceeds every reference point found. Human approval gates pay where the request is ambiguous or the human holds knowledge the agent lacks (F22, F24), but in practice reviewers approved 82 % of agent plans while only 41 % judged them aligned with the issue (F19), rubber-stamped or skimmed plans (F20, F23), and could degrade a good plan by editing it (F21); a structured review doubled review time from 8.2 to 18.0 minutes (F20). Vendors converge on one criterion: plan when the task is complex, ambiguous, multi-file or in unfamiliar code, and skip the plan when the diff fits in one sentence (F25, F28, F31). High reasoning effort bought 8.1 points on SWE-bench Verified at 3.5 times the cost for o1, and reasoning models overthink in agentic loops (F13), which is consistent with Anthropic's current guidance that medium effort suffices for clear-scope feature work (F26).

## Findings

### F1 — A persistent plan is an accuracy scaffold for weak models and a cost saver for strong ones

- **Claim:** In a fixed harness, enabling planning raised success only for the weakest model; for the two strongest models it cut cost by about a third with success changes under 2 points.
- **Source:** Fan, Zhang, Ma, Hu, Wang, Song, Liu, Zamani, Wang. "An Empirical Study of Harness Design for Coding Agents." arXiv 2609.20804, 2026. https://arxiv.org/abs/2609.20804 — §2.1, §3 (Table 3, Table 5, Figure 6), §4 ("Planning sustains the weakest model's trajectory…"), Limitations.
- **Quote:** "Planning shifts from an accuracy scaffold for weaker models to a cost saver for stronger models, with little change in accuracy." "These results suggest that planning primarily improves stopping behavior by reducing redundant post-edit verification, rather than accelerating localization or repair."
- **Kind:** controlled experiment.
- **Numbers:** SWE-Bench Verified (500 issues) and Terminal-Bench 2.1 (89 tasks), T4 context management, 128k window, one run per task. Success with / without plan on SWE-Bench, mean cost per task: Nemotron-3 30B 25.20 % / 13.60 % ($0.09 / $0.02); Nemotron-3 120B 44.00 % / 46.60 % ($0.34 / $0.25); Nemotron-3 550B 65.80 % / 67.80 % ($2.33 / $3.31, −30 %); Mistral-Medium-3.5-128B 68.60 % / 69.00 % ($3.14 / $4.65, −32 %). Median turns with plan fell from 108 to 74 (550B) and 68 to 53 (Mistral); for the 30B model, planning off left 68.6 % of runs ending without an edit versus 27.8 % with planning.
- **Strength:** strong for the in-loop plan studied — matched settings across four models and two benchmarks; weakened by one run per task, one plan implementation, and a plan maintained inside the loop rather than a separate design dispatch.
- **Contradicted by:** F2 reports success dropping without an instructed plan; the plans differ (a self-maintained progress plan here, a prescribed repair workflow in F2).

### F2 — A subpar plan is worse than no plan, and phases foreign to the model's workflow hurt

- **Claim:** An instructed plan improves issue resolution, a bad or incomplete plan does more harm than no plan, added task-relevant phases can lower success, and periodic plan reminders improve compliance and success.
- **Source:** Liu, Dehghan, Ganhotra, Hirzel, Jabbarvand. "From Plan to Action: How Well Do Agents Follow the Plan?" ASE '26, 2026. arXiv 2604.12147. https://arxiv.org/abs/2604.12147 — Abstract; §4.2 Findings 6–7; §5.1 Finding 8; §5.2 Finding 10; §5.3.2.
- **Quote:** "Providing the standard plan improves issue resolution, and we observe that periodic plan reminders can mitigate plan violations and improve task success. A subpar plan hurts performance even more than no plan at all."
- **Kind:** controlled experiment.
- **Numbers:** 21,120 SWE-agent trajectories; GPT-5 mini, DeepSeek-R1, DeepSeek-V3, Devstral-small; SWE-bench Verified (497 instances) and SWE-bench Pro; eight plan settings (default, none, minus reproduction, minus validation, plus regression tests, plus change summary, reordered, reminded every five steps). Without a plan, the four models still resolved 23, 11, 28 and 34 instances unsolved under the default plan (4, 7, 16 and 4 deterministically), mostly because the prescribed reproduction step produced wrong reproduction tests. Reordered plan: 38.3 % → 38 %. The standard-versus-no-plan success rates are in figures; I did not extract their values.
- **Strength:** strong — large trajectory count, four models, two benchmarks, nondeterminism analysis; the plans are fixed repair workflows, not task-specific designs.
- **Contradicted by:** F1 (strong models lost up to 2.0 points with planning on).

### F3 — Planning gains grow with problem difficulty

- **Claim:** Two-phase self-planning raised pass@1 over direct generation, and the relative gain was about six times larger on the hardest third of HumanEval than on the easiest.
- **Source:** Jiang, Dong, Wang, Fang, Shang, Li, Jin, Jiao. "Self-planning Code Generation with Large Language Models." ACM TOSEM; arXiv 2303.06689 v5, 2025. https://arxiv.org/abs/2303.06689 — §4.1 Table 1, Table 2; §4.5 Table 6.
- **Quote:** "It is worth noting that the performance improvement of the self-planning approach is particularly significant when dealing with higher difficulty problems (Complexity 2, Complexity 3), exceeding the improvement on lower difficulty problems (Complexity 1)."
- **Kind:** controlled experiment.
- **Numbers:** code-davinci-002, HumanEval pass@1: Direct 48.1, Code CoT 53.9, self-planning 60.3, ground-truth plan 74.4; MBPP-sanitized: 49.8, 54.5, 55.7, 65.1. By GPT-4-rated difficulty: Complexity 1 (67 problems) 65.2 → 71.2 (+9.3 % relative), Complexity 2 (47) 36.2 → 55.3 (+52.7 %), Complexity 3 (43) 31.1 → 50.2 (+61.5 %).
- **Strength:** moderate — clean ablations, but function-level problems, 2022-era models and a single plan sample.
- **Contradicted by:** F6 (planning-based search lowered pass@1 for some models), F10 (a fixed up-front plan matched or underperformed a reactive executor).

### F4 — A concise, numbered, high-level plan is enough; narrative or deeper plans do worse

- **Claim:** An extremely concise plan matched the standard plan, narrative plans and two-level plans did worse, and the authors attribute the effect to clear separated steps at one level of abstraction.
- **Source:** Jiang et al., as F3 — §3 "Crafting prompts for self-planning" (principles 1–3); §4.3 Table 4.
- **Quote:** "Minor performance enhancement observed when self-planning approach employs an extremely concise plan reveals the powerful comprehension capabilities of LLMs, as well as the pivotal role that keywords play in the planning process." "We hypothesize that one layer of abstraction is sufficient for function-level code generation tasks in HumanEval."
- **Kind:** controlled experiment.
- **Numbers:** HumanEval pass@1 (mean output tokens): self-planning 60.3 (110.9), extremely concise plan 61.5 (84.7), narrative plan 55.8, Plan2CoT 56.4, Code CoT 53.9, Direct 48.1 (41.5), multi-turn plan-then-implement 28.2. The plan-writing principle asks for steps "written concisely and at a high level, avoiding overly detailed implementation specifics".
- **Strength:** moderate — single benchmark of 164 problems and one model; differences of about one point between concise variants are within sampling noise I cannot assess.
- **Contradicted by:** F6 (longer correct sketches raised accuracy further on LiveCodeBench).

### F5 — A plan from a strong model lifts a weaker implementer

- **Claim:** Feeding a code-davinci-002 plan to weaker implementers raised their pass@1, while models below about 13B could not plan for themselves.
- **Source:** Jiang et al., as F3 — §4.2 Table 3.
- **Quote:** "Subsequently, our experiments revealed that employing the plan generated by code-davinci-002 for models with lower abilities significantly improves their performance, particularly in the cases of code-cushman-001 and text-davinci-002."
- **Kind:** controlled experiment.
- **Numbers:** HumanEval pass@1 (direct / own plan / davinci-002 plan): code-cushman-001 (13B) 34.0 / 30.1 / 44.9; text-davinci-002 48.1 / 50.0 / 57.1; text-davinci-003 55.1 / 65.4 / 65.4; models of 6.7B and below near 0 in all arms.
- **Strength:** moderate — consistent direction, old models, function-level tasks.
- **Contradicted by:** none found.

### F6 — The correctness of the idea decides the outcome; a short correct sketch suffices

- **Claim:** Conditioning on one natural-language sketch polarizes solve rates toward 0 or 1, a 10-token correct sketch already raises accuracy, longer correct sketches raise it further, and plan-based search can lower single-attempt accuracy.
- **Source:** Wang, Cassano, Wu, Bai, Song, Nath, Han, Hendryx, Yue, Zhang. "Planning In Natural Language Improves LLM Search For Code Generation." arXiv 2409.03733 v2, 2024. https://arxiv.org/abs/2409.03733 — §3.2–3.3, Figure 4; §5 Table 1 and the paragraph after Figure 6.
- **Quote:** "Providing the model with a compressed solution in natural language, even as short as 10 tokens, significantly increases performance." "One interesting point of observation is that PlanSearch often hurts pass@1 for several models, including most notably Sonnet 3.5 on LiveCodeBench, our best performing combination."
- **Kind:** controlled experiment.
- **Numbers:** LiveCodeBench, Claude 3.5 Sonnet: pass@1 40.3, pass@200 55.6, PlanSearch@200 77.0; o1-mini pass@200 90.8 vs PlanSearch@200 91.3. Sketch-conditioning experiment: GPT-4o-mini, 75 problems, 375 sketches, 25 solutions each. Backtranslation: accuracy rises with sketch length (Figure 4a, GPT-4o-mini).
- **Strength:** moderate — competitive-programming problems; the gains are pass@k with a verifier, not one attempt; the gain nearly vanishes for a model that already reasons (o1-mini).
- **Contradicted by:** F4 on length (an extremely concise plan matched a longer one on HumanEval).

### F7 — Planning wins decisively where edits propagate across dependent files

- **Claim:** For repository-level migrations and temporal edits spanning 2–97 files, dependency-driven planning brought 5 of 6 repositories to a valid state while reactive repair with the same context brought none.
- **Source:** Bairi, Sonwane, Kanade, D C, Iyer, Parthasarathy, Rajamani, Ashok, Shet. "CodePlan: Repository-level Coding using LLMs and Planning." arXiv 2309.12499, 2023 (FSE 2024). https://arxiv.org/abs/2309.12499 — Abstract; §4.2 "Oracles and Baselines"; §5.1.
- **Quote:** "CodePlan is able to get 5/6 repositories to pass the validity checks (e.g., to build without errors and make correct code edits) whereas the baselines (without planning but with the same type of contextual information as CodePlan) cannot get any of the repositories to pass them."
- **Kind:** controlled experiment.
- **Numbers:** GPT-4 as the edit model; C# package migration (build oracle) and Python temporal edits (Pyright oracle); 5/6 vs 0/6 repositories valid.
- **Strength:** moderate — a handful of repositories; the "plan" is a static-analysis-driven chain of edits, not an LLM-written design brief.
- **Contradicted by:** none found.

### F8 — A planning pipeline costs about 30 times the tokens and pays mainly on hard problems

- **Claim:** A retrieve–plan–code–debug pipeline used about 17 calls and 21k tokens per problem against one call and 0.6k tokens for direct prompting, and its relative gain ranged from 2.5 % on MBPP to 135 % on CodeContests for GPT-4.
- **Source:** Islam, Ali, Parvez. "MapCoder: Multi-Agent Code Generation for Competitive Problem Solving." arXiv 2405.11403, 2024. https://arxiv.org/abs/2405.11403 — §6 Table 8; §8 Limitations.
- **Quote:** "Table 8: Average number of API calls, thousands of tokens used, required time in minutes to get the API response." "MapCoder generates a large number of tokens, which may pose challenges in resource-constrained environments."
- **Kind:** controlled experiment.
- **Numbers:** Average over models and datasets: 16.7 calls and 21.25k tokens vs 1 call and 0.64k tokens; accuracy enhancement 62.1 %. GPT-4: MBPP +2.5 % (8 calls, 4.96k tokens), HumanEval +17.2 %, CodeContests +135.1 %.
- **Strength:** moderate — function-level and competitive problems; planning is bundled with retrieval and debugging, so the plan's share is not isolated.
- **Contradicted by:** none found.

### F9 — A fixed localize–repair–validate pipeline beat free agents of its time at a fraction of the tokens

- **Claim:** On SWE-bench Lite, the fixed three-phase Agentless pipeline resolved more issues than every open-source agent of mid-2024 at lower cost and about one sixth of SWE-agent's tokens.
- **Source:** Xia, Deng, Dunn, Zhang. "Agentless: Demystifying LLM-based Software Engineering Agents." arXiv 2407.01489 v2, 2024. https://arxiv.org/abs/2407.01489 — Abstract; §1 limitations of agents; §5.1 Table 1.
- **Quote:** "Our results on the popular SWE-bench Lite benchmark show that surprisingly the simplistic AGENTLESS is able to achieve both the highest performance (32.00%, 96 correct fixes) and low cost ($0.70) compared with all existing open-source software agents!"
- **Kind:** observational study (cross-system comparison on one benchmark).
- **Numbers:** SWE-bench Lite, 300 issues. Agentless GPT-4o 96 (32.00 %), $0.70, 78,166 tokens; SWE-agent GPT-4o 55 (18.33 %), $2.53, 498,346 tokens; SWE-agent Claude 3.5 Sonnet 69 (23.00 %), $1.62; CodeR (task-graph planning) GPT-4 85 (28.33 %), $3.34, 323,802 tokens.
- **Strength:** moderate for cost, weak for the planning question — systems differ in many components, not only in planning.
- **Contradicted by:** the same table lists closed agents above it (CodeStory Aide 129 / 43.00 %); F1 shows that a flexible loop with a plan can be cheaper than without one for strong models.

### F10 — Planning as needed beats a fixed up-front plan

- **Claim:** Decomposing a sub-task only when the executor fails outperformed both a reactive executor and a fixed plan-and-execute pipeline, and the fixed plan sometimes did worse than no plan.
- **Source:** Prasad, Koller, Hartmann, Clark, Sabharwal, Bansal, Khot. "ADaPT: As-Needed Decomposition and Planning with Language Models." arXiv 2311.05772 v2, 2024. https://arxiv.org/abs/2311.05772 — §5 Tables 1–2; §6.1.
- **Quote:** "In contrast to Plan-and-Execute, i.e., starting with a fixed plan, having the dynamic ability to adapt to complex sub-tasks (in this case, crafting complex ingredients) in ADaPT improves performance by 25% points."
- **Kind:** controlled experiment.
- **Numbers:** GPT-3.5. ALFWorld (134 test games): ReAct 43.3, Plan-and-Execute 43.3, ADaPT 71.6. WebShop: ReAct 32.0, Plan-and-Execute 17.0, ADaPT 44.0. TextCraft: ReAct 19.0, Plan-and-Execute 27.0, ADaPT 52.0.
- **Strength:** moderate in its domain, weak for coding — text-game and shopping environments with an older model.
- **Contradicted by:** F3 and F7 (fixed up-front plans helped on code generation and repository edits).

### F11 — Planning at every step is costly and degrades long-horizon performance

- **Claim:** Agents that plan before every action did worse than agents planning at an intermediate frequency, and penalizing plan tokens shortened plans without lowering the trained agents' scores.
- **Source:** Paglieri, Cupiał, Cook, Piterbarg, Tuyls, Grefenstette, Foerster, Parker-Holder, Rocktäschel. "Learning When to Plan: Efficiently Allocating Test-Time Compute for LLM Agents." arXiv 2509.03581 v3, 2026. https://arxiv.org/abs/2509.03581 — Abstract; Figure 1; Appendix C.3.
- **Quote:** "we demonstrate that always planning is computationally expensive and degrades performance on long-horizon tasks, while never planning further limits performance." "the addition of these penalties led agents to reduce their planning frequency and plan length over time; however, we observed that the normalized score was largely unaffected regardless of penalty level."
- **Kind:** controlled experiment.
- **Numbers:** Crafter and POGS; zero-shot Llama-3.3-70B-Instruct over 100 seeds; SFT+RL on Llama-3.1-8B-Instruct; penalties of −0.001 and −0.005 per plan token.
- **Strength:** weak for coding — game environments; the effect is about re-planning frequency, not a one-time design step.
- **Contradicted by:** none found.

### F12 — Plan-then-solve prompting gives a modest gain on math reasoning

- **Claim:** Asking the model to devise a plan before solving raised zero-shot accuracy on six math datasets by 2.5–6.3 points over zero-shot chain of thought.
- **Source:** Wang, Xu, Lan, Hu, Lan, Lee, Lim. "Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models." ACL 2023; arXiv 2305.04091. https://arxiv.org/abs/2305.04091 — Abstract; Table 2.
- **Quote:** "It consists of two components: first, devising a plan to divide the entire task into smaller subtasks, and then carrying out the subtasks according to the plan."
- **Kind:** controlled experiment.
- **Numbers:** text-davinci-003, average over six math datasets: zero-shot CoT 70.4, PS 72.9, PS+ 76.7, few-shot manual CoT 77.6; GSM8K 56.4 / 58.2 / 59.3.
- **Strength:** weak for this question — math word problems and a model without built-in reasoning.
- **Contradicted by:** none found.

### F13 — High reasoning effort buys accuracy at a steep price, and reasoning models overthink in agent loops

- **Claim:** On SWE-bench Verified, o1 at high effort resolved 8.1 points more than at low effort for 3.5 times the cost, and higher overthinking scores went with lower resolution across models.
- **Source:** Cuadron, Li, Ma, Wang, Wang, Zhuang, Liu, Schroeder, Xia, Mao, Thumiger, Desai, Stoica, Klimovic, Neubig, Gonzalez. "The Danger of Overthinking: Examining the Reasoning-Action Dilemma in Agentic Tasks." arXiv 2502.08235, 2025. https://arxiv.org/abs/2502.08235 — Abstract; Figure 1; Figure 3; §5.6.
- **Quote:** "Running o1 with high reasoning effort achieves 29.1% issue resolution but costs $1,400, while the low reasoning variant reaches 21.0% at 3.5× lower cost ($400)." "We observe that higher overthinking scores correlate with decreased performance, with reasoning models exhibiting stronger tendencies toward overthinking compared to non-reasoning models."
- **Kind:** observational study (trajectory analysis) with a controlled effort comparison.
- **Numbers:** SWE-bench Verified, OpenHands CodeAct, 4,018 trajectories. o1 high 29.1 % ($1,400), low 21.0 % ($400); two low-effort runs with the lower-overthinking pick 27.3 % ($800); three runs 30.3 %. Reasoning-model trend R² = 0.892.
- **Strength:** moderate — one benchmark; the overthinking score comes from an LLM judge validated against human ratings; effort comparison on one model.
- **Contradicted by:** the same paper's numbers show high effort raising resolution, so lower effort is not free on hard issues.

### F14 — Longer reasoning can lower accuracy (abstract only)

- **Claim:** On constructed tasks, extending the reasoning length of reasoning models deteriorated accuracy through five named failure modes, including distraction by irrelevant information.
- **Source:** Gema, Hägele, Chen, Arditi, Goldman-Wetzler, Fraser-Taliente, Sleight, Petrini, Michael, Alex, Minervini, Chen, Benton, Perez. "Inverse Scaling in Test-Time Compute." TMLR 12/2025; arXiv 2507.14417 v2. https://arxiv.org/abs/2507.14417 — Abstract. Abstract only.
- **Quote:** "We construct evaluation tasks where extending the reasoning length of Large Reasoning Models (LRMs) deteriorates performance, exhibiting an inverse scaling relationship between test-time compute and accuracy."
- **Kind:** controlled experiment.
- **Numbers:** not read.
- **Strength:** weak for this question — constructed counting, regression and deduction tasks, no coding task in the abstract.
- **Contradicted by:** F13 (more effort raised SWE-bench resolution for o1).

### F15 — Repository overviews in context files do not help and add about 20 % cost

- **Claim:** Context files did not generally improve coding-agent success, raised cost by about 20 %, and their repository overviews did not speed up finding the relevant files, although agents followed the instructions in them.
- **Source:** Gloaguen, Mündler-Sasahara, Müller, Raychev, Vechev. "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?" arXiv 2602.11988 v3, 2026. https://arxiv.org/abs/2602.11988 — Abstract; §4.2 Table 3; §4.3 "Context files do not provide effective overviews".
- **Quote:** "Surprisingly, we find that providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average." "Specifically, we find that while instructions in the context files are well followed by coding agents, repository overviews, although popular and recommended by model providers, are not helpful."
- **Kind:** controlled experiment.
- **Numbers:** LLM-generated context files: resolution −0.5 % (SWE-bench, p = 0.87) and −2 % (CTXBENCH, p = 0.37), steps +2.45 and +3.92, cost +20 % and +23 %. Developer-written files: +2.4 % (p = 0.21), cost up to +19 %.
- **Strength:** moderate to strong — several agents and models, significance tests; context files are standing project context, not a per-task brief.
- **Contradicted by:** none found; Khatri (arXiv 2607.27250, abstract only) reports that context strategy did not measurably move correctness for Claude Code or Codex on 17 tasks.

### F16 — A short specification of what must hold cuts violations of those rules

- **Claim:** Prefixing backend tasks with a 267-word frame of result invariants reduced violations of the frame's own rules about sixfold across five models, while a broader security hypothesis failed.
- **Source:** Dhuri. "Specification Before Generation: A Pre-Registered, Five-Model Paired Evaluation of a Specification Frame for LLM-Generated Code in Money, Time, Idempotency, and Access Tasks." arXiv 2609.23270 v3, 2026. https://arxiv.org/abs/2609.23270 — Abstract.
- **Quote:** "What held: on the registered count, the frame cut violations of its own named rules from 148 to 23." "What did not hold: the Bandit security scanner's drop was significant in two of five models (one without pairs it could not parse), so the registered security hypothesis failed."
- **Kind:** controlled experiment (pre-registration with self-reported dates).
- **Numbers:** 50 tasks × 5 models × 2 arms; violations 148 → 23 over 250 pairs (140 → 22 on the registered rule); the frame arm returned more empty replies (DeepSeek 20 pairs vs 0).
- **Strength:** weak to moderate — single author, checker-defined outcomes partly silenceable by a keyword, pre-registration published after the run.
- **Contradicted by:** none found.

### F17 — Requirements spread over turns degrade results; one consolidated instruction recovers them

- **Claim:** LLMs scored 39 % lower on average when a fully specified task arrived in shards over several turns, and concatenating the shards into one instruction restored performance.
- **Source:** Laban, Hayashi, Zhou, Neville. "LLMs Get Lost In Multi-Turn Conversation." arXiv 2505.06120, 2025. https://arxiv.org/abs/2505.06120 — Abstract; §7.1; §7.3 "Consolidate before retrying".
- **Quote:** "Our experiments confirm that all the top open- and closed-weight LLMs we test exhibit significantly lower performance in multi-turn conversations than single-turn, with an average drop of 39% across six generation tasks." "Since LLMs are ineffective at dealing with information dispersed across multiple turns, consolidating instruction requirements into a single instruction is an effective strategy to improve the model's aptitude and reliability (as shown by the CONCAT experiments)."
- **Kind:** controlled experiment (simulated users).
- **Numbers:** 200,000+ simulated conversations, six tasks including Python code from HumanEval and LiveCodeBench; per-turn recapitulation recovered 15–20 % of the loss.
- **Strength:** moderate — many models; simulated users; chat setting rather than agent dispatches.
- **Contradicted by:** none found.

### F18 — Reasoning accuracy falls as the input grows, well below the context limit

- **Claim:** Padding the same reasoning task with irrelevant text to 3,000 tokens lowered accuracy from 0.92 to 0.68 on average across five models.
- **Source:** Levy, Jacoby, Goldberg. "Same Task, More Tokens: the Impact of Input Length on the Reasoning Performance of Large Language Models." arXiv 2402.14848 v2, 2024. https://arxiv.org/abs/2402.14848 — Abstract; §1.
- **Quote:** "We show that LLMs quickly degrade in their reasoning capabilities, even on input length of 3000 tokens, which is much shorter than their technical maximum (on average over all tested models, a drop in accuracy from 0.92 to 0.68)."
- **Kind:** controlled experiment.
- **Numbers:** GPT-3.5, GPT-4, Gemini Pro, Mistral Medium, Mixtral 8x7B; 600 samples per point; inputs of 250–3,000 tokens.
- **Strength:** moderate for irrelevant padding, weak for a design brief whose text is mostly relevant; 2024 models.
- **Contradicted by:** none found.

### F19 — In an industrial deployment, most agent plans were approved, few were judged aligned, and 8 % of issues ended in merged code

- **Claim:** At Atlassian, engineers approved 82 % of HULA's coding plans, yet only 41 % of surveyed engineers agreed the plans matched the issue, and participants saw the benefit mainly on straightforward tasks.
- **Source:** Takerngsaksiri, Pasuksmit, Thongtanunam, Tantithamthavorn, Zhang, Jiang, Li, Cook, Chen, Wu. "Human-In-the-Loop Software Development Agents." arXiv 2411.12924 v2, 2025. https://arxiv.org/abs/2411.12924 — Abstract; §V Figure 4, Findings 2–3; Figures 6–8.
- **Quote:** "Of these, practitioners approved the generated plans for 433 out of 527 plan-generated issues, achieving a plan approval rate of 82%." "41% of participants agreed that the generated plan by HULA aligned accurately with the issue description."
- **Kind:** industrial measurement and survey.
- **Numbers:** 663 JIRA issues; plans generated for 527 (79 %), approved 433 (82 %), code generated 376 (87 %), 95 PRs raised (25 %), 56 merged (59 %), 8 % of issues end to end. Survey n = 109: 41 % plans aligned with the issue, 36 % aligned with their own approach; 18 responses named "resolve simple or straightforward task" as a benefit.
- **Strength:** moderate — real deployment, but no comparison arm without the plan gate and no measurement of the gate's waiting time.
- **Contradicted by:** none found; the gap between approval and alignment matches F20 and F23.

### F20 — Plan review is skimmed, and a structured review doubles its time

- **Claim:** Practitioners skim or rubber-stamp agent plans, and a structured plan with assumptions, decisions and verification gates more than doubled review time while increasing tests added during implementation.
- **Source:** Felder, Cena, Chen. "Waypoint: Collaborative Planning and Authorising with Coding Agents." arXiv 2611.36197, 2026. https://arxiv.org/abs/2611.36197 — §3 Finding F1; §4.1.1–4.1.5; §6.1; Table 3; §8.
- **Quote:** "I6 would read at most one page of the document before accepting. Five participants (I1 to I4, I6) had accepted plans they did not fully understand, often because a later implementation was reversible or they expected to inspect the result instead." "The subsequent review and revision loop was significantly longer with Waypoint (M = 18.0 minutes, SD = 10.2) than with native plan mode (M = 8.2, SD = 6.1; W = 7, p = .001)."
- **Kind:** controlled experiment (within-subjects user study) with a formative interview study.
- **Numbers:** formative N = 10; study N = 16, two tasks in one web application. Review loop 18.0 vs 8.2 minutes; implementation 21.7 minutes and US$4.15 vs 15.0 minutes and US$3.29; runs adding tests 16/16 vs 13/16, mean test cases added 7.6 vs 3.3. Waypoint plans held 210 criteria, 161 agent-checkable. The plan artefact separates scope, evidence-tagged assumptions, decisions with rejected alternatives and acceptance gates from collapsed implementer detail.
- **Strength:** moderate to weak — small sample, two tasks, mostly less experienced developers; it compares two plan formats, not plan against no plan.
- **Contradicted by:** none found.

### F21 — Human involvement in planning fixes bad plans but can damage good ones

- **Claim:** In a plan-then-execute agent study, user involvement in planning repaired imperfect plans but could lower the quality of high-quality plans, and plausible plans miscalibrated trust.
- **Source:** He, Demartini, Gadiraju. "Plan-Then-Execute: An Empirical Study of User Trust and Team Performance When Using LLM Agents As A Daily Assistant." CHI '25; arXiv 2502.01390. https://arxiv.org/abs/2502.01390 — Abstract; §6 Discussion.
- **Quote:** "As Table 3 shows, user involvement in planning can harm plan quality in tasks with a high-quality initial plan, which may potentially cause worse task performance in the subsequent execution stage." "users can easily mistrust the LLM agents with plans that seem plausible."
- **Kind:** controlled experiment (online user study).
- **Numbers:** N = 248; six daily-assistant tasks (three with correct and three with imperfect initial plans) in a simulated environment.
- **Strength:** moderate in its domain, weak for coding — non-expert users and non-coding tasks.
- **Contradicted by:** F22 (human input raised task completion).

### F22 — Co-planning with an informed human raises completion when the agent lacks knowledge the human holds

- **Claim:** A simulated user holding a human-written plan raised an agent's GAIA completion by 71 % relative while being asked for help in 10 % of tasks; the authors list ambiguity, human priors and oversight as the reasons co-planning pays.
- **Source:** Mozannar, Bansal, Tan, Fourney, Dibia, Chen, et al. "Magentic-UI: Towards Human-in-the-loop Agentic Systems." arXiv 2507.22358, 2025. https://arxiv.org/abs/2507.22358 — §3 "Collaborative planning"; §7.3 Figure 11.
- **Quote:** "Co-planning front-loads the interaction cost with the user with the goal of both reducing downstream interaction costs and improving the chance of success at the task." "Magentic-UI with the simulated user that has access to side information improves the accuracy of autonomous Magentic-UI by 71%, from a 30.3% task-completion rate to a 51.9% task-completion rate."
- **Kind:** controlled experiment (simulated users).
- **Numbers:** GAIA validation set, GPT-4o; autonomous 30.3 %; with a side-information user 51.9 % (help asked in 10 % of tasks, 1.1 times on average); with a smarter-model user 42.6 % (help in 4.3 % of tasks).
- **Strength:** weak to moderate — web tasks, simulated rather than real users; the side information is a human-written plan, so the gain measures knowledge the human holds.
- **Contradicted by:** F21 (involvement can damage a good plan).

### F23 — Approval gates erode into approval without close review

- **Claim:** Most developers who carefully reviewed agent code still approved at least one kind of agent action without close review.
- **Source:** Wu, Wermke, Li, Stolee, Xu. "From Delegation to Action Approval: An Exploratory Study of Developers' Practices in Collaborating with AI Coding Agents." arXiv 2611.10058, 2026. https://arxiv.org/abs/2611.10058 — Abstract.
- **Quote:** "We found that careful code review does not necessarily extend to action approval: 61% of developers who carefully reviewed most or all generated code still often approved at least one type of agent action without close review."
- **Kind:** survey.
- **Numbers:** n = 203 developers using coding agents; 61 %.
- **Strength:** moderate — self-report; concerns action approvals rather than plan approvals.
- **Contradicted by:** none found.

### F24 — Developers co-plan to avoid downstream repair and split work into small, testable chunks

- **Claim:** Experienced developers invest in co-planning when many solutions are possible and decompose tasks into small chunks to contain agent decisions.
- **Source:** Dhanorkar, Passi, Vorvoreanu. "Human oversight of agentic systems in practice: Examining the oversight work, challenges, and heuristics of developers using software agents." arXiv 2606.05391, 2026. https://arxiv.org/abs/2606.05391 — §4.1.2 "Co-planning work".
- **Quote:** "The desire to minimize review and repair downstream motivates developers to invest time and effort up front during co-planning" "This is especially important when there are many possible solutions and developers want agents to implement specific ones"
- **Kind:** observational study (interviews).
- **Numbers:** 17 experienced developers.
- **Strength:** weak to moderate — qualitative; states motives, not measured effects.
- **Contradicted by:** none found.

### F25 — Anthropic: skip the plan when the diff fits in one sentence

- **Claim:** Claude Code's best-practices page recommended explore–plan–code for uncertain, multi-file or unfamiliar changes and direct implementation for small, clear-scope changes.
- **Source:** Anthropic. "Best practices for Claude Code." code.claude.com/docs/en/best-practices, Wayback snapshot of 2026-02-01: https://web.archive.org/web/20260201064156/https://code.claude.com/docs/en/best-practices — "Explore first, then plan, then code". Earlier version: anthropic.com/engineering/claude-code-best-practices, Wayback snapshot of 2025-06-02 — "a. Explore, plan, code, commit".
- **Quote:** "Planning is most useful when you're uncertain about the approach, when the change modifies multiple files, or when you're unfamiliar with the code being modified. If you could describe the diff in one sentence, skip the plan." (2026) "While sometimes that's what you want, asking Claude to research and plan first significantly improves performance for problems requiring deeper thinking upfront." (2025)
- **Kind:** vendor documentation.
- **Numbers:** none; the 2026 snapshot lists "fixing a typo, adding a log line, or renaming a variable" as direct-implementation examples.
- **Strength:** weak — no measurement behind the criterion; the live page of 2026-12-11 no longer carries this section (see F26).
- **Contradicted by:** none found; F28 and F31 state the same criterion.

### F26 — Anthropic (current): medium effort suffices for clear-scope features; a spec is built in a fresh session

- **Claim:** The current page sets medium effort as enough for everyday feature work with a clear scope, reserves higher effort for edge-case-heavy changes, warns that max overthinks, and recommends writing a spec and building it in a fresh session with a written definition of done.
- **Source:** Anthropic. "Best practices for Claude Code." https://code.claude.com/docs/en/best-practices (fetched 2026-12-11) — "Change the model and effort"; "Brainstorm with Claude first"; "Let Claude work without you".
- **Quote:** "Claude Fable 5.2, Opus 5.5, Sonnet 5.5, and Haiku 5.5 default to `medium`, which is plenty for everyday feature work with a clear scope." "Save `max` for a hard problem you want Claude to work through without you, like hunting for a security vulnerability. On ordinary tasks it tends to overthink, so the answer costs more and may be no better than `high` would have given you."
- **Kind:** vendor documentation.
- **Numbers:** none. Raise effort for "a bug in code you didn't write, a flaky test, or a schema change where Claude has to find every reader of the old shape"; "Once `SPEC.md` exists, start a fresh session to build from it, so the build begins with a clean context and a written definition of done."
- **Strength:** weak — guidance without published measurement, but from the vendor of the models the developer agent runs on.
- **Contradicted by:** F13 (high effort raised SWE-bench resolution on hard issues).

### F27 — Anthropic: use the simplest workflow; place human checkpoints where the agent hits blockers

- **Claim:** Anthropic recommends the simplest solution, describes fixed-step workflows as trading latency for accuracy, and places human feedback at checkpoints or blockers.
- **Source:** Anthropic. "Building effective agents." 19 Dec 2024. https://www.anthropic.com/research/building-effective-agents — "When (and when not) to use agents"; "Workflow: Prompt chaining"; "Agents".
- **Quote:** "Agentic systems often trade latency and cost for better task performance, and you should consider when this tradeoff makes sense." "Agents can then pause for human feedback at checkpoints or when encountering blockers."
- **Kind:** vendor documentation.
- **Numbers:** none. Prompt chaining: "The main goal is to trade off latency for higher accuracy, by making each LLM call an easier task."
- **Strength:** weak — practitioner guidance; the page itself notes the tooling has changed since December 2024.
- **Contradicted by:** none found.

### F28 — OpenAI: plan first only for complex, ambiguous or hard-to-describe tasks; low effort for well-scoped ones

- **Claim:** OpenAI's Codex guide recommends planning before coding for complex, ambiguous or hard-to-describe tasks, low reasoning effort for well-scoped tasks, and a prompt that states goal, context, constraints and a done-condition.
- **Source:** OpenAI. "Codex best practices." https://developers.openai.com/codex/learn/best-practices (fetched 2026-12-11) — "Strong first use: Context and prompts"; "Plan first for difficult tasks"; "Common mistakes".
- **Quote:** "If the task is complex, ambiguous, or hard to describe well, ask Codex to plan before it starts coding."
- **Kind:** vendor documentation.
- **Numbers:** none. Effort guidance: "Low for faster, well-scoped tasks", "Medium or High for more complex changes or debugging", "Extra High for long, agentic, reasoning-heavy tasks"; the prompt default has four parts — Goal, Context, Constraints, "Done when".
- **Strength:** weak — no measurement.
- **Contradicted by:** none found.

### F29 — OpenAI ExecPlans: self-contained, validated living plans for complex features and refactors

- **Claim:** OpenAI's execution-plan template is meant for complex features or significant refactors, must be self-contained for a stateless implementer, and makes validation steps mandatory.
- **Source:** OpenAI Cookbook. "Using PLANS.md for multi-hour problem solving." https://github.com/openai/openai-cookbook/blob/main/articles/codex_exec_plans.md — AGENTS.md snippet; "Requirements"; "Validation"; "Milestones".
- **Quote:** "When writing complex features or significant refactors, use an ExecPlan (as described in .agent/PLANS.md) from design to implementation." "Validation is not optional."
- **Kind:** vendor documentation.
- **Numbers:** the page reports a similar PLANS.md "has enabled Codex to work for more than seven hours from a single prompt"; no comparison arm.
- **Strength:** weak — anecdotal outcome.
- **Contradicted by:** F33 on the cost of heavy up-front specification for small and mid-size changes.

### F30 — Google: plan on a high-reasoning model, implement an approved plan on a fast model

- **Claim:** Gemini CLI routes Plan Mode to a high-reasoning Pro model and switches to a Flash model once a plan is approved.
- **Source:** Google. "Plan Mode." Gemini CLI documentation, https://geminicli.com/docs/cli/plan-mode/ (fetched 2026-12-11) — "Automatic Model Routing".
- **Quote:** "Once a plan is approved and you exit Plan Mode, the CLI detects the existence of the approved plan and automatically switches to a high-speed Flash model."
- **Kind:** vendor documentation.
- **Numbers:** none.
- **Strength:** weak — a product default without published evaluation; consistent with F5.
- **Contradicted by:** none found.

### F31 — Google design-doc practice: write one only when the solution is ambiguous; an implementation manual should be code

- **Claim:** A design doc is overhead worth paying only when the design is ambiguous or contentious; a doc without trade-offs should have been the program, and incremental work takes a 1–3-page mini doc.
- **Source:** Ubl. "Design Docs at Google." industrialempathy.com, 6 Jul 2020. https://www.industrialempathy.com/posts/design-docs-at-google/ — "Length"; "When not to write a design doc"; "Conclusions".
- **Quote:** "At the center of that decision lies whether the solution to the design problem is ambiguous–because of problem complexity or solution complexity, or both. If it is not, then there is little value in going through the process of writing a doc." "If a doc basically says "This is how we are going to implement it" without going into trade-offs, alternatives, and explaining decision making (or if the solution is so obvious as to mean there were no trade-offs), then it would probably have been a better idea to write the actual program right away."
- **Kind:** practitioner guidance.
- **Numbers:** 10–20 pages for a larger project; "a 1-3 page "mini design doc"" for incremental improvements; the doc "should rarely contain code, or pseudo-code except in situations where novel algorithms are described".
- **Strength:** weak — one engineer's account of practice, not a measurement.
- **Contradicted by:** F32 states a stricter default for major projects.

### F32 — Google requires an approved design doc before major projects and reviews it like code

- **Claim:** Most Google teams require an approved design doc before any major project, and the review acts as code review before code exists.
- **Source:** Manshreck (ed. MacNamara). "Documentation," ch. 10 of Winters, Manshreck, Wright (eds.), *Software Engineering at Google*, O'Reilly 2020. https://abseil.io/resources/swe-book/html/ch10.html — "Design Docs".
- **Quote:** "Most teams at Google require an approved design document before starting work on any major project." "In some respects, these design discussions act as a form of code review before any code is written."
- **Kind:** practitioner guidance.
- **Numbers:** none.
- **Strength:** weak — describes practice; gives "major project" as the trigger without defining it.
- **Contradicted by:** none found.

### F33 — Spec-driven tools are overkill for small and mid-size changes

- **Claim:** A practitioner trial found spec-driven tools turned a small bug into four user stories and made a 3–5-point feature slower than plain AI-assisted coding, with verbose markdown tedious to review and agents both ignoring and over-following the spec.
- **Source:** Böckeler. "Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl." martinfowler.com, 15 Oct 2025. https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html — "One workflow to fit all sizes?"; "Reviewing markdown over reviewing code?"; "False sense of control?".
- **Quote:** "The requirements document turned this small bug into 4 "user stories" with a total of 16 acceptance criteria" "I never even finished the full implementation, but I think in the same time it took me to run and review the spec-kit results I could have implemented the feature with "plain" AI-assisted coding, and I would have felt much more in control."
- **Kind:** practitioner guidance (hands-on trial).
- **Numbers:** one small bug → 4 user stories, 16 acceptance criteria; one 3–5-point feature not finished.
- **Strength:** weak — one practitioner, a few tasks; it agrees with the vendor criterion in F25 and F28.
- **Contradicted by:** F29 (a long plan enabled multi-hour autonomous runs, for large tasks).

## Candidate rules

1. The dispatcher sends a change straight to the implementation dispatch, with no design dispatch, when the request states the goal and the done-condition, the change stays inside one module, it alters no interface that other components consume, and the operator has no design choice to make, and the dispatch record names each of these four conditions as met (rests on F1, F3, F8, F25, F28, F31, F33).
2. The dispatcher opens a design dispatch only when the dispatch record names at least one trigger — dependent edits across several files, code the agent has not read in this repository, or two approaches whose consequences differ in a way the operator must choose (rests on F7, F22, F24, F25, F28, F29, F31).
3. The design dispatch runs at medium effort, and the dispatch record must name an edge-case trigger — code the agent did not write, a change whose every reader must be found, or a concurrency, security or schema concern — before it runs at high, and it never runs at max (rests on F13, F14, F26, F28).
4. The brief carries only what the implementer cannot reconstruct from the request and the repository — goal and out-of-scope, each open decision with its options and consequences, the constraints the result must satisfy, and the acceptance checks — and it carries no repository overview, no code beyond a signature sketch, and no prescribed sequence of the implementer's own working phases such as navigate, reproduce, patch, validate (rests on F2, F4, F15, F16, F20, F31, F33).
5. A brief for a change confined to one module stays within one page of about 500 words, and the dispatch report records the brief's word count; a longer brief names the decision that needed the room — the 500-word bound is a house threshold to test, since no source measures the optimum (rests on F4, F6, F18, F20, F31, F33).
6. Every acceptance check in the brief names the command or test that decides it and the expected result, and a check that needs human judgement carries an explicit marker (rests on F20, F26, F28, F29).
7. The implementation dispatch waits for the operator's confirmation only when the brief lists at least one decision the operator owns or an irreversible or outward-facing step; otherwise it starts at once on the brief's recommended options, and the brief goes to the operator together with the result (rests on F19, F20, F21, F22, F23, F27, F31).
8. The implementation dispatch receives the confirmed brief as one consolidated document with the operator's answers merged into its text, never the design transcript or a trail of follow-up messages (rests on F17, F26, F29).
9. The implementation dispatch tracks the brief's acceptance checks as a progress list that its transcript updates as each check passes, and it ends verification once every check has passed and the full suite has run once (rests on F1, F2, F29).
10. When the same acceptance check fails twice, the implementation dispatch writes a short plan for that failing part alone before its next attempt rather than returning to a full design dispatch, and the transcript shows that plan (rests on F2, F10, F11).
11. The implementation dispatch of a confirmed brief runs at an effort no higher than the design dispatch's, recorded in the dispatch record — a candidate that awaits a project test, since its evidence comes from function-level tasks and one vendor's routing default (rests on F5, F26, F30).

## Not opened

Every source I attempted downloaded; `https://developers.openai.com/codex/best-practices` returned 404, and the guide was read at `/codex/learn/best-practices` instead. The live `anthropic.com/engineering/claude-code-best-practices` URL now serves the same page as the current Claude Code docs, so its earlier text was read from Wayback snapshots (F25).

Read in part only:
- Khatri, "Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories," arXiv 2607.27250 — abstract only; cited beside F15.
- Gema et al., "Inverse Scaling in Test-Time Compute," arXiv 2507.14417 — abstract only (F14).
- Li et al., "Structured Chain-of-Thought Prompting for Code Generation," arXiv 2305.06599, and Lei et al., "Planning-Driven Programming (LPW)," arXiv 2411.14503 — downloaded and searched; no passage I read supported a finding, so neither is cited.

Identified in searches but not opened in this run (their claims are not used above):
- SWE-Debate, arXiv 2507.23348 (a search summary reports a removed edit plan costing 6 points on SWE-bench Verified).
- "From Coarse to Fine: Self-Adaptive Hierarchical Planning for LLM Agents," arXiv 2604.23194, and ReCode, arXiv 2510.23564 (plan granularity).
- "Citation Discipline in Spec-Driven Development," arXiv 2606.30689; "Grounding AI Agents in Contracts: Spec-Driven Test Generation," arXiv 2608.17177; "Constraint Decay," arXiv 2605.06445; CURRANTE study design, arXiv 2601.03878.
- Cocoa co-planning system; GitHub Copilot Workspace user research; Google Developers Blog post announcing Gemini CLI plan mode.
