# Q5 — What sets an agent loop's latency, and which measured techniques cut it

## Answer

An agent loop's wall time is the sum, over its serial model requests, of time to first token, output tokens divided by the output rate, and tool execution, so the strongest measured lever for a coding agent is the number of serial requests, followed by output length. The largest trace study found, 12K production sessions across 13 harnesses with Claude Code among them, shows 84.5% of requests carrying one tool call and batched calls finishing in nearly flat time while serial calls grow linearly, and its authors conclude that harnesses should cut steps rather than input per turn (F1). Controlled experiments show parallel calls cutting latency at equal or better accuracy: parallel function calling cut HotpotQA latency from 7.12 s to 3.95–4.42 s and Movie Recommendation from 20.47 s to 5.47–7.42 s (F4), and parallel code localization cut end-to-end SWE-bench Verified issue time by 28.5% at a pass rate within 0.3 points (F5). The share of time the parallel phase occupies bounds the gain: a search phase more than 4x faster cut SWE-bench median end-to-end latency by only 9.3% (F6), and fixed-width forced parallelism made 34.9% of calls redundant (F5). Anthropic documents that its models may issue implied calls one per turn in coding loops and publishes a one-sentence nudge that restores batching, without published numbers (F2, F3). Output length is the second lever: effort does not reliably shorten replies, both vendors direct prompting for shorter output with sentence or paragraph limits (F8–F10), and concise prompting halved response length with negligible accuracy loss on multiple-choice QA but cost GPT-3.5 27.7% on math (F11). Fast mode raises Opus 5.5's output rate by up to 2.5x at premium price without changing time to first token and on a separate cache (F14), while prompt caching cut time to first token on long prompts by 75–79% in Anthropic's own table (F15). Splitting one coding change across sub-agents costs time and tokens: Claude Code's documentation keeps phases that share context in one conversation, a non-fork subagent neither sees the parent's context nor reads its cache while a resumed or forked one reads a warm cache (F16, F17), and multi-agent architectures scored 2–15% below a single agent on SWE-bench Verified (F19). Speculative and asynchronous tool execution cut latency by 18–43% in serving-system experiments that need control of the inference stack (F27–F30), and the analogue an agent can reach is a long command run in the background while it does independent work (F24). I found no published time-to-first-token figure for Opus 5.5, so the per-request overhead has to be measured on the project's own runs.

## Findings

### F1 — In production coding-agent traffic most requests carry one tool call, and tool execution dominates active latency

- **Claim**: Across 12K agentic sessions, 84.5% of requests issue a single tool call, batched calls complete in nearly flat time as batch width grows while serial calls grow linearly, and halving tool latency speeds sessions more than halving prefill or decode.
- **Source**: Nixon, Tian, Zheng, Gunawi, Yang, "A Large-Scale Characterization of Human-Driven Agentic Workloads", arXiv:2612.11778 v1, 2026, https://arxiv.org/abs/2612.11778 (HTML v1: §4.2, §4.3 Fig. 4c–d, §5.2 Table 6a and Fig. 5a, Findings 1, 2, 4, 6).
- **Quote**: "Active session latency is dominated by tool execution, yet tool parallelism remains uncommon." (Abstract) — "Harnesses should aim to reduce the number of steps rather than input per turn." (Finding 1, §4.2)
- **Kind**: observational study.
- **Numbers**: 3.7 months, 209B input tokens, 12K sessions, 13 harnesses (Claude Code 639 sessions); models not stated per harness. Session wall time: tool execution 21.7%, decode 18.1%, prefill 9.9%, user idle 50.3%. Excluding idle time, by my computation: about 44% tool, 36% decode, 20% prefill. 84.5% of requests issue one tool call, and requests with 4+ calls are about 3% of tool-calling requests. Batching is most frequent for Subagent, Browser, Read and MCP calls; Edit and Write are rarely batched. What-if: halving tool latency gives a 1.38x speedup, against 1.09x for prefill and 1.16x for decode (§4.3 words it as doubling throughput). Outputs are about 200 tokens per request. Cached input is 97.4% of all tokens and 72.9% of API cost, priced with the paper's Claude Fable 5 assumption. Batched completion P90 is 14–28 s, nearly flat in batch width.
- **Strength**: moderate — large production trace across harnesses; the speedups are what-if simulations, not interventions, and the paper is a preprint.
- **Contradicted by**: none found; F6 bounds the end-to-end size of the parallelism gain.

### F2 — Anthropic: Claude makes parallel tool calls by default, prompting raises their rate, and only independent calls belong in a batch

- **Claim**: Claude 4 and later models batch tool calls by default. A system-prompt instruction raises how often they do it, the harness must return all results in one user message to keep it, and dependent calls should not be batched.
- **Source**: Anthropic, "Parallel tool use", Claude Platform docs, https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use (§ Execution semantics, § Maximizing parallel tool use, § Troubleshooting).
- **Quote**: "For maximum efficiency, whenever you need to perform multiple independent operations, invoke all relevant tools simultaneously rather than sequentially." (§ Maximizing parallel tool use) — "Independent, read-only operations are usually safe to run in parallel for lower latency." (§ Execution semantics)
- **Kind**: vendor documentation.
- **Numbers**: none; the page gives a stronger prompt variant ("when reading 3 files, run 3 tool calls in parallel"), a metric of tool calls per message that "Should be > 1.0 if parallel calls are working", and the line "Only batch tool calls that are independent of each other." It also states that separate user messages for tool results "teaches" Claude to avoid parallel calls.
- **Strength**: moderate — the vendor describes its own model's behaviour; no latency or accuracy figures.
- **Contradicted by**: F5 in part (34.9% of calls redundant under enforced fixed-width parallelism).

### F3 — Anthropic: in coding loops a model may issue implied calls one per turn, and a one-sentence nudge restores batching

- **Claim**: In coding and computer-use loops, where the next calls are implied rather than named, Claude Fable 5.1 may issue one call per turn. Each extra turn costs tokens, a round trip and wall time, and a nudge appended after each tool-result message corrects it.
- **Source**: Anthropic, "Prompting Claude Fable 5.1", Claude Platform docs, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1 (§ Batch independent tool calls in agent loops); the same caveat is repeated on the Parallel tool use page (§ Maximizing parallel tool use).
- **Quote**: "This doesn't affect answer quality, but each extra turn costs tokens, a round trip, and wall-clock time." — nudge text: "First privately list what you need next; then request every item that doesn't depend on another's result in this one response."
- **Kind**: vendor documentation.
- **Numbers**: none published. The nudge is placed as a turn-scoped system message after each tool-result message, or as a text block after the `tool_result` blocks.
- **Strength**: weak to moderate — model-specific (Fable 5.1; the developer agent runs Opus), with no measured effect stated.
- **Contradicted by**: none found.

### F4 — Parallel function calling cut latency and cost at equal or better accuracy (LLMCompiler)

- **Claim**: Planning independent function calls and running them in parallel cut latency by 1.6–3.7x and token cost by 1.9–6.7x against ReAct on multi-hop QA, at equal or higher accuracy.
- **Source**: Kim, Moon, Tabrizi, Lee, Mahoney, Keutzer, Gholami, "An LLM Compiler for Parallel Function Calling", ICML 2024, arXiv:2312.04511 v3, https://arxiv.org/abs/2312.04511 (Table 1, Table 2, §5.1).
- **Quote**: "We observe consistent latency speedup of up to 3.7x, cost savings of up to 6.7x, and accuracy improvement of up to ~9% compared to ReAct." (Abstract) — "LLMCompiler demonstrates a speedup of up to 35% compared to OpenAI parallel function calling" (§5.1)
- **Kind**: controlled experiment.
- **Numbers**: gpt-3.5-turbo, HotpotQA (n = 1.5k): ReAct 7.12 s / 62.47%, OpenAI parallel function calling 4.42 s / 62.05%, LLMCompiler 3.95 s / 62.00%. Movie Recommendation (n = 500): ReAct 20.47 s / 72.47%, OpenAI parallel 7.42 s / 77.00%, LLMCompiler 5.47 s / 77.13%. ParallelQA (n = 113, gpt-4-turbo): ReAct 35.90 s / 89.09%, OpenAI parallel 19.29 s / 87.32%, LLMCompiler 16.69 s / 89.38%. Tokens, HotpotQA: ReAct 2,900 in / 120 out, OpenAI parallel 2,500 / 63, LLMCompiler 1,300 / 80. LLaMA-2 70B rows omitted because the extracted ParallelQA latencies were inconsistent.
- **Strength**: strong for the mechanism — peer-reviewed controlled comparison with n stated; the tasks are built to be parallel and the models are older, so the size will not transfer directly to coding.
- **Contradicted by**: none found for latency; F6 shows a smaller end-to-end effect when parallel work is a small share of the task.

### F5 — Parallel code localization cut search time and end-to-end issue time on SWE-bench Verified; fixed-width parallelism wastes calls

- **Claim**: Parallel invocation of the same search tools matched or beat sequential localization quality in less time. A localization model trained for adaptive breadth then cut a downstream agent's turns and wall time on SWE-bench Verified at a nearly unchanged pass rate.
- **Source**: Xu, Xiao, Liang, Yu, Wang, Xu, Chen, Jiang, Li, "Learning Adaptive Parallel Execution for Efficient Code Localization" (FuseSearch), Findings of ACL 2026, arXiv:2601.19568 v2, https://arxiv.org/abs/2601.19568 (§4.1 Parallel vs. Sequential Execution; §4.4 Table 6; Fig. 1; §3.2).
- **Quote**: "parallel invocation achieves comparable or superior localization quality" while "significantly reducing search time (e.g., 60% on Haiku 4.5)" (§4.1) — "cutting interaction turns by 23.1% and end-to-end task time by 28.5% without sacrificing success rates" (§1)
- **Kind**: controlled experiment.
- **Numbers**: SWE-bench Verified, 386 of 500 instances. Downstream agent Kimi-K2-Instruct with FuseSearch-4B pre-search: turns 41.1 → 31.6, time 312 s → 223 s, pass rate 68.4% (no localization) → 68.1% (pre-search), 68.7% (localization as sub-agent). Localization: 67.7% fewer turns and 68.9% fewer tokens. "34.9% of enforced parallel tools are redundant" (Fig. 1).
- **Strength**: moderate — peer-reviewed with n stated; the downstream gain mixes parallelism with a specially trained 4B model, and the redundancy measure is not fully specified.
- **Contradicted by**: none found; the 34.9% redundancy figure qualifies F2's "err on the side of maximizing parallel tool calls".

### F6 — A 4x faster search phase gave a 9.3% end-to-end latency cut on SWE-bench Verified

- **Claim**: Training a search subagent for 4–12 parallel calls per turn cut its turns 4–5x and its latency more than 4x, but cut a full coding agent's median latency on SWE-bench Verified by only 9.3% at comparable accuracy.
- **Source**: Relace, "Exploiting parallel tool calls to make agentic search 4x faster", blog, 8 Dec 2025, https://relace.ai/blog/fast-agentic-search (sections on turns, latency, SWE-bench results).
- **Quote**: FAS "reduces median latency by 9.3% (43 seconds)" and "cuts total token usage by 13.6% (140M tokens)".
- **Kind**: industrial measurement.
- **Numbers**: turns 20 → 5 and 10 → 4 on two search evaluations; over 4x lower search latency; SWE-bench Verified accuracy 71.4% (FAS + Oracle) vs 72.0% (standard Oracle); base model and n not stated.
- **Strength**: weak to moderate — vendor blog with unstated n and base model, but it shows the end-to-end ceiling directly.
- **Contradicted by**: none found; it bounds F4 and F5 to the share of time the parallel phase occupies.

### F7 — Cognition: each serial turn carries a large fixed cost, and more calls per turn removed turns at equal retrieval quality

- **Claim**: Each serial turn has a fixed latency cost from tool and network overhead. A retrieval subagent trained for 8 parallel calls per turn reached its result in at most 4 turns, and raising parallelism from 4 to 8 per turn cut turns from 6 to 4 at the same quality.
- **Source**: Cognition, "Introducing SWE-grep and SWE-grep-mini: RL for Multi-Turn, Fast Context Retrieval", blog, https://cognition.com/blog/swe-grep (§ What makes SWE-grep fast?, § RL for training fast, parallel agentic code search models).
- **Quote**: "Each serial turn has a big latency cost due to tool call & network overhead." — "by increasing the amount of parallelism from 4 to 8 searches per turn ... we could reduce the number of turns spent searching from 6 to 4 while retaining the same performance"
- **Kind**: industrial measurement.
- **Numbers**: agents spent ">60% of their first turn just retrieving context"; ordinary agentic search "can commonly take 10-20 serial turns"; serving speed over 650 tok/s (SWE-grep) and 2,800 tok/s (mini) against Haiku 4.5 at 140 tok/s; downstream "accomplishes the same number of tasks in significantly lower end-to-end time" (figures only in charts).
- **Strength**: weak to moderate — vendor blog that calls its own benchmark "not meant to be an extremely rigorous benchmark"; part of the speed comes from special serving hardware.
- **Contradicted by**: none found.

### F8 — OpenAI: every sequential call adds a wait; combine steps and run independent work concurrently

- **Claim**: OpenAI's latency guide names seven levers: process tokens faster, generate fewer tokens, use fewer input tokens, make fewer requests, parallelize, make users wait less, and avoid the LLM where code suffices.
- **Source**: OpenAI, "Latency optimization", API docs, https://developers.openai.com/api/docs/guides/latency-optimization (§ Make fewer requests, § Parallelize, § Generate fewer tokens).
- **Quote**: "Each sequential model or tool call adds another wait." — "Combine steps when one request has all the information it needs."
- **Kind**: vendor documentation.
- **Numbers**: none in the current page beyond a worked example reducing three sequential calls to two.
- **Strength**: moderate as guidance — consistent with F1 and F4, but it carries no measurements.
- **Contradicted by**: none found.

### F9 — Anthropic: fewer processed and generated tokens give a faster response; limit length by sentences or paragraphs

- **Claim**: Anthropic's latency guide names model choice, shorter prompts and outputs, `max_tokens` and streaming. It advises asking for shorter responses with sentence or paragraph limits rather than word counts.
- **Source**: Anthropic, "Reducing latency", Claude Platform docs, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency (§ 2. Optimize prompt and output length).
- **Quote**: "The fewer tokens the model has to process and generate, the faster the response will be." — "asking for an exact word count or a word count limit is not as effective a strategy as asking for paragraph or sentence count limits."
- **Kind**: vendor documentation.
- **Numbers**: none.
- **Strength**: moderate as guidance — the mechanism is uncontested; the sentence-limit advice is not backed by a published test.
- **Contradicted by**: none found.

### F10 — Effort sets thinking and tool-call volume, not reply length; lower effort combines operations into fewer calls

- **Claim**: The effort parameter affects all output tokens. Lower effort makes fewer and terser tool calls, while higher effort makes more calls and writes detailed summaries. On Opus 5 and Fable 5.2, the docs state that effort does not reliably shorten replies and direct prompting for length instead.
- **Source**: Anthropic, "Effort", Claude Platform docs, https://platform.claude.com/docs/en/build-with-claude/effort (§ How effort works, § Effort with tool use, § Recommended effort levels: Claude Opus 5, Claude Fable 5.2).
- **Quote**: "Lower effort also means fewer and terser tool calls." — "on Claude Opus 5, changing effort does not reliably shorten responses, so prompt for length instead."
- **Kind**: vendor documentation.
- **Numbers**: none. § Effort with tool use lists lower effort as "Combine multiple operations into fewer tool calls" and higher effort as "Provide detailed summaries of changes". Opus 5.5 defaults to `medium`. The page also says that changing top-level effort between requests "can invalidate all or part of the prompt cache".
- **Strength**: moderate — documentation of the parameter's own behaviour; the reply-length statements are for Opus 5 and Fable 5.2, not Opus 5.5.
- **Contradicted by**: none found.

### F11 — Concise prompting halved response length with negligible accuracy loss on multiple-choice QA, but not on math

- **Claim**: Instructing the model to be concise cut response length by 48.7% on a multiple-choice benchmark with negligible accuracy effect. GPT-3.5 lost 27.7% on math problems.
- **Source**: Renze, Guven, "The Benefits of a Concise Chain of Thought on Problem-Solving in Large Language Models", FLLM 2024, arXiv:2401.05618 v3, https://arxiv.org/abs/2401.05618 (abstract only).
- **Quote**: "CCoT reduced average response length by 48.70% for both GPT-3.5 and GPT-4 while having a negligible impact on problem-solving performance." — "However, on math problems, GPT-3.5 with CCoT incurs a performance penalty of 27.69%."
- **Kind**: controlled experiment.
- **Numbers**: GPT-3.5 and GPT-4, MCQA benchmark; length −48.70%; per-token cost −22.67%; math penalty −27.69% (GPT-3.5).
- **Strength**: moderate — controlled and peer-reviewed, but it measures reasoning chains in QA, not an agent's final report, and the models are old.
- **Contradicted by**: its own math result, which limits conciseness to output where the length is not doing the reasoning.

### F12 — Opus 5.5 writes output more than 30% faster than Opus 5 and, at default effort, finishes coding tasks in fewer steps

- **Claim**: Opus 5.5 generates output tokens more than 30% faster than Opus 5. At its default `medium` effort, it matched or beat Opus 5 at `high` on agentic coding in fewer steps and tokens, and lowering effort is the documented first control for thinking, cost and latency.
- **Source**: Anthropic, "Prompting Claude Opus 5.5", Claude Platform docs, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 (intro; § Capabilities relevant to prompting; § Calibrate effort).
- **Quote**: "Claude Opus 5.5 generates output tokens more than 30 percent faster than Claude Opus 5 and tends to complete the same task with fewer tokens." — "In Anthropic's testing, at its default `medium` effort the model matched or beat Claude Opus 5 at `high` effort on such tasks, in fewer steps and with fewer tokens."
- **Kind**: vendor documentation (reports internal testing).
- **Numbers**: none beyond ">30 percent"; the page also states "Lowering effort reduces thinking, and with it cost and latency, more reliably than prompt instructions do."
- **Strength**: weak to moderate — vendor's own unpublished evals.
- **Contradicted by**: none found.

### F13 — Whole-file rewrites and drafting the deliverable in thinking cost output tokens and time

- **Claim**: Rewriting a whole file for a small change, or drafting a long deliverable in thinking and then again as the reply, costs output tokens and wait time without a better result. Anthropic publishes instructions that restore targeted edits and stop the double drafting.
- **Source**: Anthropic, "Prompting Claude Fable 5.1", Claude Platform docs, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1 (§ Prefer targeted edits over whole-file rewrites; § Leave room for long outputs at xhigh and max effort).
- **Quote**: "The resulting file is usually the same, but unless the file is short or most of it is changing, a rewrite costs more output tokens and time." — "it might draft much of that deliverable in its thinking and then write it again as the reply, which means a longer wait and more output tokens."
- **Kind**: vendor documentation.
- **Numbers**: none.
- **Strength**: weak to moderate — model-specific (Fable 5.1) and unquantified; the mechanism, output tokens at a fixed rate, is general.
- **Contradicted by**: none found.

### F14 — Fast mode raises output rate up to 2.5x at premium price, without changing time to first token, on a separate cache

- **Claim**: Fast mode runs the same model at up to 2.5x output tokens per second, at higher per-token prices. Its benefit is in output rate, not time to first token, and switching speed mid-conversation re-bills the conversation as a cache write.
- **Source**: Anthropic, "Fast mode", Claude Platform docs, https://platform.claude.com/docs/en/build-with-claude/fast-mode (§ How fast mode works, § Pricing, § Falling back to standard speed); Claude Code docs, "Speed up responses with fast mode", https://code.claude.com/docs/en/fast-mode (§ Understand the cost tradeoff, § Decide when to use fast mode).
- **Quote**: "Speed benefits are focused on output tokens per second (OTPS), not time to first token (TTFT)" (API § How fast mode works) — "The first time you enable fast mode in a conversation, the conversation so far is billed as a cache write at fast mode pricing." (Claude Code § Understand the cost tradeoff)
- **Kind**: vendor documentation.
- **Numbers**: up to 2.5x OTPS; Opus 5.5 fast pricing $8 / $40 per MTok input / output (standard Opus 5.5 price not opened). The Claude Code page lists fast mode for interactive work and standard mode for "Long autonomous tasks where speed matters less". On subscriptions, fast mode draws on usage credits only.
- **Strength**: moderate — documentation of the vendor's own serving mode; "up to" gives no distribution, and the claim of unchanged quality was not independently checked.
- **Contradicted by**: none found.

### F15 — Prompt caching cut time to first token on long prompts by 75–79%; the cache lives 5 minutes and breaks on tool, model, speed or effort changes

- **Claim**: Reading a cached prefix cuts time to first token and input cost on long prompts. Changing tools, model, speed or top-level effort invalidates the cache, and parallel requests only hit it after the first response starts.
- **Source**: Anthropic, "Prompt caching" announcement, claude.com blog (dated 14 Aug 2025 on the page as fetched), https://claude.com/blog/prompt-caching (use-case table); Anthropic, "Prompt caching", Claude Platform docs, https://platform.claude.com/docs/en/build-with-claude/prompt-caching (§ How prompt caching works, § What invalidates the cache, § Cache storage and sharing; read to character 100,000 of 156,791).
- **Quote**: "reducing costs by up to 90% and latency by up to 85% for long prompts" (blog) — "For concurrent requests, note that a cache entry only becomes available after the first response starts." (docs § Cache storage and sharing)
- **Kind**: industrial measurement (blog table) and vendor documentation.
- **Numbers**: time to first token, 100,000-token cached prompt: 11.5 s → 2.4 s (−79%); 10,000-token many-shot prompt: 1.6 s → 1.1 s (−31%); 10-turn conversation with a long system prompt: ~10 s → ~2.5 s (−75%). The models measured are not stated. Default lifetime is 5 minutes, refreshed on each hit and counted from request start; cache reads cost 0.1x base input (0.05x on Opus 5.5 and Sonnet 5.5). The minimum cacheable prompt is 512 tokens on Opus 5.5.
- **Strength**: moderate — vendor's own measurement without a stated method; the mechanism is documented and uncontested.
- **Contradicted by**: none found; F1 qualifies it, because prefix reuse in production is disrupted by long idle periods and by context mutations the harness makes.

### F16 — In Claude Code a fresh subagent warms its own cache, while a fork or a resumed subagent reads a warm one

- **Claim**: A non-fork subagent's first request cannot read the parent's cache, and subagents get a 5-minute cache lifetime even on a subscription. A fork reads the parent's cache, a resumed subagent can read the cache its earlier run warmed, and a workflow fan-out holds same-prefix agents up to 5 s so they share the first one's prefix.
- **Source**: Claude Code docs, "How Claude Code uses prompt caching", https://code.claude.com/docs/en/prompt-caching (§ Subagents and the cache, § Which TTL each request gets, § Actions that invalidate the cache).
- **Quote**: "Its first request doesn't read the parent's cache, because the two prefixes differ, and it warms a cache of its own across its turns." — "Resumed subagents: when Claude resumes a subagent, the resumed run's first request can read the cache the original run warmed."
- **Kind**: vendor documentation.
- **Numbers**: subagent cache lifetime 5 minutes by default, settable to 1 hour through `subagentPromptCacheTtl`; fan-out hold up to 5 s. Switching model, top-level effort (except on Opus 5.5 and later with an API key or subscription) or fast mode causes an uncached turn.
- **Strength**: strong for the mechanism — the documentation describes the system the developer agent runs in; it gives no latency figures.
- **Contradicted by**: none found.

### F17 — Claude Code: a subagent starts from an empty context, and phases that share context belong in one conversation

- **Claim**: A non-fork subagent sees only its own system prompt, the delegation message, CLAUDE.md files and a git-status snapshot. The documentation places latency-sensitive work, and phases that share context such as planning, implementation and testing, in the main conversation; a finished subagent can be resumed with its full history.
- **Source**: Claude Code docs, "Create custom subagents", https://code.claude.com/docs/en/sub-agents (§ Manage subagent context > What loads at startup; § Common patterns > Choose between subagents and main conversation; § Resume subagents; read to character 100,000 of 113,663).
- **Quote**: "Each subagent starts with a fresh, isolated context window. It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read." — "Multiple phases share significant context, such as planning, implementation, and testing" / "Latency matters. A subagent that isn't a fork starts fresh and may need time to gather context"
- **Kind**: vendor documentation.
- **Numbers**: none; "Resumed subagents retain their full conversation history, including all previous tool calls, results, and reasoning", and resumption goes through `SendMessage` with the agent ID.
- **Strength**: moderate — documents the mechanism; the advice on when to split is guidance without measurements.
- **Contradicted by**: none found.

### F18 — Anthropic's multi-agent research system bought quality on breadth-first research with about 15x chat tokens, and coding parallelizes less

- **Claim**: A lead agent with parallel subagents outperformed a single agent by 90.2% on an internal research eval, using about 15x the tokens of a chat. Parallel subagents and parallel tool calls cut research time by up to 90%, and the authors judge coding to have fewer truly parallel parts.
- **Source**: Anthropic, "How we built our multi-agent research system", engineering blog, https://www.anthropic.com/engineering/multi-agent-research-system (§ Benefits of a multi-agent system; § Prompt engineering and evaluations for research agents; § Production reliability and engineering challenges).
- **Quote**: "multi-agent systems use about 15× more tokens than chats" — "most coding tasks involve fewer truly parallelizable tasks than research"
- **Kind**: industrial measurement.
- **Numbers**: Opus 4 lead with Sonnet 4 subagents vs single-agent Opus 4: +90.2% on the internal research eval (n not stated). Agents use about 4x chat tokens; token usage alone explains 80% of BrowseComp variance. The lead spins up "3-5 subagents in parallel rather than serially" and subagents "use 3+ tools in parallel", cutting research time by up to 90%. Synchronous subagent execution "creates bottlenecks".
- **Strength**: moderate — internal eval with unstated n; the domain is research, not code.
- **Contradicted by**: F19 for coding (multi-agent below single agent on SWE-bench Verified); consistent with the article's own coding caveat.

### F19 — On SWE-bench Verified every multi-agent architecture scored below a single agent and took more turns

- **Claim**: Across 260 configurations, multi-agent coordination helped on decomposable tasks but degraded sequential ones. On SWE-bench Verified all multi-agent architectures scored below the single agent, and a single agent above about 45% accuracy saw negative returns from added agents.
- **Source**: Kim, Gu, Park, et al., "Towards a Science of Scaling Agent Systems", arXiv:2512.08296 v3, 2026, https://arxiv.org/abs/2512.08296 (HTML v3: §1, §4.2, §4.3, §4.4, Table 5; read to character 100,000 of 190,814).
- **Quote**: "all multi-agent variants universally degrade performance on tasks requiring sequential constraint satisfaction" (§1) — "tasks where single-agent performance already exceeds 45% accuracy experience negative returns from additional agents" (§1)
- **Kind**: controlled experiment.
- **Numbers**: 6 benchmarks, including SWE-bench Verified and Terminal-Bench; GPT-5, Gemini 2.x and Claude Sonnet 3.7/4/4.5 families. SWE-bench Verified: single-agent mean 0.522, multi-agent −2.1% (Hybrid) to −14.9% (Independent). Turns (Table 5, not broken out by benchmark in the part read): single agent 7.2, Independent 11.4, Decentralized 26.1, Centralized 27.7, Hybrid 44.3. Finance-Agent +80.8%; PlanCraft −39% to −70%. Trace-level error amplification 17.2x (Independent) vs 4.4x (Centralized), main effect not significant (p = 0.658).
- **Strength**: moderate to strong — broad controlled grid with a coding benchmark; preprint, and some interaction effects are not significant.
- **Contradicted by**: F18 for research tasks; none found for coding.

### F20 — Multi-agent systems show minimal gains on popular benchmarks, and their failures cluster in design, inter-agent misalignment and verification

- **Claim**: Annotated traces from 7 multi-agent frameworks show that gains over simpler systems are often minimal. The failures fall into 14 modes in 3 categories, one of which is inter-agent misalignment.
- **Source**: Cemri, Pan, Yang, et al., "Why Do Multi-Agent LLM Systems Fail?", arXiv:2503.13657 v3, 2025, https://arxiv.org/abs/2503.13657 (abstract only).
- **Quote**: "Despite enthusiasm for Multi-Agent LLM Systems (MAS), their performance gains on popular benchmarks are often minimal." — "This process identifies 14 unique modes, clustered into 3 categories: (i) system design issues, (ii) inter-agent misalignment, and (iii) task verification."
- **Kind**: observational study.
- **Numbers**: 1600+ annotated traces, 7 frameworks, taxonomy built on 150 traces with kappa = 0.88; tasks include coding; models GPT-4, Claude 3, Qwen2.5, CodeLlama.
- **Strength**: moderate — systematic taxonomy with high agreement; it describes failures and measures no latency or cost.
- **Contradicted by**: F18 (research tasks).

### F21 — The advantage of multi-agent over single-agent systems shrinks as models improve

- **Claim**: An empirical comparison across agentic applications found the benefit of multi-agent over single-agent systems diminishing with stronger models. A cascade that routes requests between the two improved accuracy and cut cost.
- **Source**: Gao, Li, Liu, Yu, Wang, Lin, Lai, "Single-agent or Multi-agent Systems? Why Not Both", arXiv:2505.18286 v1, 2025, https://arxiv.org/abs/2505.18286 (abstract only).
- **Quote**: "We find that the benefits of MAS over SAS diminish as LLM capabilities improve, and we propose efficient mechanisms to pinpoint the error-prone agent in MAS."
- **Kind**: controlled experiment.
- **Numbers**: the hybrid cascade gives +1.1–12% accuracy and up to 20% lower deployment cost; the baseline figures are not in the abstract.
- **Strength**: weak to moderate — abstract only; the applications and n are not seen.
- **Contradicted by**: none found.

### F22 — Cognition: split agents make conflicting implicit decisions; a single-threaded agent is the simplest safe design

- **Claim**: Sub-agents that receive only a task message, not the full trace, make conflicting implicit decisions. The author recommends a single-threaded linear agent and describes Claude Code's subagents as answering questions rather than writing code.
- **Source**: Walden Yan (Cognition), "Don't Build Multi-Agents", blog, 12 Jun 2025, https://cognition.com/blog/dont-build-multi-agents (§ Principles of Context Engineering; § A Theory of Building Long-running Agents; § Applying the Principles).
- **Quote**: "Actions carry implicit decisions, and conflicting decisions carry bad results" — "The simplest way to follow the principles is to just use a single-threaded linear agent."
- **Kind**: practitioner guidance.
- **Numbers**: none; the evidence is a constructed Flappy Bird example.
- **Strength**: weak — argument and example, no measurement.
- **Contradicted by**: F18 for breadth-first research.

### F23 — Claude Code: agent teams use about 7x the tokens of a standard session, and every spawn prompt adds to each agent's starting context

- **Claim**: Each teammate or subagent runs its own context window and sends its own requests. Token use scales with the number of agents and their run time, and spawn prompts add to every agent's starting context.
- **Source**: Claude Code docs, "Manage costs effectively", https://code.claude.com/docs/en/costs (§ Agent team token costs; § Manage agent team costs; § Delegate verbose operations to subagents).
- **Quote**: "Agent teams use approximately 7x more tokens than standard sessions when teammates run in plan mode, because each teammate maintains its own context window and runs as a separate Claude instance."
- **Kind**: vendor documentation.
- **Numbers**: about 7x tokens (agent teams in plan mode); method not stated.
- **Strength**: moderate — vendor figure for its own product, without method.
- **Contradicted by**: none found.

### F24 — Letting the lead agent keep working while subagents run lowered average time to completion on coding tasks

- **Claim**: When the tool that starts a subagent returns at once and the lead may continue, average time to completion on coding tasks fell at similar quality, tokens and cost. The savings came from the runs where the lead did other work while it waited.
- **Source**: Anthropic, "Prompting Claude Fable 5.1", Claude Platform docs, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1 (§ Let the lead agent keep working while subagents run).
- **Quote**: "On coding tasks, letting the lead continue while subagents run lowers average time to completion at similar quality, token usage, and cost." — "The time savings come from the runs where it carries on with other work."
- **Kind**: vendor documentation (reports internal testing).
- **Numbers**: none published.
- **Strength**: weak to moderate — unquantified, model-specific; it is the agent-level analogue of F27–F30.
- **Contradicted by**: none found.

### F25 — Opus 5.5 paces itself to an elapsed-time signal, and a time budget made small agent teams finish sooner at comparable quality

- **Claim**: When the harness appends elapsed time against a budget to each message, Opus 5.5 paces its work. Small agent teams on research tasks then finished sooner than a single agent at comparable answer quality.
- **Source**: Anthropic, "Prompting Claude Opus 5.5", Claude Platform docs, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 (§ Time signals for multiagent harnesses).
- **Quote**: "Teams given a budget kept answer quality comparable to the single agent's while finishing considerably sooner." — "Also check answer quality on your own tasks, because under time pressure the model might search and verify a little less."
- **Kind**: vendor documentation (reports internal testing).
- **Numbers**: none; the example signal is `elapsed 340s / 1200s`.
- **Strength**: weak — research tasks, multi-agent setting, no figures.
- **Contradicted by**: F26 in part (disclosing a token budget to single coding agents never helped resolution).

### F26 — Telling a coding agent its token budget did not help; enforcing a cap cut resolution by 20 points

- **Claim**: In a placebo-controlled factorial experiment on program repair, enforcing a token cap cut tokens per resolved task about twelvefold but lowered resolution by 20 points. Disclosing the budget to the agent never helped beyond what an unrelated sentence did.
- **Source**: Nabi, Alam, Hassan, et al., "Does Your Agent Need to Know Its Budget? A Placebo-Controlled Experiment on LLM Coding Agents", arXiv:2611.21614 v1, 2026, https://arxiv.org/abs/2611.21614 (abstract only).
- **Quote**: "Enforcing a calibrated cap reduced task resolution by 20.0 percentage points while reducing tokens per resolved task roughly twelvefold." — "Disclosing the enforced budget never helped: the placebo-controlled risk difference was -2.8 pp (95% CI [-6.2, +0.7]) at the medium cap"
- **Kind**: controlled experiment.
- **Numbers**: 5,835 runs, two open models, two program-repair benchmarks, three cap levels; disclosure −2.8 pp (medium cap) and −4.2 pp [−8.1, −0.2] (tight cap); an unrelated sentence +7.2 pp [+4.0, +10.5] over silent enforcement.
- **Strength**: moderate — preregistered-style protocol with placebo and intervals; open models only, token budget rather than time, abstract only.
- **Contradicted by**: F25 in part (different budget kind, models and task type).

### F27 — Speculating the next action with a faster model cut agent latency by up to 20%

- **Claim**: Predicting likely next actions with a faster model and executing them in parallel, committing only on a match, reached up to 55% prediction accuracy and up to 20% lower latency.
- **Source**: Ye, Ahuja, Liargkovas, Lu, Kaffes, Peng, "Speculative Actions: A Lossless Framework for Faster Agentic Systems", arXiv:2510.04371 v2, 2026, https://arxiv.org/abs/2510.04371 (abstract only).
- **Quote**: "Across domains, we achieve up to 55% next-action prediction accuracy, translating into up to 20% latency reductions."
- **Kind**: controlled experiment.
- **Numbers**: gaming, e-commerce and web search environments; up to 55% accuracy; up to 20% latency reduction; cost grows with speculative breadth.
- **Strength**: weak to moderate — abstract only; no coding environment; it requires harness control.
- **Contradicted by**: none found.

### F28 — Speculative tool execution during generation cut task completion time by 43.5% across workloads including coding

- **Claim**: A serving system that predicts concrete tool calls from recurring patterns and runs them while the model is still generating cut average task completion time by 43.5% across deep-research, coding and scientific-agent workloads.
- **Source**: Sui, Zhao, Ma, et al., "Parallelizing Tool Execution and LLM Generation for Low-Latency Agent Serving" (PASTE), arXiv:2603.18897 v3, 2026, https://arxiv.org/abs/2603.18897 (abstract only).
- **Quote**: "Across deep research, coding, and scientific-agent workloads, PASTE reduces average task completion time by 43.5% and lowers observed tool latency by 1.8x."
- **Kind**: controlled experiment.
- **Numbers**: −43.5% average task completion time; 1.8x lower observed tool latency; models and n not in the abstract.
- **Strength**: weak to moderate — abstract only; it needs the serving stack.
- **Contradicted by**: none found.

### F29 — A forked probe predicting the tool name let tool execution overlap reasoning, cutting GAIA P95 latency by 18% at equal accuracy

- **Claim**: Tool waits took 16–37% of wall time in the authors' workloads. Forking a probe at the start of generation predicted the next tool name with 74.6–99.6% accuracy, and dispatching it early cut P95 latency by 18% with accuracy within 1 point.
- **Source**: Bai, Lv, Zheng, Lu, Shu, "SPORK: Self-Speculative Forking to Accelerate Agentic LLM Inference", arXiv:2607.03333 v1, 2026, https://arxiv.org/abs/2607.03333 (abstract only).
- **Quote**: "This wait consumes 16-37% of wall time in our workloads and 35-61% in prior reports." — "On real-tool benchmarks, SPORK cuts Qwen3-32B's GAIA P95 by 18% (131.9 to 108.1 s)"
- **Kind**: controlled experiment.
- **Numbers**: Qwen3-32B, five benchmarks; tool-name prediction 74.6–99.6%; GAIA P95 131.9 s → 108.1 s; accuracy "within 1 pp of baseline or better wherever measured".
- **Strength**: weak to moderate — abstract only, open models, serving-level control required.
- **Contradicted by**: none found.

### F30 — Asynchronous function calling cut end-to-end latency by 1.6–5.4x on BFCL tasks

- **Claim**: Letting the model keep generating while calls run, with an interrupt when results return, cut end-to-end task latency by 1.6–5.4x against synchronous calling. It needed fine-tuning for the interrupt protocol.
- **Source**: Gim, Lee, Zhong, "Asynchronous LLM Function Calling" (AsyncLM), arXiv:2412.07017 v1, 2024, https://arxiv.org/abs/2412.07017 (abstract only).
- **Quote**: "We demonstrate that AsyncLM can reduce end-to-end task completion latency from 1.6x-5.4x compared to synchronous function calling on a set of benchmark tasks in the Berkeley function calling leaderboard (BFCL)."
- **Kind**: controlled experiment.
- **Numbers**: 1.6–5.4x on BFCL tasks; accuracy and models not in the abstract.
- **Strength**: weak to moderate — abstract only; it needs a fine-tuned model and inference changes.
- **Contradicted by**: none found.

### F31 — In agentic coding most tokens are input, usage varies about 2x between runs, and more tokens do not buy accuracy

- **Claim**: Across up to twelve frontier models and two coding-agent harnesses, input tokens, not output, account for most consumption. The costliest run of a task typically uses twice the tokens of the cheapest, higher usage does not guarantee accuracy, and the harness can change consumption several-fold.
- **Source**: Bai, Huang, Zeng, Wang, Sun, Chang, Mihalcea, Brynjolfsson, Pentland, Pei, "How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks", arXiv:2604.22750 v4, 2026, https://arxiv.org/abs/2604.22750 (abstract only).
- **Quote**: "input tokens rather than output tokens accounting for most of the consumption." — "the most expensive run typically consumes twice as many tokens as the cheapest, and higher usage does not guarantee higher accuracy."
- **Kind**: observational study.
- **Numbers**: up to 12 models, 2 harnesses, 4 environments, repeated runs; similarly accurate models differ up to 3x in tokens; pre-execution budget alerts avoid about 31% of execution cost.
- **Strength**: moderate — multi-model with repeats; abstract only, so the input share and phase split are unseen.
- **Contradicted by**: none found; consistent with F1 (cached input 97.4% of tokens).

### F32 — Concise tool responses used about a third of the tokens, and Claude Code caps tool responses at 25,000 tokens

- **Claim**: Letting the agent request concise rather than detailed tool output cut a response from 206 to 72 tokens. Claude Code caps tool responses at 25,000 tokens, and Anthropic advises tools that consolidate several operations into one call.
- **Source**: Anthropic, "Writing effective tools for agents — with agents", engineering blog, https://www.anthropic.com/engineering/writing-tools-for-agents (§ Returning meaningful context from your tools; § Optimizing tool responses for token efficiency; § Choosing the right tools for agents).
- **Quote**: "In this example, we use ~⅓ of the tokens with "concise" tool responses." — "For Claude Code, we restrict tool responses to 25,000 tokens by default."
- **Kind**: practitioner guidance.
- **Numbers**: 206 vs 72 tokens in one example; 25,000-token default cap.
- **Strength**: weak — a single illustrative example.
- **Contradicted by**: none found.

### F33 — Anthropic describes subagent summaries as often 1,000–2,000 tokens over tens of thousands explored

- **Claim**: In Anthropic's sub-agent pattern, each subagent may spend tens of thousands of tokens exploring and returns a condensed summary, often 1,000–2,000 tokens.
- **Source**: Anthropic, "Effective context engineering for AI agents", engineering blog, https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (§ Context engineering for long-horizon tasks > Sub-agent architectures).
- **Quote**: "Each subagent might explore extensively, using tens of thousands of tokens or more, but returns only a condensed, distilled summary of its work (often 1,000-2,000 tokens)."
- **Kind**: practitioner guidance.
- **Numbers**: 1,000–2,000 tokens per returned summary, descriptive rather than tested.
- **Strength**: weak — describes a practice and tests no optimum; the developer agent's reports sit inside this range, so the source neither supports nor refutes shortening them.
- **Contradicted by**: none found.

## Candidate rules

1. Reads, searches and listings the agent knows it needs before its next decision go out as parallel tool calls in one message, so the transcript shows no run of two or more consecutive single-call requests whose calls are independent read-only operations (rests on F1, F2, F4, F5, F7).
2. The developer agent's prompt carries the batching instruction "First privately list what you need next; then request every item that doesn't depend on another's result in this one response", and the mean number of tool calls per request in its transcripts is compared before and after the instruction is added (rests on F2, F3, F1).
3. A parallel batch holds only independent calls: no call in it reads a path or result that another call in the same batch writes, and an edit is never batched with the read it depends on (rests on F2, F1).
4. The breadth of a batch follows what the agent still needs, so the transcript shows no call that repeats a read or search an earlier call in the run already returned unchanged (rests on F5).
5. Independent shell steps the agent will run anyway, such as a build and a linter or several searches, go out as one composed Bash call or one parallel batch, not as one request each (rests on F8, F10, F1).
6. The whole-suite run, and any other long command whose result the next step does not need, starts in the background, and the transcript shows the agent doing independent work, such as drafting the report sections that do not depend on the result, before it reads the result (rests on F24, F28, F29, F30, F1).
7. The design and the implementation of one change run in one agent context: the implementation dispatch resumes the design agent through `SendMessage` with its agent ID, or forks it, instead of starting a second cold agent that re-reads the prompt and the brief (rests on F16, F17, F19, F22).
8. The dispatching skill gives one change exactly one writing agent and never splits a sequential change among agents, which the dispatch log shows as one writer per change (rests on F18, F19, F20, F21, F22).
9. The report follows a fixed shape whose length limit is stated in sentences or table rows per section; it points to `path:line` instead of reproducing code or the diff, and its output token count stays under a cap the dispatch states (rests on F8, F9, F10, F11, F33).
10. An existing file is changed through targeted `Edit` calls, and a `Write` that replaces an existing file appears in the transcript only when most of that file changes (rests on F13).
11. The dispatch fixes model, effort and speed for the whole run and the agent never switches them mid-run; effort stays at the Opus 5.5 default `medium` unless an eval on the project's own tasks shows a quality gain at a higher level (rests on F10, F12, F15, F16).
12. Fast mode is turned on only for a dispatch an operator is waiting on, and then from the run's first request, which the response's `usage.speed` field shows on every request of that run (rests on F14, F16).
13. Agents of a fan-out that share a prefix start through a workflow fan-out or after the first agent's first response, so their first requests report cache reads rather than cache writes (rests on F15, F16).
14. Test and build output enters the context filtered to failures and a bounded tail, so no tool result in the transcript exceeds a token cap the agent prompt states (rests on F31, F32, F1).
15. The dispatch states no time or token budget to the agent until a test on the project's own tasks shows that the budget shortens runs at equal quality (rests on F25, F26).

## Not opened

- Parts of long pages beyond what the fetch tool returned: the Anthropic prompt-caching docs past character 100,000 of 156,791, where the "up to 85%" figure did not appear in the part read; the Claude Code subagents page past character 100,000 of 113,663; the LLMCompiler HTML past character 100,000 of 116,709; the HTML of arXiv:2512.08296 past character 100,000 of 190,814.
- Full texts of papers read as abstract only: arXiv:2503.13657, 2505.18286, 2510.04371, 2603.18897, 2607.03333, 2412.07017, 2604.22750, 2611.21614, 2401.05618.
- Seen only as search results and not opened: SWE-Effi (arXiv:2509.09853), Interactive Speculative Planning (arXiv:2410.00079), LLM-Tool Compiler (arXiv:2405.17438), TomasuLLM (arXiv:2609.38201), E-Bench (arXiv:2607.23722), "Optimizing Agentic Language Model Inference via Speculative Tool Calls" beyond its abstract (arXiv:2512.15834, whose abstract gives only "several hundred tokens per second" throughput gains), Anthropic's "Prompting Claude Opus 5" page, and Anthropic's pricing page with the standard Opus 5.5 rates.
- No source opened in this run publishes a measured time to first token or per-request overhead for Opus 5.5, so per-request overhead has no external figure here.
