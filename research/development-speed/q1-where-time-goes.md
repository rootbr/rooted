# Q1. Where a coding agent's wall time and tokens go, and which reductions keep its task success

## Answer

When tools run fast, a coding agent's wall time is its decode time — the output tokens it generates, thinking included — while its token count and dollar cost are dominated by re-sent, mostly cached input (F1, F3).
On SWE-bench Pro and Terminal-Bench, LLM inference took about 82% of agent time and decode took 91–98.6% of LLM time (F1), the profile of the developer agent's runs with under 10 s of tools; tool execution dominates only in human-driven sessions with slow tools (F2).
Spending more does not buy success: across eight models on 500 SWE-bench Verified tasks, accuracy peaked at intermediate cost, failed tasks used more tokens, and expensive runs re-viewed and re-edited the same file (F4); resolved SWE-agent runs ended sooner and cheaper (F10), failed SWE-Effi runs used about four times the tokens and time of resolved ones (F11), and repeated identical actions cluster in failed trajectories (F12).
Overthinking — reasoning in place of acting on the environment — correlates with lower resolution on SWE-bench Verified (F6), and higher reasoning effort overspends 2.5–5.3× on tasks every effort level solves while losing some tasks a lower level solved (F7).
Effort is still a measured trade-off rather than a free cut: o1 at high effort resolved 29.1% against 21.0% at low effort (F6).
The reductions that kept resolution in controlled comparisons are a lower effort level validated on the task set (vendor-reported, F8, F9), escalating effort only after a verified failure (F7), selecting the least-overthinking run (F6), and trimming stale context (F20, F21), the last of which lowers input cost rather than decode-bound wall time.
Four interventions lost quality or did not save: a hard token cap (−20.0 points resolution, F13), "hurry up" instructions on hard tasks (up to 30% accuracy loss, F14), learned stop-and-restart policies (F18), and removing context under prompt caching (+38–116% cost and extra steps, F22).
Same-task runs differ about twofold in tokens (F5), so a rule change needs repeated runs on several tasks before its saving can be told from noise.
No source measures a split into a design dispatch and an implementation dispatch, so the transfer to the developer agent's design dispatch rests on mechanism: those tokens are decode, and decode is the time.

## Findings

### F1. In coding-agent runs with cached context, decode dominates LLM time and LLM time dominates the run

**Claim:** On SWE-bench Pro and Terminal-Bench, tools took under a fifth of end-to-end time and decode took 91–98.6% of LLM time, so wall time follows output tokens.

**Source:** Yichao Yuan, Ankita Nayak, Souvik Kundu, Nishil Talati, "Agentic AI Workload Characteristics", IISWC 2026, arXiv:2605.26297v2 (21 Sep 2026), https://arxiv.org/html/2605.26297v2 — §V, Figs. 7 and 9; §IV, Fig. 5.

**Quote:** "SWE-bench Pro and Terminal Bench also incur non-trivial tool costs, reaching 17.7% and 17.6%, respectively." … "decode accounts for 91.0–98.6% of LLM time, while prefill contributes only 1.4–9.0%."

**Kind:** observational study (workload measurement).

**Numbers:** Qwen3.6-27B and Gemma4-31B, thinking and non-thinking modes, served locally; SWE-bench Pro, Terminal-Bench 2.0, GAIA, DABstep, ADE-Bench. Tool share of time 17.7% (SWE-bench Pro) and 17.6% (Terminal-Bench); the remaining ~82% is LLM time (my subtraction). Prefix-cache hit ratios 84.6–99.5%. Thinking took 45.8–67.6% of Gemma's output and 29.0–40.7% of Qwen's output across workloads. Qwen Instant averaged 62.4 turns on SWE-bench Pro.

**Strength:** moderate — direct timing on standard coding benchmarks, but two open models on the authors' own serving hardware; decode speed differs on a hosted API.

**Contradicted by:** F2 (tool execution dominates human-driven sessions); SWE-Effi (F11) reports that OpenHands and Agentless spent most of their runtime on CPU tasks such as running tests.

### F2. In human-driven production sessions, tool execution outweighs decode and parallel tool calls are rare

**Claim:** Across 12,000 production coding-agent sessions, tool execution took more wall time than decode or prefill, most requests issued a single tool call, and outputs averaged about 200 tokens per request.

**Source:** William Nixon, Muxin Tian, Yunjia Zheng, Haryadi S. Gunawi, Juncheng Yang, "A Large-Scale Characterization of Human-Driven Agentic Workloads", arXiv:2612.11778v1 (20 Nov 2026), https://arxiv.org/html/2612.11778 — abstract; §4.2 Fig. 2c; §4.3 Fig. 4c–d; §5.2 Table 6a; §7 Fig. 13.

**Quote:** "Active session latency is dominated by tool execution, yet tool parallelism remains uncommon."

**Kind:** industrial measurement.

**Numbers:** 3.7 months of FreeInference traffic, 209B input tokens, 12K sessions, 13 harnesses. Share of session wall time including user idle: tool execution 21.7%, decode 18.1%, prefill 9.9%, idle 50.3%. Doubling tool, decode or prefill throughput speeds sessions up 1.38×, 1.16× and 1.09×. Median request: about 129K input tokens, about 500 of them uncached, and about 200 output tokens. 84.5% of requests issue one tool call. Median SWE-Bench replay turn 188 s against 61 s for a human-driven turn.

**Strength:** strong for production sessions with short outputs; it does not cover a dispatch that generates tens of thousands of reasoning tokens.

**Contradicted by:** F1 for benchmark-style runs with fast tools; the developer agent's runs, whose tools run fast, fall on F1's side.

### F3. Input tokens, mostly cache reads, dominate an agent's token volume and cost

**Claim:** In OpenHands runs on SWE-bench Verified, accumulated input — not output — dominates total tokens and dollar cost, even with caching.

**Source:** Longju Bai, Zhemin Huang, Huimin Zeng, Xingyao Wang, Jiao Sun, Kai-Wei Chang, Rada Mihalcea, Erik Brynjolfsson, Alex Pentland, Jiaxin Pei, "How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks", arXiv:2604.22750v2 (29 Apr 2026; v4 of 10 Dec 2026 read as abstract only), https://arxiv.org/html/2604.22750v2 — §1, §3, §5.2 Fig. 8.

**Quote:** "Strikingly, input tokens, not output tokens, dominate the overall cost in agentic coding, even when token caching is enabled" … "output tokens are individually priced roughly 80× higher than cache reads"

**Kind:** observational study.

**Numbers:** eight models (Claude Sonnet 3.7, 4 and 4.5, GPT-5, GPT-5.2, Qwen3-Coder-480B, Kimi-K2, Gemini-3-Pro), 500 SWE-bench Verified tasks, four runs each. Agentic coding used about 1000× (abstract) or 3500× (§3) the tokens of single-round reasoning. In AgentDiet's runs (F20, Table 4), output tokens were 0.6–1.2% of input tokens.

**Strength:** strong for cost; it says nothing about wall time, which F1 ties to output.

**Contradicted by:** none found on cost.

### F4. More tokens do not buy success: accuracy peaks at intermediate cost and costly runs repeat work on the same file

**Claim:** Across models, accuracy saturates above intermediate cost, tasks every model fails consume more tokens than tasks every model solves, and high-cost runs re-view and re-edit the same file.

**Source:** Bai et al., arXiv:2604.22750v2 (as F3) — abstract; §3 Figs. 2b and 4; §4 Fig. 6b; §5.2 Table 1.

**Quote:** "high-cost runs are associated with repeated view and edits for the same file" … "models generally consume more tokens on the shared failure subset than on the shared success subset"

**Kind:** observational study.

**Numbers:** 230 shared-success and 100 shared-failure tasks. The failure-subset increase is under 0.5M tokens for GPT-5 and GPT-5.2 and about 2M for Kimi-K2. About 50% of actions are repeated actions on the same file for Qwen3-Coder-480B, Claude Sonnet 4 and Kimi-K2. Share of rounds for Sonnet 4.5 (§5.2 Table 1): setup 9.98%, explore 30.37%, fix 33.53%, validate 16.59%, closeout 9.53%.

**Strength:** strong as a correlation (large, repeated runs); it does not show that cutting the repeats keeps success.

**Contradicted by:** F12 (successful OpenHands trajectories consumed more input tokens than failed ones); F28 (in Anthropic's research agent, token usage explained 80% of BrowseComp variance).

### F5. Runs of the same task differ about twofold in tokens

**Claim:** Token use on one task varies so much between runs that a single run cannot measure a saving.

**Source:** Bai et al., arXiv:2604.22750v2 (as F3) — abstract; §3, Fig. 2b caption. v4 abstract (10 Dec 2026).

**Quote:** "In general, the most expensive runs double the token and monetary cost of the least expensive runs" … "runs on the same task can differ by up to 30x in total tokens"

**Kind:** observational study.

**Numbers:** four runs per task, 500 tasks, eight models; the most expensive run averages about 2× the cheapest, with a maximum of 30×. The most expensive problem costs about 7M tokens more than the cheapest on average. The v4 abstract adds that similarly accurate models differ up to about 3× in consumption.

**Strength:** strong.

**Contradicted by:** none found.

### F6. Overthinking — internal reasoning in place of environment interaction — correlates with lower resolution, and choosing the least-overthinking run cut cost by 43%

**Claim:** On SWE-bench Verified, trajectories with higher overthinking scores resolved fewer issues, reasoning models overthought more, and picking the lowest-overthinking of two or three low-effort o1 runs matched or beat one high-effort run at lower cost.

**Source:** Alejandro Cuadron, Dacheng Li, Wenjie Ma, Xingyao Wang, and twelve others including Ion Stoica, Graham Neubig and Joseph E. Gonzalez, "The Danger of Overthinking: Examining the Reasoning-Action Dilemma in Agentic Tasks", arXiv:2502.08235v1 (12 Feb 2025), https://arxiv.org/html/2502.08235 — abstract; §3.2–3.3; §5.1–5.6; §6.1; Tables 1, 2, 4.

**Quote:** "higher overthinking scores correlate with decreased performance" … "can improve model performance by almost 30% while reducing computational costs by 43%"

**Kind:** observational study, with a small selection intervention.

**Numbers:** OpenHands CodeAct scaffold, 19 models, 4018 trajectories (3,908 in §5 and the conclusion). Regression of resolution on overthinking score: β = −7.894, R² = 0.892 for reasoning models; β = −15.938, R² = 0.839 for non-reasoning models. Mean overthinking score 3.505 (reasoning) against 2.228 (non-reasoning). o1 high effort resolved 29.1% at $1,400 and o1 low effort 21.0% at $400. Lowest-overthinking@2 of low-effort runs reached 27.3% at $800, 43% below high effort; @3 reached 30.3%. Native function calling raised o1 (high) from 29.1% to 47.7% and lowered its mean overthinking score from 2.43 to 1.05. Three patterns: analysis paralysis ("spends excessive time planning future steps while making minimal environmental progress"), rogue actions, premature disengagement.

**Strength:** moderate — many trajectories, but the score comes from a Claude Sonnet 3.5 judge checked against four annotators on 20 traces without an agreement statistic, and the paper's own counts and percentages disagree in places.

**Contradicted by:** the same paper's o1 figures show high effort resolving 8.1 points more than low effort, so less reasoning alone did not keep quality; F7 and F8.

### F7. Higher reasoning effort overspends on easy tasks and loses some tasks lower effort solved; escalating after a verified failure matches top effort at lower cost

**Claim:** Across proprietary and open models on agentic benchmarks, raising effort raised aggregate accuracy only sometimes, cost 2.5–5.3× more on tasks every level solved, lengthened trajectories through extra self-verification, and was matched by starting low and escalating after a verified failure.

**Source:** Kaiser Sun, Yongchan Kwon, Zain Hasan, Shang Zhu, Kaitlyn Zhou, Federico Bianchi, "What Effort Level Should I Choose? On the Economics of Reasoning Effort in LLM Agents", arXiv:2610.34491v1 (25 Oct 2026), https://arxiv.org/html/2610.34491v1 — abstract; §3.1–3.4; Table 4; Appendices F, J.

**Quote:** "First, we find that although higher effort can raise accuracy in aggregate, it frequently fails on tasks that lower effort solved." … "A simple alternative, starting at the lowest effort and escalating only after a verified failure, matches or improves on fixed top effort across all models and benchmarks at lower cost for most proprietary models."

**Kind:** controlled experiment.

**Numbers:** AIME 2026 (30), GPQA Diamond (198), Terminal-Bench 2.1 (89), SWE-Bench Pro pilot (44, original and corrected environments). Terminal-Bench solve rates, low → high → xhigh: GPT-5.6-sol 76.4 → 85.4 → 82.0; Claude Sonnet 5 57.3 → 70.8 → 75.3 (75.3 with no reasoning); GPT-5.6-terra 65.2 → 74.2 → 74.2. GPT-5.6-sol high → xhigh on Terminal-Bench: 8 tasks lost, 5 gained. Cost on always-solved tasks, low → xhigh: Terminal-Bench 2.51× (GPT-5.6-sol) and 3.04× (Sonnet 5); SWE-Bench Pro $0.27 → $1.24 (4.54×) for GPT-5.6-sol. The highest level cost up to 42× the lowest on easy tasks. Laddering saved a median 15.5% of API cost against top effort on corrected SWE-Bench Pro, 25.3% on AIME and 41.5% on GPQA. Disabling reasoning did not reliably cut cost: GPT-5.6-luna with no reasoning cost 4.58× low effort on always-solved tasks, because trajectories lengthened. Modelled waiting time was 58–98% of combined cost in agentic comparisons; no wall time was measured.

**Strength:** moderate — counterfactual design across many models, but the SWE-Bench Pro arm has 44 instances, and laddering needs a reliable external correctness check.

**Contradicted by:** F6's o1 numbers, where high effort resolved more than low; F8, where Anthropic recommends `xhigh` as the starting point for coding on Claude Opus 4.7 and 4.8.

### F8. Anthropic documents effort as the control over all output tokens and tool calls, and reports that Opus 5.5 at medium matches Opus 5 at high on coding with fewer steps and tokens

**Claim:** Effort governs thinking, text and tool calls together; on Opus 5.5 the default `medium` is reported to match the previous model's `high` on agentic coding, while visible reply length follows the prompt rather than effort.

**Source:** Anthropic, "Effort", Claude API documentation, as served December 2026, https://platform.claude.com/docs/en/build-with-claude/effort — How effort works; Recommended effort levels; Effort with tool use. Anthropic, "Prompting Claude Opus 5.5", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 — Capabilities relevant to prompting; Calibrate effort.

**Quote:** "Because effort applies to every output token, it works with or without thinking. Lower effort also means fewer and terser tool calls." … "In Anthropic’s testing, at its default `medium` effort the model matched or beat Claude Opus 5 at `high` effort on such tasks, in fewer steps and with fewer tokens."

**Kind:** vendor documentation.

**Numbers:** no figures. Further statements: on several coding evaluations Opus 5.5 at `low` "comes close to it at much lower cost"; at a given level Opus 5.5 "tends to think more per turn than Claude Opus 5, especially at `xhigh` and `max`"; "Lowering effort reduces thinking, and with it cost and latency, more reliably than prompt instructions do." On Fable 5.2: "Effort barely changes how long the model’s replies are, so use your prompt to change reply length and tone." On Opus 5: "changing effort does not reliably shorten responses". Opus 5.5 generates output tokens more than 30% faster than Opus 5. Lower effort "Combine[s] multiple operations into fewer tool calls"; higher effort may "Explain the plan before taking action" and "Provide detailed summaries of changes".

**Strength:** weak as evidence — internal testing without published numbers or intervals; strong as a description of what the control does.

**Contradicted by:** the same page advises Opus 4.7 and 4.8 users to "Start with `xhigh` for coding and agentic use cases", which shows that the right level depends on the model; F6's o1 figures.

### F9. Vendors report equal SWE-bench scores at a fraction of the output tokens through model and effort choice

**Claim:** Vendor announcements report that a newer model at lower effort matched an older model's best coding score with 22–76% fewer output tokens.

**Source:** Anthropic, "Introducing Claude Opus 4.5", 24 Nov 2025, https://www.anthropic.com/news/claude-opus-4-5 — "New on the Claude Developer Platform". OpenAI, "Introducing GPT-5 for developers", 7 Aug 2025, https://openai.com/index/introducing-gpt-5-for-developers/ — Coding. OpenAI, "Introducing upgrades to Codex", 15 Sep 2025, https://openai.com/index/introducing-upgrades-to-codex/ — GPT-5-Codex.

**Quote:** "Set to a medium effort level, Opus 4.5 matches Sonnet 4.5’s best score on SWE-bench Verified" … "relative to o3 at high reasoning effort, GPT‑5 uses 22% fewer output tokens and 45% fewer tool calls"

**Kind:** vendor documentation.

**Numbers:** Opus 4.5 at medium effort: Sonnet 4.5's best SWE-bench Verified score with 76% fewer output tokens; at highest effort +4.3 points with 48% fewer tokens. GPT-5 against o3 (high): 22% fewer output tokens, 45% fewer tool calls. GPT-5-Codex against GPT-5 on employee traffic: 93.7% fewer tokens on the lowest-decile turns, twice as long reasoning, editing and testing on the top decile.

**Strength:** weak — self-reported, no task counts or intervals, and comparisons across models rather than across effort levels of one model.

**Contradicted by:** none found.

### F10. SWE-agent succeeds quickly and fails slowly, and each failed edit lowers the odds of recovery

**Claim:** Resolved SWE-agent runs used fewer steps and less money than unresolved ones, and the chance that an edit eventually succeeds fell from 90.5% to 57.2% after one failed edit.

**Source:** John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, Ofir Press, "SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering", arXiv:2405.15793v3 (11 Nov 2024), https://arxiv.org/html/2405.15793 — §5.2 "Agents succeed quickly and fail slowly", "Editing remains challenging for agents"; Table 1. Only the first half of the HTML was read.

**Quote:** "successful runs complete earlier and at a cheaper cost than unsuccessful ones." … "the odds of recovery decrease as the agent accumulates more failed edits."

**Kind:** observational study (trajectory analysis inside a benchmark experiment).

**Numbers:** GPT-4 Turbo on SWE-bench. Resolved: median $1.21 and 12 steps; unresolved: mean $2.52 and 21 steps (the paper compares a median with a mean). Budget $4 per instance; 93.0% of resolved instances submitted before exhausting it, against 69.0% of all instances. 185 of 294 trajectories (51.7%) had at least one failed edit; cascading failed edits caused 23.4% of failures.

**Strength:** moderate — one model of 2024 and one scaffold.

**Contradicted by:** none found on direction; F12 finds the length gap weaker for OpenHands.

### F11. Failed attempts cost about four times the tokens and time of resolved ones, through a "token snowball"

**Claim:** Under resource-aware metrics, unresolved runs consumed several times the tokens and wall time of resolved ones, and scaffold–model fit changed effectiveness several-fold.

**Source:** Zhiyu Fan, Kirill Vasilevski, Dayi Lin, Boyuan Chen, Yihao Chen, Zhiqing Zhong, Jie M. Zhang, Pinjia He, Ahmed E. Hassan, "SWE-Effi: Re-Evaluating Software AI Agent System Effectiveness Under Resource Constraints", arXiv:2509.09853v2 (18 Sep 2025), https://arxiv.org/html/2509.09853v2 — §5.1, §5.3–5.4, Tables 1–3, Figs. 1–3, §7.2.

**Quote:** "a failed attempt consumes over 8.8 million tokens and 658 seconds," … "a successful one requires just 1.8 million tokens and 167.2 seconds."

**Kind:** observational study.

**Numbers:** 50 stratified SWE-bench Verified issues; AutoCodeRover, OpenHands, SWE-Agent, Agentless, Agentless-Mini with GPT-4o-mini, Llama-3.3-70B, Qwen3-32B. SWE-Agent with GPT-4o-mini: 8,867k against 1,865k tokens (4.8×) and 658.0 against 167.2 s total (3.9×); this row's inference-time column runs the other way (51.1 s failed against 107.3 s resolved). Resolve rates with Qwen3-32B: Agentless 48%, AutoCodeRover 38% (14.7 calls, 55.5K input tokens), OpenHands 34%, SWE-Agent 28% (35.5 calls, ~440K input tokens). Agentless spent 209.4 s on inference and 727.9 s of CPU time. The authors propose stopping a task "if the token snowball grows to an unacceptable level" but test no threshold.

**Strength:** weak-to-moderate — 50 tasks, small models, one internal inconsistency in Table 3.

**Contradicted by:** F18 on whether stopping early pays.

### F12. Failed trajectories are longer and repeat consecutive identical actions more often

**Claim:** In RepairAgent, OpenHands and AutoCodeRover, consecutive repeated actions were several times more frequent in failed trajectories, and RepairAgent's failed runs were nearly twice as long.

**Source:** Islem Bouzenia, Michael Pradel, "Understanding Software Engineering Agents: A Study of Thought-Action-Result Trajectories", arXiv:2506.18824v2 (8 Oct 2025), https://arxiv.org/html/2506.18824 — §III-A, §III-B3, §III-C3, Table II.

**Quote:** "For RepairAgent, unsuccessful cases have longer trajectories (mean 40) than successful ones (mean 22)" … "consecutive action repetition, particularly in RepairAgent and AutoCodeRover, strongly correlate with failing trajectories"

**Kind:** observational study.

**Numbers:** 120 sampled trajectories (40 per agent), 2,822 iterations; Defects4J for RepairAgent, SWE-bench Lite for the other two. Consecutive identical actions, successful against failed: RepairAgent 6.1% against 13.6%, OpenHands 0.5% against 3.8%, AutoCodeRover 0.0% against 8.8%. Mean tokens per run: RepairAgent 220K, OpenHands about 1.2M, AutoCodeRover 23K. Action mix: generate fix 23%, run tests 19%, search 15%, explore 14%.

**Strength:** moderate-to-weak — small sample, correlational.

**Contradicted by:** the same paper: "Successful trajectories consume more input tokens than unsuccessful ones" for OpenHands, whose length gap is "a bit less pronounced".

### F13. An enforced token cap cut resolution by 20 points, and announcing the budget helped no more than a placebo sentence

**Claim:** In a pre-registered placebo-controlled experiment, enforcing a calibrated token cap on a repair agent cut tokens per resolved task about twelvefold and resolution by 20.0 points, and disclosing the budget did not beat an unrelated sentence.

**Source:** Iftesam Nabi, Jarif Ul Alam, Sunzid Hassan, Sabbir Alom Shuvo, Md Faiaz Al Islam, Yead Rahman, Mehrab Hosain, "Does Your Agent Need to Know Its Budget? A Placebo-Controlled Experiment on LLM Coding Agents", arXiv:2611.21614v1 (8 Aug 2026), https://arxiv.org/html/2611.21614 — abstract; §4–§6, §8; Tables 1 and 3.

**Quote:** "budget governance is enforcement design"

**Kind:** controlled experiment.

**Numbers:** 5,835 runs; qwen3-coder-30B (Q4) and qwen3-4B on CPU via Ollama; QuixBugs (29 programs) and HumanEvalFix Python (164 tasks). HumanEvalFix at the medium cap (1,532 tokens): uncapped 73.5%, info-only 76.5%, silent enforcement 53.5%, placebo sentence 60.7%, announced budget 57.9%. Tokens per resolved task: 13,720 uncapped against 992–1,179 capped. Announcement against placebo: −2.8 points (95% CI −6.2 to +0.7) at the medium cap, −4.2 (−8.1 to −0.2) at the tight cap. Placebo against silent enforcement: +7.2 points (+4.0 to +10.5). Budget exhaustion ended 214–253 of 544 capped runs. qwen3-4B: 11.1% uncapped, 0% under every cap.

**Strength:** moderate — strong internal validity, but small local models, single-function repair benchmarks and caps of one to four thousand tokens.

**Contradicted by:** F16 (Anthropic reports that an advisory elapsed-time budget kept quality on research tasks). Anthropic's task-budget documentation agrees with F13 in direction: "A budget that is too small for the task can cause refusal-like behavior" (https://platform.claude.com/docs/en/build-with-claude/task-budgets, "Task budgets are advisory, not enforced"); the same page states "Task budgets are not supported on Claude Code or Cowork surfaces."

### F14. Telling a reasoning model to hurry made it abandon reasoning and cost up to 30% accuracy on hard tasks

**Claim:** A speed-up instruction during reasoning left easy-task accuracy unchanged but caused "panic" — closing the reasoning almost at once — and accuracy losses of up to 30% on AIME and LiveCodeBench.

**Source:** Tsung-Han Wu, Mihran Miroyan, David M. Chan, Trevor Darrell, Narges Norouzi, Joseph E. Gonzalez, "Are Large Reasoning Models Interruptible?", ICML 2026, arXiv:2510.11713v4, https://arxiv.org/html/2510.11713v4 — §1 Fig. 1; §3.3 Fig. 3; §4. Only the first part of the HTML was read.

**Quote:** "This pathology results in up to 30% accuracy drops," … "soft interrupts can hurt performance on harder tasks such as AIME and LiveCodeBench"

**Kind:** controlled experiment.

**Numbers:** over 90% of new errors under speedup arise from panic; up to 80% of the performance loss is attributable to it. Easy tasks: comparable to full thinking. Hard interrupts led to answers up to ten times longer than with full thinking ("reasoning leakage"); for coding, forced answering had little effect because models kept reasoning in code comments.

**Strength:** moderate — single-call math and code tasks, not agent loops.

**Contradicted by:** none found; F23 (shorter chains more accurate) concerns chains a model chose to end, not chains cut by an instruction.

### F15. Anthropic reports that prompt instructions do not reliably reduce thinking, and that lowering effort does

**Claim:** Anthropic directs users to lower effort before prompting for less thinking, because system-prompt requests to think less did not reliably reduce thinking on several current models.

**Source:** Anthropic, "Steering thinking", Claude API documentation, as served December 2026, https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost — How Claude determines when to think; Steering how often Claude thinks; Cost control.

**Quote:** "If you want Claude to think less often, lower the effort level before reaching for prompt-based steering." … "Asking Claude Sonnet 5.5 in the system prompt to think less doesn’t reliably reduce its thinking."

**Kind:** vendor documentation.

**Numbers:** none. The same page states that in a tool loop "the first request after new user input typically carries most of the reasoning", that thinking is billed as output, and that `usage.output_tokens_details.thinking_tokens` reports the thinking share of output tokens.

**Strength:** weak — internal testing without figures.

**Contradicted by:** the Opus 5.5 prompting guide reports that removing "think carefully" lines from a chat system prompt made replies start sooner "with no clear decline in the quality of the reply" (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5, "Thinking instructions in chat system prompts").

### F16. Anthropic reports that an elapsed-time signal made agent teams finish sooner at comparable quality

**Claim:** Appending elapsed time against a time budget to each message made small agent teams on research tasks finish considerably sooner with answer quality comparable to a single agent.

**Source:** Anthropic, "Prompting Claude Opus 5.5", Claude API documentation, as served December 2026, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 — "Time signals for multiagent harnesses".

**Quote:** "The model paces its work to finish inside the budget and can finish well before it." … "Teams given a budget kept answer quality comparable to the single agent’s while finishing considerably sooner."

**Kind:** vendor documentation.

**Numbers:** none. The page adds that "lowering effort reduces the work itself, whereas a budget mostly keeps more agents working in parallel", and that "under time pressure the model might search and verify a little less".

**Strength:** weak — research tasks and teams, no numbers; the developer agent runs alone and may not spawn sub-agents.

**Contradicted by:** F13 (budget disclosure added nothing beyond a placebo for small models on repair tasks); F14.

### F17. A small failure monitor saved 15–20% of tokens at a 5% false-alarm rate

**Claim:** A 0.6B monitor reading trajectory prefixes stopped failing SWE-bench Verified runs early enough to save 14.6–20.4% of execution tokens while aborting 5% of successful runs.

**Source:** Chenyu Wang, Yunbo Lyu, Junda He, Zhou Yang, Chenxing Zhong, Yaniv Harel, David Lo, "Fail-Fast, Restart-Smart: Early Failure Prediction and Restart for SWE Agentic Tasks", arXiv:2608.03222v1 (4 Aug 2026), https://arxiv.org/abs/2608.03222 — abstract only.

**Quote:** "saves 14.6%-20.4% of execution tokens at a target 5% false-positive rate."

**Kind:** controlled experiment.

**Numbers:** mini-swe-agent on SWE-bench Verified; trained on Qwen3.6-27B, transferred to three other policies including one closed-API model. Per-step AgentStop baseline: 12.5%. With restarts at 25% false-positive rate, Qwen3.6-27B rose from 66.6% to 71.8% resolution; a cold restart reached 66.8%.

**Strength:** moderate — abstract only; a 5% false-positive rate means one in twenty successes is lost before restarts.

**Contradicted by:** F18.

### F18. On 147,002 traces, early failure prediction within a task was near chance, and continuing beat restarting

**Claim:** Early predictors could not tell a failing attempt from a succeeding one on the same task, and uninterrupted continuation reached higher solve rates at lower mean cost than restart policies in nearly all tested settings.

**Source:** Srinath Srinivasan, Lunxiao Li, Tim Menzies, Wesley Assunção, "Continue or Restart? The Limits of Early Failure Prediction in Coding Agents", arXiv:2610.35971v1 (26 Oct 2026), https://arxiv.org/abs/2610.35971 — abstract only.

**Quote:** "within-task discrimination remains near chance across early landmarks (5k-20k tokens)" … "uninterrupted continuation achieves higher solve rates at lower mean token cost than both restart policies"

**Kind:** observational study (replay over public trace corpora).

**Numbers:** 147,002 traces, four model–framework settings; within-task AUC 0.50 [0.48, 0.51] at 20k tokens over 32,406 attempts; learned restarts beat random restarts by up to 1.98 points; continuation won in 216 of 224 budget-threshold configurations.

**Strength:** moderate-to-strong — large corpus; abstract only.

**Contradicted by:** F17.

### F19. A fixed localize-repair-validate pipeline resolved more issues at a fraction of an agent's cost

**Claim:** Agentless, which lets the model choose no actions, resolved 32.00% of SWE-bench Lite at $0.70 per issue, more than contemporary agents that cost $1.14–2.53.

**Source:** Chunqiu Steven Xia, Yinlin Deng, Soren Dunn, Lingming Zhang, "Agentless: Demystifying LLM-based Software Engineering Agents", arXiv:2407.01489v2 (29 Oct 2024), https://arxiv.org/html/2407.01489v2 — abstract; §1; Table 1.

**Quote:** "achieve both the highest performance (32.00%, 96 correct fixes) and low cost ($0.70)"

**Kind:** controlled experiment (benchmark comparison against published agents).

**Numbers:** SWE-bench Lite (300 issues). Agentless with GPT-4o: 32.00%, $0.70, 78,166 tokens. SWE-agent: Claude 3.5 Sonnet 23.00%, $1.62, 521,208 tokens; GPT-4o 18.33%, $2.53. AutoCodeRover (GPT-4): 19.00%, $0.45, 38,663 tokens. OpenDevin+CodeAct v1.8 (Claude 3.5 Sonnet): 26.67%, $1.14.

**Strength:** moderate — rows differ in model and date; 2024 systems.

**Contradicted by:** F11, where Agentless's many reproduction and regression test runs made it CPU-heavy (727.9 s CPU against 209.4 s inference).

### F20. Removing useless, redundant and expired content from the trajectory cut cost by a fifth to a third at unchanged pass rates

**Claim:** AgentDiet cut input tokens by 39.9–59.7% and total cost by 21.1–35.9% with pass-rate changes of −1.0 to +2.0 points.

**Source:** Yuan-An Xiao, Pengfei Gao, Chao Peng, Yingfei Xiong, "Reducing Cost of LLM Agents with Trajectory Reduction", FSE 2026, arXiv:2509.23586v2, https://arxiv.org/html/2509.23586 — abstract; §2.2; §5.1–5.2; Table 4.

**Quote:** "AgentDiet can reduce input tokens by 39.9%-59.7% and the total computational cost by 21.1%-35.9%," … "while maintaining the same agent performance."

**Kind:** controlled experiment.

**Numbers:** Claude 4 Sonnet and Gemini 2.5 Pro on SWE-bench Verified and Multi-SWE-bench Flash. Pass rates original → AgentDiet: 64.5 → 66.5 and 50.5 → 52.0 (Verified); 40.0 → 39.0 and 21.7 → 22.7 (Multi-SWE Flash). Per-instance cost, Claude 4 Sonnet on Verified: $0.535 → $0.422. The pilot of 100 trajectories found waste "widespread in almost all trajectories", without a percentage.

**Strength:** moderate — peer-reviewed, two models and two benchmarks; it targets input cost, not wall time.

**Contradicted by:** F22.

### F21. Masking old observations halved cost as well as LLM summarization did, and summaries lengthened trajectories

**Claim:** In SWE-agent on SWE-bench Verified, masking old tool outputs halved per-instance cost while matching summarization's solve rate, and summarization made trajectories 13–15% longer.

**Source:** Tobias Lindenbauer, Igor Slinko, Ludwig Felder, Egor Bogomolov, Yaroslav Zharov, "The Complexity Trap: Simple Observation Masking Is as Efficient as LLM Summarization for Agent Context Management", DL4C workshop at NeurIPS 2025, arXiv:2508.21433v3, https://arxiv.org/html/2508.21433v3 — abstract; §1 Fig. 1; §3.2 Table 1; §4.4 Fig. 4. Only the first 100,000 characters of the HTML were read.

**Quote:** "a simple environment observation masking strategy halves cost relative to the raw agent" … "context summaries act as a reinforcing signal, encouraging the agent to keep going."

**Kind:** controlled experiment.

**Numbers:** five configurations, turn limit 250. Solve rate and cost per instance, raw → masking: Qwen3-Coder 480B 53.4% $1.29 → 54.8% $0.61; Gemini 2.5 Flash 32.8% $0.41 → 35.6% $0.18; Gemini 2.5 Flash (thinking) 40.4% $0.56 → 36.4% $0.24; Qwen3-32B 17.0% $1.12 → 15.0% $0.55. Observations made up about 84% of an average SWE-agent turn's tokens. Gemini 2.5 Flash mean trajectory: summary 52 turns, masking 44, raw 50.

**Strength:** moderate — several models, but one configuration lost 4 points and the cost figures assume prices without the caching effects of F22.

**Contradicted by:** F22.

### F22. Under prompt caching, removing context raised cost because agents took more steps

**Claim:** With cached input at a tenth of the price, masking or truncating old observations raised billed cost because the agent re-read and took extra steps, and cost tracked token savings only weakly.

**Source:** Zerui Yang et al., "Context Has a Price: Adding and Removing Context for LLM Coding Agents under Prefix Caching", arXiv:2611.22238v1 (17 Nov 2026), https://arxiv.org/html/2611.22238 — abstract; §1, §3–§6; Table 1; Limitations. Sarel Weinberger, Amir Hozez, "Token Reduction Is Not Cost Reduction", arXiv:2607.12161v5 (12 Aug 2026), https://arxiv.org/abs/2607.12161 — abstract only.

**Quote:** "the same approach saves 19–36% without a cache discount but increases cost by 38–116% with a tenth-price cache" … "reduced delivered tool-output tokens by 38.4% but increased billed cost by 6.8%."

**Kind:** controlled experiment (both).

**Numbers:** Yang et al.: more than 20,000 runs of seven open models (main: Qwen3.6-27B) on SWE-bench Verified, SWE-bench and Loc-Bench. Masked runs grew from 92 to 116 steps in a second scaffold; SWE-agent masking came with 23–28 extra steps. Giving retrieved code up front cut read and search commands by 18–34% and raised cost by 33–42%, with no established resolution gain (−1.9 points on SWE-bench test, +3.8 on Verified, +0.0 on 217 fresh Verified tasks). Wall-clock latency was not measured. Weinberger and Hozez: Claude Code baseline; correlation of token reduction with cost reduction r = 0.15; aggressive compression reduced successful patch application on a SWE-bench Go subset.

**Strength:** moderate-to-strong for cost (Yang et al.); wall time unmeasured in both.

**Contradicted by:** F20 and F21, which priced input without a cache discount.

### F23. In single-call reasoning, shorter chains were more accurate than longer chains for the same question

**Claim:** Within a question, the shortest sampled reasoning chain was up to 34.5% more accurate than the longest, and several tasks get worse as reasoning lengthens.

**Source:** Michael Hassid, Gabriel Synnaeve, Yossi Adi, Roy Schwartz, "Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning", arXiv:2505.17813v2, https://arxiv.org/abs/2505.17813 — abstract only. Aryo Pradipta Gema et al., "Inverse Scaling in Test-Time Compute", TMLR 12/2025, arXiv:2507.14417, https://arxiv.org/abs/2507.14417 — abstract only. Xingyu Chen et al., "Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs", arXiv:2412.21187v2, https://arxiv.org/abs/2412.21187 — abstract only. Silei Xu, Wenhao Xie, Lingxiao Zhao, Pengcheng He, "Chain of Draft: Thinking Faster by Writing Less", arXiv:2502.18600v2, https://arxiv.org/abs/2502.18600 — abstract only.

**Quote:** "up to 34.5% more accurate than the longest chain sampled for the same question" … "extending the reasoning length of Large Reasoning Models (LRMs) deteriorates performance"

**Kind:** controlled experiment (all four).

**Numbers:** Hassid et al.: short-1@k uses up to 40% fewer thinking tokens than majority voting at similar or better accuracy; short-3@k cuts wall time by up to 33%. Gema et al.: distraction, overfitting to framings and loss of focus on deduction tasks as reasoning lengthens. Chen et al.: GSM8K, MATH500, GPQA, AIME; no figures in the abstract. Chain of Draft: matches or beats chain-of-thought with as little as 7.6% of its tokens.

**Strength:** weak for this question — abstracts only, and single-call math and reasoning rather than agentic coding.

**Contradicted by:** F14 (an instruction that cuts reasoning short costs accuracy on hard tasks); F6's o1 effort figures.

### F24. In a multi-agent development framework, iterative review consumed most tokens and design very few

**Claim:** In ChatDev with a GPT-5 reasoning model, the code-review stage took 59.4% of tokens on average, the design stage 2.4%, and reasoning tokens 21.6% of all tokens.

**Source:** Mohamad Salim, Jasmine Latendresse, SayedHassan Khatoonabadi, Emad Shihab, "Tokenomics: Quantifying Where Tokens Are Used in Agentic Software Engineering", arXiv:2601.14470v1 (20 Jan 2026), https://arxiv.org/html/2601.14470 — §3.1 Finding 1, Table 3; §5.

**Quote:** "The Code Review phase is the largest consumer, responsible for an average of 59.4% of tokens across all 30 tasks."

**Kind:** observational study.

**Numbers:** 30 tasks, one trace each. Overall token split: input 53.9%, output 24.4%, reasoning 21.6%. Design stage: input 60.4%, output 3.6%, reasoning 36.0%. Coding stage: input 6.9%, output 58.0%, reasoning 35.1%. The stage averages use different task subsets and sum to more than 100%.

**Strength:** weak — one framework, one model, 30 tasks, preliminary by the authors' own account.

**Contradicted by:** the developer agent's own run, whose design dispatch produced about 78% of the two dispatches' output tokens; the frameworks differ.

### F25. Agents revise solutions that already pass and distrust the provided tests

**Claim:** Re-executing every intermediate solution showed agents producing non-compiling solutions in unfamiliar languages, revising solutions that already passed, and preferring invented inputs over the provided tests.

**Source:** Zixuan Wu, Carolyn Jane Anderson, Arjun Guha, "The Best Programming Language for Tokenmaxxing: An Investigation of Coding Agent Behavior Across Programming Languages", arXiv:2607.22807v2 (21 Oct 2026), https://arxiv.org/abs/2607.22807 — abstract only.

**Quote:** "This reveals agents repeatedly producing noncompiling solutions in unfamiliar languages and revising solutions that already pass."

**Kind:** observational study.

**Numbers:** five models; Python, Java, Rust, OCaml; "stark" token variation by language with difficulty controlled; no figures in the abstract.

**Strength:** weak — abstract only.

**Contradicted by:** none found.

### F26. Vendor latency guides name fewer generated tokens and fewer sequential calls as the levers

**Claim:** OpenAI and Anthropic both list generating fewer tokens and making fewer sequential requests among the main latency levers, without figures.

**Source:** OpenAI, "Latency optimization", API documentation, as served December 2026, https://developers.openai.com/api/docs/guides/latency-optimization — Seven principles. Anthropic, "Reducing latency", Claude API documentation, as served December 2026, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency — "2. Optimize prompt and output length".

**Quote:** "Each sequential model or tool call adds another wait." … "The fewer tokens the model has to process and generate, the faster the response will be."

**Kind:** vendor documentation.

**Numbers:** none. OpenAI's seven principles: process tokens faster, generate fewer tokens, use fewer input tokens, make fewer requests, parallelize, make users wait less, don't default to an LLM. Anthropic: ask for shorter responses, prefer sentence or paragraph limits over word counts, and engineer for quality before cutting latency.

**Strength:** weak — guidance without measurement.

**Contradicted by:** none found.

### F27. Claude Code's cost guide bills thinking as output, at tens of thousands of tokens per request, and ties vague prompts to broad scanning

**Claim:** Claude Code documents that thinking tokens are billed as output with a default budget that can reach tens of thousands per request, and that specific prompts, skills and plan mode cut file reads and rework.

**Source:** Anthropic, "Manage costs effectively", Claude Code documentation, as served December 2026, https://code.claude.com/docs/en/costs.md — Adjust extended thinking; Write specific prompts; Offload processing to hooks and skills; Work efficiently on complex tasks.

**Quote:** "Thinking tokens are billed as output tokens, and the default budget can be tens of thousands of tokens per request depending on the model." … "Vague requests like "improve this codebase" trigger broad scanning."

**Kind:** vendor documentation.

**Numbers:** enterprise average about $13 per developer per active day, under $30 for 90% of users; agent teams in plan mode use about 7× the tokens of a standard session. Thinking cannot be turned off on Opus 5.5, Sonnet 5.5, Haiku 5.5 or the Fable models.

**Strength:** weak — guidance; the cost averages are an industrial figure without method.

**Contradicted by:** F22 for the claim that up-front context saves cost under caching.

### F28. In Anthropic's research agent, token usage explained most of the performance variance

**Claim:** On BrowseComp, token usage alone explained 80% of the variance in Anthropic's multi-agent research system's performance.

**Source:** Anthropic Engineering, "How we built our multi-agent research system", 13 Jun 2025, https://www.anthropic.com/engineering/multi-agent-research-system — evaluation section.

**Quote:** "token usage by itself explains 80% of the variance"

**Kind:** industrial measurement.

**Numbers:** three factors explained 95% of variance (token usage, number of tool calls, model choice); agents use about 4× the tokens of chat and multi-agent systems about 15×.

**Strength:** weak-to-moderate — browsing research rather than coding, no method details, and variance across configurations rather than across runs of one configuration.

**Contradicted by:** F4 (accuracy saturates above intermediate cost on SWE-bench Verified); F7.

## Candidate rules

1. The skill runs the design dispatch at the agent's default `medium` effort and raises it to `high` for a task only after a named, verified failure of the medium brief — operator rejection or a failing implementation — and the run record states each dispatch's effort (rests on F7, F8, F9; F6's o1 figures warn that a lower level can lose resolution, so the escalation path is part of the rule).
2. The skill records each dispatch's output tokens, model turns and wall time, and accepts a speed rule only from at least three runs on each of several tasks, scored by the same quality check (rests on F1, F5, F7, F8).
3. The design brief states the chosen design and the facts that select it, leaves rejected alternatives out, and keeps within a length the brief template fixes in lines or sentences (rests on F1, F8, F26 for time; no finding tests the effect of brief length on implementation quality, so the rule needs its own test).
4. Within one dispatch the agent repeats no identical tool call: no command run twice with the same arguments, and no re-read of a file it has not edited since its last read (rests on F4, F10, F12).
5. After two failed attempts to make the same test pass, the agent writes a new hypothesis about the cause into the transcript before a third edit, rather than retrying a variant of the same edit (rests on F6, F10, F12; F18 argues against stopping, so the rule redirects the run and does not end it).
6. After the selected tests pass, the implementation dispatch makes no further edit to the code they cover beyond what the brief names, and runs the whole suite once before it reports (rests on F4, F25).
7. The dispatch carries no hard token or turn cap below the observed per-task spend and no instruction to hurry or to think less; speed comes from the effort setting (rests on F13, F14, F15).
8. Before it writes the design section, the design dispatch reads every file the brief will name and cites each by `path:line`, and it makes its first tool call before any multi-step plan (rests on F6's analysis-paralysis pattern, F8).
9. The agent issues reads that do not depend on each other as parallel tool calls in one turn (rests on F2, F8, F26; the gain is small when decode dominates, F1).
10. The skill adds no masking, pruning or summarizing of tool output inside a dispatch, and judges any change to context handling by billed cost and wall time over repeated runs, not by token count (rests on F20, F21, F22).

## Not opened

- Every source requested in this run loaded. Several were read in part: the HTML of arXiv:2405.15793, 2508.21433, 2612.11778, 2510.11713, 2611.13396 and 2611.22238 only up to the fetch limit, and arXiv:2604.22750v4, 2608.03222, 2610.35971, 2607.12161, 2607.22807, 2505.17813, 2507.14417, 2412.21187 and 2502.18600 as abstracts only.
- Seen only in search results and not opened, so not used: "Not All AI Agents Are Equal" (arXiv:2609.19947), StopLoss (arXiv:2610.25525), EarlyEval (arXiv:2609.02783), EET (arXiv:2601.05777), "Reasoning-Trace Overflow in Code Generation" (arXiv:2611.06095), SWE-Pruner (arXiv:2601.16746), "The Virtues of Brevity" (OpenReview giq139C56f), "Stop Overthinking" survey (arXiv:2503.16419). "The AI Era's Lines of Code?" (arXiv:2611.13396) was opened only to trace its citations to F22, F24 and F25.
- SWE-Pruner Pro (arXiv:2607.18213): the abstract was opened, but it does not contain the search snippet's claim that file reads take over 70% of Mini-SWE-Agent's tokens, so that claim is not used.
- "Efficient Agents" (arXiv:2508.02694): the abstract was opened (GAIA, 96.7% of OWL's performance at $0.228 against $0.398) but not used, because it measures web-research agents, not coding agents.
