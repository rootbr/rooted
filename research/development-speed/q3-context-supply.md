# Q3. How much context a coding agent should be given, in what form, and what excess context costs

## Answer

Hand the developer agent a small, script-selected set of rules in compact form, with the full card one lookup away, rather than a library to browse: in controlled studies, context irrelevant to the task lowers accuracy even when the relevant part is present (F20, F23, F24), and in coding agents the agent's own reading dominates the token bill (reads are 76% of tokens in F10; input is 97–99% of tokens in F11).
The closest coding-agent evidence points the same way: repository context files leave success unchanged while raising cost by 20–23% and reasoning tokens by 10–22% (F1), 92 of 98 public skills have no measurable effect and comprehensive skills can anchor the agent on the wrong template (F3), and curated skills help most as one to three focused skills (+18–19 pp) rather than four or more (+10.1 pp) or comprehensive documentation (+0.7 pp, five tasks) (F4).
Selection quality decides whether supplied context helps: a correctly selected 217-token summary raised resolution from 26.3% to 34.3%, while summaries the agent retrieved itself lowered it to 22.2% (F5, 99 tasks), and near-miss items harm more than unrelated ones (F27).
The number of rules is a cost of its own: Claude Opus 4 and Sonnet 4 satisfy about 94% of 100 simultaneous simple instructions but 68–77% of 250 (F18), and six coding-style instructions cut Claude 3.5 Sonnet's all-instructions success from 0.96 to 0.80 (F19).
Form matters: a skeleton of declarations localized edits better than the full file at one seventh of the cost (F9), a 100-line file window beat both 30 lines and the whole file (F8), and BM25 context grown from 13k to 50k tokens lowered resolution although it raised recall (F7).
Removing context is not free: stripping 38.4% of tool-output tokens raised Claude Code's billed cost by 6.8% because the agent re-fetched what it lost, and cache traffic is about 80% of the bill (F12), so cards supplied once in the dispatch prompt cost less than cards fetched over several turns.
Contradicting evidence exists — a paired study found AGENTS.md cut Codex's median wall time by 28.6% with quality unmeasured (F2), Anthropic attributes 80% of a browsing benchmark's variance to tokens spent (F38), and newer frontier models lose less with length (F11, F23) — so the gain from compaction has to be measured on the project's own dispatches.
I found no study that tests a pre-selected rule-card set against browsing a rule library in a coding agent; the nearest are skill routing (F6), oracle-versus-free context reuse (F5) and skill-count ablations (F4).

## Findings

### F1 — Repository context files raise cost and steps without raising success

- Claim: Adding AGENTS.md-style context files, LLM-generated or developer-written, did not significantly change task success of four coding agents but raised steps, reasoning tokens and cost, and their repository overviews did not shorten the path to the relevant file.
- Source: Gloaguen, Mündler-Sasahara, Müller, Raychev et al., "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?", arXiv 2602.11988, 2026, https://arxiv.org/abs/2602.11988 — Abstract; §4.2 Main Results; §4.3 "Context files do not provide effective overviews", "Following context files requires more thinking"; Tables 2–3; Figures 4–6.
- Quote: "Surprisingly, we find that providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average." "Both on SWE-bench and CTXbench, and for all agents, the context files do not meaningfully reduce this metric, while increasing the number of required steps significantly for GPT-5.1 mini, as shown in Figure 4."
- Kind: controlled experiment.
- Numbers: Claude Code + Sonnet-4.5, Codex + GPT-5.2, Codex + GPT-5.1 mini, Qwen Code + Qwen3-30b-coder; SWE-bench Lite (300 tasks) and CTXbench (138 tasks, 12 repositories). LLM-generated files: resolution −0.5 pp (SWE-bench) and −2 pp (CTXbench), p = 0.87 and 0.37; steps +2.45 and +3.92; cost +20% and +23% (p < 0.001%). Developer files: +2.4 pp (p = 0.21), improving every agent except Claude Code; +3.34 steps; cost up to +19%. Reasoning tokens: +22% (GPT-5.2) and +10% (GPT-5.1 mini) with LLM-generated files on SWE-bench. Instructions were followed: `uv` used 1.6 times per instance when mentioned versus under 0.01 when not.
- Strength: moderate-to-strong — paired design over two benchmarks, four agents and significance tests; Python only and one sample per agent.
- Contradicted by: F2 (AGENTS.md lowered Codex's median wall time and output tokens); F4 (curated procedural Skills raised pass rate by 16.6 pp).

### F2 — An AGENTS.md file shortened Codex runs in a paired study without a quality measure

- Claim: With the repository's AGENTS.md present, Codex finished small pull-request tasks with lower median wall time and fewer output tokens, while total tokens stayed about the same.
- Source: Lulla, Mohsenimofidi, Galster, Zhang et al., "On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents", arXiv 2601.20404, 2026, https://arxiv.org/abs/2601.20404 — Abstract; §3.1.8 Metrics; §4 Table 1.
- Quote: "Our results show that the presence of AGENTS.md is associated with a lower median runtime (Δ28.64%) and reduced output token consumption (Δ16.58%), while maintaining a comparable task completion behavior."
- Kind: controlled experiment (paired, same task and snapshot).
- Numbers: Codex with gpt-5.2-codex; 10 repositories, 124 pull requests. Wall time median 98.57 s → 70.34 s (−28.64%), mean 162.94 s → 129.91 s; output tokens median 2,925 → 2,440 (−16.58%); both significant (Wilcoxon, p < 0.05). Total tokens median 223,707 → 226,582 (not lower). Output quality was not evaluated beyond a manual sanity check of 50 outputs.
- Strength: weak-to-moderate — one agent and one model, no correctness measure.
- Contradicted by: F1 (context files raised steps and cost by about 20%).

### F3 — Most public SWE skills have no effect, and a comprehensive skill can override the task

- Claim: Injecting a public agent skill left the pass ratio of real SWE tasks essentially unchanged for 92 of 98 skills, and harmful skills worked by anchoring the agent on their concrete templates against the task's explicit instructions.
- Source: Han, Zhang, Song, Fang et al., "SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?", arXiv 2603.15401, 2026, https://arxiv.org/abs/2603.15401 — Abstract; §4.2 Finding 1 and Finding 3; Figure 5.
- Quote: "When a task exercises only a narrow slice of this knowledge, the surplus context can interfere with the agent’s work." "Because the template matches the task so closely, the agent copies its details, including this location, instead of following the task’s instructions."
- Kind: controlled experiment (paired with/without skill).
- Numbers: 98 skills × 10 requirements × 4 configurations (Codex with GPT-5.4-mini or Kimi-K2.6; Claude Code with Kimi-K2.6 or Haiku 4.5) = 3,920 pairs. Pass ratio 76.59% → 76.93%; 92 skills Ineffective, 4 Golden, 2 Harmful; 69.2% of pairs identical. asyncio-patterns 83.20 → 66.24 (−16.96 points). github-actions-templates under Claude Code + Haiku 4.5: one requirement 100 → 12.5. In 39 of the 118 pairs with a loss of 50 points or more, the assisted run's deliverable was missing or misplaced.
- Strength: moderate-to-strong — large paired sample with a per-skill test; the models are small or mid-tier and the skills are generic public ones.
- Contradicted by: F4 (curated, task-specific Skills gave +16.6 pp).

### F4 — Curated skills help, and focused ones help more than many or exhaustive ones

- Claim: Curated Skills raised pass rate on expertise-heavy tasks, with the gain shrinking when four or more Skills or comprehensive documentation were supplied, and model-written Skills did not reproduce the gain.
- Source: Li, Liu, Chen, You et al., "SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks", arXiv 2602.12670 (v4), 2026, https://arxiv.org/abs/2602.12670 — Abstract; §5 Finding 6; §6 "Implications for Skill authoring"; Appendix F Tables 8–9; Appendix L.4.
- Quote: "First, Skill quantity: tasks paired with one Skill gain +18.0 pp, 2–3 Skills gain +19.0 pp, and ≥4 Skills give only +10.1 pp, suggesting excess content creates overhead or conflicting guidance. Second, Skill complexity: compact and standard-length Skills (+19.0 and +21.5 pp) outperform detailed (+14.5 pp) and comprehensive documentation (+0.7 pp); focused procedural guidance beats exhaustive prose."
- Kind: controlled experiment for Skills versus none; observational for the size buckets (tasks are grouped, not randomized to sizes).
- Numbers: 87 tasks, 8 domains, 18 model–harness configurations, 3 trials. Pass rate 33.9% → 50.5% (+16.6 pp; per configuration +4.1 to +25.7 pp). Quantity buckets: 1 Skill (23 tasks) 32.2 → 50.2%; 2–3 (43 tasks) 34.4 → 53.4%; ≥4 (21 tasks) 34.8 → 44.9%. Length buckets: compact (22) 37.6 → 56.6%; standard (22) 19.8 → 41.2%; detailed (38) 39.3 → 53.8%; comprehensive (5) 39.3 → 40.0%. Tokens moved in both directions (OpenHands + Claude Sonnet 4.6 1.83M → 2.87M; OpenHands + Claude Opus 4.7 1.77M → 1.09M); agent time broadly unchanged (Opus 4.7 10.0 → 6.5 min per task).
- Strength: moderate — paired main effect across many configurations; the size effects rest on between-task comparisons with small buckets, and the authors name the lack of a length-matched baseline.
- Contradicted by: F3 (generic skills: no effect); F39 (argues for comprehensive contexts).

### F5 — Compact context helps only when it is selected correctly

- Claim: Giving a coding agent the correct 217-token summary of a related past task raised resolution, while the agent's own retrieval of summaries lowered it below no context, and free retrieval of full trajectories was the costliest setting.
- Source: Zhu, Wu, Hu, Zhu et al., "SWE-ContextBench: A Benchmark for Context Learning in Coding", arXiv 2602.08316, 2026, https://arxiv.org/abs/2602.08316 — Abstract; §3.3 settings; §3.3.1 Accuracy Analysis; §3.3.2 Efficiency Analysis; Table 4.
- Quote: "Overall speaking, concise summaries are highly effective when correctly selected, but misleading when irrelevant." "Thus, in this setup, summary-based reuse does not reduce cost relative to the baseline, and autonomous retrieval tends to increase repository access and overall token consumption."
- Kind: controlled experiment.
- Numbers: Claude Sonnet 4.5, 99 related tasks of SWE-ContextBench Lite, five settings. Resolved: no context 26.26%; oracle summary 34.34%; free (agent-retrieved) summary 22.22%; oracle full trajectory 27.27%; free full trajectory 26.26%. Summary 217.1 tokens versus trajectory 25,633.7 tokens. Mean runtime 5.95–6.78 min (medians 331–356 s); cost $0.77 (oracle trajectory), $0.79 (no context), $0.85 (oracle summary), $0.91 (free summary), $0.98 (free trajectory). Cache reads were over 97% of tokens.
- Strength: weak-to-moderate — one model and 99 tasks, so one task moves resolution by about 1 pp; no intervals reported.
- Contradicted by: F29 (agent-driven tool search raised selection accuracy against loading every tool).

### F6 — Selecting by name and description alone loses accuracy against selecting by body

- Claim: In a pool of about 80,000 skills, routers that saw only name and description lost 37–44 pp of routing accuracy against routers that saw the skill body, and better routing raised the end-to-end success of coding agents in Claude Code.
- Source: Zheng, Zhang, Ma, Yu et al., "SkillRouter: Skill Routing for LLM Agents at Scale", arXiv 2603.22455, 2026, https://arxiv.org/abs/2603.22455 — Abstract; §1; §5.5 Table 8.
- Quote: "Across representative dense and reranking baselines on this setting, hiding the skill body causes a 37–44 percentage point drop in routing accuracy." "Both top-1 and top-10 yield similar overall success (∼27.6–27.8%), suggesting diminishing returns from expanding the shortlist beyond a quality threshold."
- Kind: controlled experiment.
- Numbers: 75-query core set; end-to-end with Kimi-K2.5, glm-5, Claude Sonnet 4.6 and Claude Opus 4.6 in Claude Code, 3 trials, 1200 s timeout: no skills 14.89%, gold skills 32.67%, SkillRouter top-1 27.56%, top-10 27.78%, base router top-1 25.78%, top-10 25.45%. Gain over the base router +3.22 pp for the two Claude models, +0.89 pp for the other two.
- Strength: moderate — the body-versus-metadata effect is controlled for length; the end-to-end set is small (75 tasks).
- Contradicted by: F32 (vendor design selects skills by name and description).

### F7 — More retrieved repository code lowered resolution although it raised recall

- Claim: On SWE-bench, raising the BM25 context limit from 13k to 50k tokens raised recall of the files the fix edits but lowered resolution, and collapsing the oracle files to the edited lines ±15 raised it.
- Source: Jimenez, Yang, Wettig, Yao et al., "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?", ICLR 2024, arXiv 2310.06770, https://arxiv.org/abs/2310.06770 — §4.1; §5 "Difficulty correlates with context length"; Tables 2, 3 and 6; Figure 5.
- Quote: "Even when increasing the maximum context size for BM25 would increase recall with respect to the oracle files, performance drops, as shown in Table 2, as models are simply ineffective at localizing problematic code."
- Kind: controlled experiment.
- Numbers: 2,294 tasks. Claude 2 resolved 1.96% (13k), 1.87% (27k), 1.22% (50k); BM25 recall of all oracle files 26.09%, 39.83%, 45.90%. "Oracle"-collapsed: GPT-4 1.3% → 3.4%, Claude 2 4.8% → 5.9%.
- Strength: moderate — clean manipulation on a large set, but 2023 models with very low base rates and single-shot generation, not an agent.
- Contradicted by: F16 (canonical documents raised GPT-4o on SWE-bench by 27.4%); consistent once "relevant" and "more" are separated.

### F8 — A bounded file window and short history beat both less and more context

- Claim: In SWE-agent, a 100-line file viewer beat both 30 lines and the whole file, keeping only the last five observations beat full history, and an iterative search that shows every match was worse than no search tool.
- Source: Yang, Jimenez, Wettig, Lieret et al., "SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering", arXiv 2405.15793, 2024, https://arxiv.org/abs/2405.15793 — §3 Context management; §5.1 Analysis of ACI Design; Table 3.
- Quote: "We also find that agents are sensitive to the number of lines the file viewer displays." "However, when given a large number of search results, agents tend to look through every match exhaustively, calling next until each result has been inspected."
- Kind: controlled experiment (ablation).
- Numbers: GPT-4 Turbo, SWE-bench Lite (300 tasks). File viewer: 100 lines 18.0%, 30 lines 14.3%, full file 12.7%. History: last 5 observations 18.0%, full history 15.0%. Search: summarized 18.0%, no search 15.7%, iterative 12.0%.
- Strength: moderate — controlled ablation on one model; a 3–6 pp difference is 9–18 tasks of 300.
- Contradicted by: F12 (removing tool output raised cost in Claude Code); F14 (summarization beat pruning in an enterprise workflow).

### F9 — A skeleton of declarations localized better than the full file at a seventh of the cost

- Claim: Agentless localized the code to edit more often from a skeleton of class and function headers than from complete files, at lower cost, and its hierarchical pipeline resolved more SWE-bench Lite issues with far fewer tokens than SWE-agent.
- Source: Xia, Deng, Dunn, Zhang, "Agentless: Demystifying LLM-based Software Engineering Agents", arXiv 2407.01489, 2024, https://arxiv.org/abs/2407.01489 — §3.1 Localization; §5.1 Table 1; §5.2 Table 2.
- Quote: "Compared to providing the entire file context to the model, the skeleton format is a much more concise representation, especially when the file contains thousands of lines, making it impractical/costly to process all at once with existing LLMs."
- Kind: controlled experiment (Table 2 ablation); observational cross-system comparison (Table 1).
- Numbers: GPT-4o, SWE-bench Lite (300). Related-element localization containing the ground truth: skeleton 58.33% at $0.02, complete file 53.67% at $0.15. Table 1: Agentless 32.00% at $0.70 and 78,166 tokens per task; SWE-agent with Claude 3.5 Sonnet 23.00% at $1.62 and 521,208 tokens; SWE-agent with GPT-4o 18.33% at $2.53 and 498,346 tokens.
- Strength: moderate — the ablation is direct; the cross-system comparison mixes scaffolds and models.
- Contradicted by: none found.

### F10 — Reading files takes most of a coding agent's tokens

- Claim: In Mini-SWE-Agent trajectories with Claude Sonnet 4.5 on SWE-bench Verified, read operations consumed 76.1% of tokens, and task-aware pruning of read output cut tokens without lowering resolution.
- Source: Wang, Shi, Yang et al., "SWE-Pruner: Self-Adaptive Context Pruning for Coding Agents", arXiv 2601.16746, 2026, https://arxiv.org/abs/2601.16746 — §2 Motivation, Figure 2; §5.1 Table 1.
- Quote: "As shown in Figure 2, read-type operations consume an overwhelming 76.1% of total tokens, significantly exceeding execute (12.1%) and edit (11.8%) operations combined."
- Kind: observational (token share); controlled experiment (pruning).
- Numbers: SWE-bench Verified (500). Claude Sonnet 4.5: resolved 353 → 360 (70.6% → 72.0%), tokens 0.911M → 0.701M (−23.1%), cost $0.504 → $0.369, rounds 51.0 → 41.7. GLM 4.6: 55.4% → 56.6%, tokens −38.3%.
- Strength: moderate — two models, one scaffold, one run each.
- Contradicted by: F12 (token reduction did not reduce billed cost in Claude Code).

### F11 — Input tokens dominate agent cost, and costlier runs of the same task are not more accurate

- Claim: Across up to twelve frontier models, input tokens were 97–99% of consumption, the costliest run of a task used about twice the tokens of the cheapest without higher accuracy, and costly runs re-viewed files they had already inspected.
- Source: Bai, Huang, Zeng et al., "How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks", arXiv 2604.22750 (v4), 2026, https://arxiv.org/abs/2604.22750 — Abstract; §4 Token Consumption of Coding Agents, Figure 3; Table 1 discussion.
- Quote: "Yet even after controlling for difficulty, spending more tokens barely helps: in a between–within logistic regression with model fixed effects, the between-problem coefficient is strongly negative (β=−0.55, p<0.001), while the within-problem coefficient, which compares runs of the same problem, is close to zero (β=+0.03, p=0.03)." "We further examine repeated actions and find that high-cost runs involve more redundant work: compared with the cheapest run of the same problem, the most expensive run re-views already inspected files 1.34 more times and re-edits already modified files 2.81 more times on average, suggesting inefficient exploration (Figure 3,c; Appendix C.2)."
- Kind: observational study (large, repeated runs).
- Numbers: OpenHands and mini-SWE-agent on SWE-bench Verified and other environments. Accuracy MinCost → LowerCost +4.4 pp, then flat; MaxCost −0.89 pp against UpperCost (95% CI [−1.87, 0.11]); the seven older models lose 1.4 pp at MaxCost (CI [−2.7, −0.1]), the four newest do not. Output is 1–5% of tokens but 26–53% of dollars.
- Strength: moderate-to-strong — many models and repeated runs; the within-task comparison ranks natural runs rather than assigned budgets.
- Contradicted by: F38 (token usage explained 80% of variance on BrowseComp).

### F12 — Removing tool output raised Claude Code's billed cost

- Claim: In paired, provider-billed Claude Code runs, the most aggressive tool-output compression removed 38.4% of tool-output tokens yet raised billed cost by 6.8%, because cache traffic dominates the bill and the agent spent extra turns re-retrieving what was removed.
- Source: Weinberger, Hozez, "Token Reduction Is Not Cost Reduction", arXiv 2607.12161 (v5), 2026, https://arxiv.org/abs/2607.12161 — Abstract; §1 contributions; §6.2 Billed cost decomposition; §7.2.
- Quote: "The most aggressive compression setup reduced delivered tool-output tokens by 38.4% but increased billed cost by 6.8%." "We also find that compression can alter the agent trajectory by inducing additional retrieval, diagnosis, testing, or turns, offsetting local token savings."
- Kind: controlled experiment (paired, block-randomized).
- Numbers: Claude Code; 2,908 runs, 103 tasks, 7 repositories, 3 models, up to 5 effort levels. Per-task correlation between tool-output reduction and cost change r = 0.15. Bill shares: cache creation 44.3% [43.2, 45.3], cache reads 35.4%, output 10.4%, uncached input 1.3%. Mean run ≈117k cache-read tokens, ≈12k cache-creation tokens, ≈715 output tokens. Aggressive compression also reduced completion on a SWE-bench-derived Go subset.
- Strength: moderate-to-strong — billed, paired and pre-specified; two authors and a single harness.
- Contradicted by: F10, F13 (token reduction cut cost in other scaffolds).

### F13 — Masking old observations halves cost without losing solve rate

- Claim: In SWE-agent on SWE-bench Verified, replacing observations older than a rolling window with placeholders halved instance cost while matching or slightly exceeding the solve rate of LLM summarization.
- Source: Lindenbauer, Slinko, Felder, Bogomolov et al., "The Complexity Trap: Simple Observation Masking Is as Efficient as LLM Summarization for Agent Context Management", DL4C workshop at NeurIPS 2025, arXiv 2508.21433, https://arxiv.org/abs/2508.21433 — Abstract; §4 Table 1; §4.4 Trajectory Elongation; Table 4.
- Quote: "We find that a simple environment Observation Masking strategy halves cost relative to the Raw Agent while matching, and sometimes slightly exceeding, the solve rate of LLM-Summary."
- Kind: controlled experiment.
- Numbers: n = 500, five model configurations, window M = 10, turn limit 250. Qwen3-Coder 480B: raw 53.4% at $1.29; masking 54.8% at $0.61 (−52.7%); summary 53.8% at $0.64. Qwen3-32B: masking 15.0% versus raw 17.0%. Gemini 2.5 Flash summary trajectories 15% longer than masking (52 versus 44 turns).
- Strength: moderate-to-strong — paired bootstrap intervals across five configurations; open-weight and Gemini models only.
- Contradicted by: F14 (summarization beat pruning); F12.

### F14 — Pruning to recent tool calls raised success and cut tokens in an enterprise workflow (abstract only)

- Claim: For a GPT-5 agent itemizing hotel expenses over MCP, keeping only the last five tool calls raised complete itemization and cut tokens and time, and adding summarization raised it further.
- Source: Lodha, Pahlavikhah Varnosfaderani, Chakraborty, Mithal, "Less Context, Better Agents: Efficient Context Engineering for Long-Horizon Tool-Using LLM Agents", arXiv 2606.10209, 2026, https://arxiv.org/abs/2606.10209 — Abstract.
- Quote: "The full-context configuration reached 71.0% but consumed 1,480,996 tokens and 14.56 hours per benchmark. Context pruning to the last 5 tool calls achieved 79.0% complete itemization with 535,274 tokens—a 63.9% reduction—in 5.39 hours."
- Kind: controlled experiment.
- Numbers: GPT-5, 50 tasks, 5 runs. Pruning plus summarization (window 3): 91.6% with 553,374 tokens in 5.79 hours.
- Strength: weak-to-moderate — one enterprise workflow and 50 tasks; the authors limit the claim to that workflow class; abstract only.
- Contradicted by: F13 (summarization did not beat masking on SWE-bench).

### F15 — Clean-context subagents for viewing and editing raised resolution and cut cost (abstract only)

- Claim: Splitting code viewing and editing into subagents with clean contexts raised SWE-bench Verified resolution and cut inference cost.
- Source: Zhang, Pei, Li, Jin et al., "SWE-Edit: Rethinking Code Editing for Efficient SWE-Agent", arXiv 2604.26102, 2026, https://arxiv.org/abs/2604.26102 — Abstract and §1 only.
- Quote: "On SWE-Bench Verified, this decomposition raises resolve rate by 2.1 pp and cuts inference cost by 17.9%, with consistent gains across multiple reasoning-model families (Kimi-K2, MiniMax-M2.1, GLM-4.7)."
- Kind: controlled experiment (abstract only).
- Numbers: +2.1 pp resolved, −17.9% cost.
- Strength: weak — I read only the abstract and introduction.
- Contradicted by: F33 (a fresh subagent must first gather context, which can make it slower).

### F16 — Canonical documents help code generation, and retrievers struggle to find them (abstract and introduction only)

- Claim: Supplying the canonical documents raised code generation markedly, while retrievers often failed to fetch useful documents and generators used retrieved context poorly.
- Source: Wang, Asai, Yu et al., "CodeRAG-Bench: Can Retrieval Augment Code Generation?", arXiv 2406.14497, 2024, https://arxiv.org/abs/2406.14497 — Abstract; §1.
- Quote: "We find that while retrieving high-quality contexts improves code generation, retrievers often struggle to fetch useful contexts, and generators face limitations in using those contexts effectively."
- Kind: controlled experiment.
- Numbers: 10 retrievers, 10 LMs, about 9k tasks. GPT-4o +27.4% on SWE-Bench and +6.9% on ODEX-hard with canonical documents.
- Strength: weak-to-moderate — large evaluation, but I read only the abstract and introduction.
- Contradicted by: F7 (more retrieved code lowered resolution); consistent once relevance is separated from volume.

### F17 — Retrieved similar code can lower repository-level code generation (abstract and introduction only)

- Claim: In repository-level code generation, in-file context and API information helped, while retrieved similar code snippets introduced noise and lowered results.
- Source: Gu, Chen, Wang et al., "What to Retrieve for Effective Retrieval-Augmented Code Generation? An Empirical Study and Beyond", arXiv 2503.20589, 2025, https://arxiv.org/abs/2503.20589 — Abstract; §1.
- Quote: "Through an empirical study on two benchmarks, we demonstrate that in-context code and potential API information significantly enhance LLM performance, whereas retrieved similar code often introduces noise, degrading results by up to 15%."
- Kind: controlled experiment.
- Numbers: CoderEval and RepoExec; up to −15% with similar-code retrieval.
- Strength: weak — I read only the abstract and introduction.
- Contradicted by: none found.

### F18 — Instruction adherence falls as the number of simultaneous instructions rises

- Claim: Across 20 models given 10 to 500 simultaneous keyword-inclusion instructions, accuracy fell with density, Claude 4 models held about 94% to 100 instructions and fell steeply after, later instructions were dropped more often in the mid range, and response time grew.
- Source: Jaroslawicz, Whiting, Shah, Maamari, "How Many Instructions Can LLMs Follow at Once?", arXiv 2507.11538, 2025, https://arxiv.org/abs/2507.11538 — Abstract; §4.3–4.7; Table 1.
- Quote: "We evaluate 20 state-of-the-art models across seven major providers and find that even the best frontier models only achieve 68% accuracy at the max density of 500 instructions."
- Kind: controlled experiment.
- Numbers: 5 runs per density. claude-opus-4 at 10/50/100/250/500 instructions: 100%, 100%, 94.6%, 67.9%, 44.6%; claude-sonnet-4: 100%, 98.0%, 94.4%, 77.2%, 42.9%. Primacy effect peaks around 150–200 instructions. Latency of claude-opus-4: 24.94 s (10), 75.45 s (100), 132.63 s (250); o3 26.30 s → 219.58 s at 250. Latency is confounded with the longer report the task requires.
- Strength: moderate — clean dose-response over many models; the instructions are keyword inclusions, far simpler than programming rules.
- Contradicted by: F19 shows GPT-4o flat on code-style instructions up to six.

### F19 — Code-style instructions combine badly even at six

- Claim: On Python tasks with up to six style instructions, the share of answers that satisfy all instructions fell for most models, while functional correctness stayed stable.
- Source: Harada, Yamazaki, Taniguchi et al., "When Instructions Multiply: Measuring and Estimating LLM Capabilities of Multiple Instructions Following", Findings of EMNLP 2025, arXiv 2509.21051, https://arxiv.org/abs/2509.21051 — §4.3 Result (StyleMBPP); Figure 5; Table 11.
- Quote: "Specifically, while both models can follow the “Characters per line” instruction with high success rates (99% for Gemini 1.5 Pro and 97% for Claude 3.5) when it is presented in isolation, their performance drops dramatically to 20% and 2% respectively when this instruction is combined with five other instructions."
- Kind: controlled experiment.
- Numbers: ten models; StyleMBPP from MBPP's 500 problems. Prompt-level accuracy (Table 11) from 1 to 6 instructions: Claude 3.5 Sonnet 0.96 → 0.80; Gemini 1.5 Pro 0.97 → 0.82; DeepSeek-V3 0.92 → 0.74; GPT-4o 0.93 → 0.94.
- Strength: moderate — code-specific and verifiable, but older models and simple style rules.
- Contradicted by: the GPT-4o row of the same table, which does not decline.

### F20 — One irrelevant sentence lowers reasoning accuracy sharply

- Claim: Adding one irrelevant sentence to grade-school math problems lowered accuracy for every prompting technique, and an instruction to ignore irrelevant information recovered only part of the loss.
- Source: Shi, Chen, Misra, Scales et al., "Large Language Models Can Be Easily Distracted by Irrelevant Context", ICML 2023, arXiv 2302.00093, https://arxiv.org/abs/2302.00093 — §4.3; §5.1; Tables 2–3.
- Quote: "The drop on macro accuracy is especially large, showing that fewer than 30% of the base problems are consistently solved after adding distractors."
- Kind: controlled experiment.
- Numbers: code-davinci-002 with chain of thought: base 95.0% (100 problems) → 72.4% micro accuracy on GSM-IC-4K, 6.0% macro; with the "ignore irrelevant information" instruction 77.8% micro. Self-consistency over 20 samples raised micro accuracy by more than 11 pp.
- Strength: moderate — clean manipulation; 2022 models and arithmetic, not code.
- Contradicted by: F34 (OpenAI reports strong GPT-4.1 performance on mixed relevant and irrelevant code, without numbers).

### F21 — Relevant information in the middle of a long context is used worst, and more documents add little

- Claim: Accuracy depended on where the relevant document sat, falling below closed-book when it sat mid-context, and retrieving 50 instead of 20 documents added only about 1–1.5%.
- Source: Liu, Lin, Hewitt, Paranjape et al., "Lost in the Middle: How Language Models Use Long Contexts", TACL 2024, arXiv 2307.03172, https://arxiv.org/abs/2307.03172 — §1; §2.3; §5, Figure 11; Table 1.
- Quote: "Using more than 20 retrieved documents only marginally improves reader performance (∼1.5% for GPT-3.5-Turbo and ∼1% for Claude-1.3), while significantly increasing the input context length (and thus latency and cost)."
- Kind: controlled experiment.
- Numbers: multi-document QA on 2,655 NaturalQuestions-Open queries with 10, 20 and 30 documents (20 documents ≈ 4k tokens). GPT-3.5-Turbo closed-book 56.1%, oracle 88.3%; mid-position accuracy in 20- and 30-document settings fell below 56.1%.
- Strength: moderate — widely replicated; 2023 models.
- Contradicted by: F23 (degradation also occurs with evidence at the best positions, so position is not the only factor).

### F22 — Reasoning degrades at 3,000 tokens of padding

- Claim: Padding the same reasoning questions to 3,000 tokens lowered average accuracy across models from 0.92 to 0.68.
- Source: Levy, Jacoby, Goldberg, "Same Task, More Tokens: the Impact of Input Length on the Reasoning Performance of Large Language Models", ACL 2024, arXiv 2402.14848, https://arxiv.org/abs/2402.14848 — §1; §4.
- Quote: "We show that LLMs quickly degrade in their reasoning capabilities, even on input length of 3000 tokens, which is much shorter than their technical maximum (on average over all tested models, a drop in accuracy from 0.92 to 0.68)."
- Kind: controlled experiment.
- Numbers: GPT-4 (1106), GPT-3.5, Gemini Pro, Mistral Medium, Mixtral 8x7B; padding 250–3,000 tokens; 600 samples per point.
- Strength: moderate — controlled padding; early-2024 models.
- Contradicted by: none found.

### F23 — Length alone hurts even with perfect retrieval

- Claim: With the evidence retrievable verbatim, accuracy still fell as input grew, even when the added tokens were whitespace or masked; closed models fell less.
- Source: Du, Tian, Ronanki, Rongali et al., "Context Length Alone Hurts LLM Performance Despite Perfect Retrieval", Findings of EMNLP 2025, arXiv 2510.05381, https://arxiv.org/abs/2510.05381 — §1; §3.2; §4.1 Table 2; §4.2.
- Quote: "Our systematic experiments across 5 open- and closed-source LLMs on math, question answering, and coding tasks reveal that, even when models can perfectly retrieve all relevant information, their performance still degrades substantially (13.9%–85%) as input length increases but remains well within the models’ claimed lengths."
- Kind: controlled experiment.
- Numbers: whitespace padding 0 / 7,500 / 15,000 / 30,000 tokens. GPT-4o HumanEval 68.3, then 0.0, 0.0, −3.1; GSM8K 87.8, then −7.0, −8.5, −7.0. Row labelled "Claude-3.5" (the text names Claude-3.7-Sonnet): MMLU 82.2, then −41.7, −38.8, −67.6; HumanEval 90.2, then −0.6, −5.4, −4.8. The Claude VarSum and HumanEval rows are identical, which suggests a transcription error in the table. Open models: 48% drop for Llama on VarSum, 30% for Mistral on GSM8K.
- Strength: moderate — clean length manipulation; small set of models and synthetic tasks.
- Contradicted by: its own closed-model results show small drops on HumanEval.

### F24 — Focused prompts beat full prompts for every model tested

- Claim: On conversational QA, every one of 18 models scored markedly higher on a focused prompt of about 300 tokens than on the full prompt of about 113k tokens, and distractors lowered performance more as input grew.
- Source: Hong, Troynikov, Huber, "Context Rot: How Increasing Input Tokens Impacts LLM Performance", Chroma Technical Report, 2025-07-14, https://research.trychroma.com/context-rot — "LongMemEval" section; "Impact of Distractors" section; Conclusion.
- Quote: "Across all models, we see significantly higher performance on focused prompts compared to full prompts." "Even a single distractor reduces performance relative to the baseline (needle only), and adding four distractors compounds this degradation further."
- Kind: industrial measurement (vendor technical report with controlled conditions).
- Numbers: 18 models including Claude 4, GPT-4.1, Gemini 2.5, Qwen3; 306 LongMemEval prompts, ~113k tokens full versus ~300 tokens focused; GPT-4.1 judge with >99% human alignment. Per-model scores appear only in charts, which I did not read off. Claude models showed the largest focused–full gap, driven by abstentions.
- Strength: moderate — many current models and controlled conditions; vendor report without intervals, retrieval-style tasks.
- Contradicted by: none found.

### F25 — Without literal overlap, effective context length is short

- Claim: When the question and the relevant passage share few words, most long-context models fell below half their short-context score by 32k tokens.
- Source: Modarressi, Deilamsalehy, Dernoncourt, Bui et al., "NoLiMa: Long-Context Evaluation Beyond Literal Matching", ICML 2025, arXiv 2502.05167, https://arxiv.org/abs/2502.05167 — Abstract; §4 Table 3.
- Quote: "At 32K, for instance, 11 models drop below 50% of their strong short-length baselines. Even GPT-4o, one of the top-performing exceptions, experiences a reduction from an almost-perfect baseline of 99.3% to 69.7%."
- Kind: controlled experiment.
- Numbers: 13 models claiming ≥128k context; effective length (85% of base) at most 2k for most models with base >90%, 8k for GPT-4o.
- Strength: moderate — retrieval task rather than coding; Claude 3.5 Sonnet is the newest Claude model tested.
- Contradicted by: none found.

### F26 — Dense contexts shrink the effective context window (abstract only)

- Claim: At an equal length of about 12k tokens, contexts that introduce distinct information at a higher rate lowered near-perfect retrieval below 60%.
- Source: Dettori, Boffa, Giordano, Drago et al., "Dense Contexts Are Hard Contexts: Lexical Density Limits Effective Context in LLMs", arXiv 2606.06203, 2026, https://arxiv.org/abs/2606.06203 — Abstract.
- Quote: "We observe a sharp performance collapse in higher-density benchmarks: models that are near-perfect in sparse contexts drop below 60% retrieval score on denser ones."
- Kind: controlled experiment.
- Numbers: open-weight models 9B–685B; three needle benchmarks of ≈12k tokens.
- Strength: weak-to-moderate — open-weight models and retrieval only; abstract only.
- Contradicted by: none found.

### F27 — Near-miss passages hurt more than unrelated ones

- Claim: With a strong retriever, adding retrieved passages first helped and then hurt, because topically close but non-answering passages ("hard negatives") misled the model more than weakly related ones.
- Source: Jin, Yoon, Han et al., "Long-Context LLMs Meet RAG: Overcoming Challenges for Long Inputs in RAG", arXiv 2410.05983, 2024, https://arxiv.org/abs/2410.05983 — Abstract; §1; §3.1 Figure 1; §3.3.
- Quote: "However, our empirical findings demonstrate that for many long-context LLMs, the quality of generated output initially improves first, but then subsequently declines as the number of retrieved passages increases." "Using stronger retrievers is also not a mitigation mechanism – indeed the performance degradation can even be more severe with them."
- Kind: controlled experiment.
- Numbers: Natural Questions; BM25 (Recall@40 0.73) and e5 (Recall@40 0.90); four long-context LLMs including Gemma-2-9B-Chat and Mistral-Nemo-12B-Instruct. The inverted-U appears with e5; BM25 shows steadier gains.
- Strength: moderate — clear pattern on open QA; not coding.
- Contradicted by: none found.

### F28 — Retrieval into a short window matches a long window, and more chunks stop helping

- Claim: A 4k-context model with retrieval matched a 16k-context model on long-context tasks, and raising retrieved chunks from 5–10 to 20 did not help and sometimes hurt.
- Source: Xu, Ping, Wu, McAfee et al., "Retrieval meets Long Context Large Language Models", ICLR 2024, arXiv 2310.03025, https://arxiv.org/abs/2310.03025 — Abstract; §1; §4.4 "Increasing the number of retrieved chunks"; Table 5.
- Quote: "Even if 20 chunks can still fit into the 16K and 32K context window (as shown in Figure 2), adding more chunks up to 20 is not helpful and will sometime hurt the performance."
- Kind: controlled experiment.
- Numbers: Llama2-70B and a 43B GPT; average score 29.32 (4k + retrieval) versus 29.45 (16k); Llama2-70B-32k 40.9 without retrieval, 43.6 with.
- Strength: moderate — two 2023 models on nine QA and summarization tasks.
- Contradicted by: none found.

### F29 — Searching a large tool library on demand raised selection accuracy and cut context

- Claim: Anthropic reports that loading tools on demand through a search tool, instead of all definitions up front, cut context by 85% and raised accuracy on MCP evaluations with large tool libraries.
- Source: Anthropic Engineering, "Introducing advanced tool use on the Claude Developer Platform", 2025-11-24, https://www.anthropic.com/engineering/advanced-tool-use — section on the Tool Search Tool.
- Quote: "This represents an 85% reduction in token usage while maintaining access to your full tool library. Internal testing showed significant accuracy improvements on MCP evaluations when working with large tool libraries."
- Kind: industrial measurement (internal, undisclosed evaluation).
- Numbers: ~77K tokens (50+ MCP tools up front) → ~8.7K tokens; Opus 4 49% → 74%; Opus 4.5 79.5% → 88.1%. The page also names wrong tool selection among similar names as the most common failure.
- Strength: weak-to-moderate — vendor's own evaluation, method and sample size not published.
- Contradicted by: F5 (agent-driven retrieval lowered resolution below no context).

### F30 — Retrieving the relevant tools tripled selection accuracy against listing all of them

- Claim: Passing only retrieved tool descriptions, instead of all of them, more than tripled tool-selection accuracy and halved prompt tokens.
- Source: Gan, Sun, "RAG-MCP: Mitigating Prompt Bloat in LLM Tool Selection via Retrieval-Augmented Generation", arXiv 2505.03275, 2025, https://arxiv.org/abs/2505.03275 — Abstract; §3.1; §4 Table 1.
- Quote: "Experiments, including an MCP stress test, demonstrate RAG-MCP significantly cuts prompt tokens (e.g., by over 50%) and more than triples tool selection accuracy (43.13% vs 13.62% baseline) on benchmark tasks."
- Kind: controlled experiment.
- Numbers: accuracy 43.13% versus 13.62% (all tools) and 18.20% (keyword match); prompt tokens 1,084 versus 2,133.84; stress test with 1 to 11,100 candidate servers.
- Strength: weak — short paper, the evaluated model is not clearly stated in the parts I read, no intervals.
- Contradicted by: none found.

### F31 — Vendor guidance: the smallest high-signal context, retrieved up front or just in time

- Claim: Anthropic advises finding the smallest set of high-signal tokens, warns against listing every rule in a prompt, and describes a hybrid of up-front retrieval for speed and just-in-time exploration, noting that exploration is slower.
- Source: Anthropic Engineering, "Effective context engineering for AI agents", 2025-09-29, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents — "Why context engineering is important…", "The anatomy of effective context", "Context retrieval and agentic search", "Sub-agent architectures".
- Quote: "Given that LLMs are constrained by a finite attention budget, good context engineering means finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome." "Of course, there's a trade-off: runtime exploration is slower than retrieving pre-computed data."
- Kind: vendor documentation (practitioner guidance).
- Numbers: none; sub-agents are described as returning summaries of often 1,000–2,000 tokens. The page also says teams "stuff a laundry list of edge cases into a prompt" and "We do not recommend this."
- Strength: weak — guidance without published measurements.
- Contradicted by: F38 (more tokens explained more performance in Anthropic's research system).

### F32 — Vendor design: names and descriptions up front, bodies on demand, or preloaded into a subagent

- Claim: Claude's skill system loads only names and descriptions at start and the body when relevant, and a Claude Code subagent can instead receive full skill bodies at startup so that it does not discover them during execution.
- Source: Anthropic Engineering, "Equipping agents for the real world with Agent Skills", 2025-10-16, https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills — progressive disclosure section; Claude Code documentation, "Create custom subagents", https://code.claude.com/docs/en/sub-agents — "Preload skills into subagents"; "Skills", https://code.claude.com/docs/en/skills — skill listing and context table.
- Quote: "This metadata is the first level of progressive disclosure: it provides just enough information for Claude to know when each skill should be used without loading all of it into context." "This gives the subagent domain knowledge without requiring it to discover and load skills during execution."
- Kind: vendor documentation.
- Numbers: description plus `when_to_use` truncated at 1,536 characters in the skill listing; up to the first 32 skills preloaded into a subagent.
- Strength: weak — design documentation, no measurements.
- Contradicted by: F6 (selection on name and description alone lost 37–44 pp of routing accuracy).

### F33 — Vendor guidance: long instruction files reduce adherence, and a fresh subagent pays to gather context

- Claim: Claude Code documentation states that longer CLAUDE.md files reduce adherence and that a fresh subagent can be slower because it must first gather context the parent already had.
- Source: Claude Code documentation, "How Claude remembers your project", https://code.claude.com/docs/en/memory — "Size" guidance; "Best practices for Claude Code", https://code.claude.com/docs/en/best-practices — subagent cost paragraph and "What you can stop doing" table.
- Quote: "Longer files consume more context and reduce adherence." "Sometimes it’s time as well: a fresh subagent first has to gather context your conversation already had, so it can end up slower than doing the task where you are."
- Kind: vendor documentation.
- Numbers: target under 200 lines per CLAUDE.md; the best-practices table adds that a focused context "gets you better answers and costs less".
- Strength: weak — no measurement published with the guidance.
- Contradicted by: none found.

### F34 — Vendor guidance on placement: long material first, the query last

- Claim: Anthropic and OpenAI both report that the position of instructions relative to long material matters, Anthropic putting long documents above the query and OpenAI putting instructions at both ends.
- Source: Claude Platform documentation, "Prompting best practices", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices — "Long context prompting"; OpenAI Cookbook, "GPT-4.1 Prompting Guide", https://cookbook.openai.com/examples/gpt4-1_prompting_guide — "2. Long context".
- Quote: "Queries at the end can improve response quality by up to 30 percent in tests, especially with complex, multidocument inputs." "If you have long context in your prompt, ideally place your instructions at both the beginning and end of the provided context, as we found this to perform better than only above or below."
- Kind: vendor documentation.
- Numbers: Anthropic applies the advice to inputs of 20k+ tokens; "up to 30 percent" without a stated test set. OpenAI adds that "long context performance can degrade as more items are required to be retrieved".
- Strength: weak — vendor claims without published methods.
- Contradicted by: none found.

### F35 — Vendor guidance: stop gathering context once the edit can be named

- Claim: OpenAI's GPT-5 guide recommends explicit context-gathering criteria with early-stop conditions and optional tool-call budgets to cut exploration and latency.
- Source: OpenAI Cookbook, "GPT-5 prompting guide", https://cookbook.openai.com/examples/gpt-5/gpt-5_prompting_guide — "Controlling agentic eagerness", "Prompting for less eagerness".
- Quote: "Goal: Get enough context fast. Parallelize discovery and stop as soon as you can act."
- Kind: vendor documentation.
- Numbers: none; the example early-stop criteria are "You can name exact content to change" and "Top hits converge (~70%) on one area/path", and the strict variant allows "an absolute maximum of 2 tool calls".
- Strength: weak — guidance without measurement.
- Contradicted by: none found.

### F36 — Practitioner guidance: a ranked repository map of about 1k tokens, and few files in the chat

- Claim: Aider sends a graph-ranked map of the most referenced identifiers within a default 1k-token budget and advises adding only the files to be edited because irrelevant code distracts the model.
- Source: Aider documentation, "Repository map", https://aider.chat/docs/repomap.html — "Optimizing the map"; "Tips", https://aider.chat/docs/usage/tips.html — "Don't add lots of files to the chat".
- Quote: "Too much irrelevant code will distract and confuse the LLM."
- Kind: practitioner guidance.
- Numbers: `--map-tokens` default 1k tokens, expanded when no files are in the chat.
- Strength: weak — no measurement published on these pages.
- Contradicted by: none found.

### F37 — Practitioner guidance: a stable prefix keeps the cache, and cached input is ten times cheaper

- Claim: Manus reports a 100:1 input-to-output ratio and treats the KV-cache hit rate as the main cost and latency metric, keeping the prompt prefix stable and the context append-only.
- Source: Ji, "Context Engineering for AI Agents: Lessons from Building Manus", Manus blog, 2025-07-18, https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus — "Design Around the KV-Cache".
- Quote: "If I had to choose just one metric, I'd argue that the KV-cache hit rate is the single most important metric for a production-stage AI agent."
- Kind: practitioner guidance.
- Numbers: Claude Sonnet cached input $0.30/MTok versus uncached $3/MTok; input-to-output ratio about 100:1.
- Strength: weak — one company's experience; the price ratio agrees with the 0.1× cache-read rate in F12.
- Contradicted by: none found.

### F38 — Contradicting: in Anthropic's research system, spending more tokens explained most of the performance

- Claim: On BrowseComp, token usage explained 80% of performance variance and a multi-agent system beat a single agent by 90.2%, though Anthropic notes that most coding tasks parallelize less well.
- Source: Anthropic Engineering, "How we built our multi-agent research system", 2025-06-13, https://www.anthropic.com/engineering/multi-agent-research-system — opening sections.
- Quote: "We found that token usage by itself explains 80% of the variance, with the number of tool calls and the model choice as the two other explanatory factors." "For instance, most coding tasks involve fewer truly parallelizable tasks than research, and LLM agents are not yet great at coordinating and delegating to other agents in real time."
- Kind: industrial measurement.
- Numbers: Opus 4 lead with Sonnet 4 subagents +90.2% over single-agent Opus 4 on an internal research eval; agents use about 4× the tokens of chat, multi-agent systems about 15×.
- Strength: weak-to-moderate — internal evaluation; breadth-first search spread across separate context windows, not one context filled with rules.
- Contradicted by: F11 (within a task, costlier runs were not more accurate).

### F39 — Contradicting: comprehensive, accumulating playbooks outperformed concise optimized prompts

- Claim: ACE argues that agent contexts should be detailed, accumulating playbooks rather than concise summaries, and reports gains over prompt optimizers.
- Source: Zhang, Hu, Upasani, Ma et al., "Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models", arXiv 2510.04618, 2025, https://arxiv.org/abs/2510.04618 — Abstract; §1.
- Quote: "We argue that contexts should function not as concise summaries, but as comprehensive, structured playbooks that are detailed, inclusive, and rich with domain insights."
- Kind: controlled experiment (method comparison).
- Numbers: +10.6% on agent benchmarks (AppWorld), +8.6% on finance, against other adaptation methods.
- Strength: weak for this question — the comparison is between adaptation methods, not between short and long versions of the same content.
- Contradicted by: F4 (comprehensive Skills +0.7 pp against compact +19.0 pp).

### F40 — The developer agent's current card lists are in the range where adherence falls

- Claim: The listing the developer agent reads before opening cards holds hundreds of card titles, tens of thousands of tokens, before any full card is read.
- Source: this repository, `plugins/code-quality/agents/software-developer.md` (design step 2, implementation step 3) and `plugins/code-quality/skills/software-craft/scripts/craft-cards.py`, run on 2026-12-11 with the universal and Java card directories.
- Quote: "Read the titles, open the cards whose titles apply to the change, and design to them: a card's Thesis is the rule, its Limits say where the rule does not reach, its Validator is the question the brief's `## Design` section answers."
- Kind: industrial measurement (this repository).
- Numbers: `--step design`: 269 lines, 8,506 words, 72,407 bytes (≈18k tokens at 4 bytes per token, an estimate). `--step implement`: 594 lines, 18,470 words, 156,901 bytes (≈39k tokens). One full card (API-01): 1,492 words. Card directories hold 539 (universal), 231 (Java) and 178 (Python) files.
- Strength: exact counts; it measures size, not the outcome.
- Contradicted by: none found.

## Candidate rules

1. The dispatching skill selects the cards for a dispatch with a script over the task text, the brief and the write zone's paths and languages, and passes each selected card's id, title, Thesis and Limits in the dispatch prompt, so the developer transcript contains no `craft-cards.py` listing call (rests on F1, F5, F10, F11, F12, F24, F40).
2. A dispatch prompt carries at most 20 cards per step, ranked by the script, and states how many matched cards it cut; 20 is a starting value to be tested on the project's own runs, since no source fixes a threshold for programming rules (rests on F4, F18, F19, F28).
3. A card enters the dispatch prompt without its Rationale, Example and Validator, and the developer opens a card file only for a card it applies to a named edit, listing those card ids in its report (rests on F4, F9, F31, F32).
4. No card Example with concrete paths, names or values is placed in a dispatch prompt, because a concrete template anchors the agent against the task's explicit instructions (rests on F3).
5. The matching script drops a card whose `applies_to`, `step` or Limits exclude the change's language, step or scope, so near-miss cards stay out of the dispatch prompt (rests on F3, F24, F27).
6. The matching script matches on each card's Thesis and `triggers`, not its title alone, and is adopted only after a labelled set of past tasks records its recall of the applicable cards beside the script (rests on F5, F6, F27).
7. The implementation dispatch receives the card ids and theses the confirmed brief names and does not re-list or re-select cards (rests on F5, F11, F33).
8. The dispatch prompt names the write-zone files and their neighbours by path and carries no repository overview (rests on F1, F9, F31).
9. The developer reads a long file by symbol search and bounded windows rather than whole, and does not re-read a file unchanged since its last read (rests on F8, F10, F11).
10. In the dispatch prompt the card block precedes the task statement and the brief, and the instructions for the current step end the prompt (rests on F21, F34, F18).
11. The developer prompt states a stop criterion for gathering context — stop once each edit location and the cards it applies are named — and lets the developer open a card outside the supplied set only by id after naming the code situation that needs it (rests on F11, F31, F35).
12. A context-reduction measure — a smaller card form, a card cap, an output-trimming hook — is adopted only after paired runs on the same tasks show success unchanged and billed cost, not token count, lower (rests on F1, F2, F12).

## Not opened

- Harada et al., "Curse of Instructions: Large Language Models Cannot Follow Multiple Instructions at Once", OpenReview `R6q67CDBCH` (https://openreview.net/pdf?id=R6q67CDBCH): the PDF link returned an HTML page instead of the paper. I used the authors' follow-up (F19) instead.
- Chroma "Context Rot" per-model scores (F24): the report gives them only in charts, which I did not read off.
