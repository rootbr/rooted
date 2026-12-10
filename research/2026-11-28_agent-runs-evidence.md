# What published sources say for each rule of the agent-runs skill

The rules of the skill `orchestrating-agent-runs` come from their owner's own runs of agents, which are not published. This note holds what was found for each rule in published sources: the documentation of Claude Code, of the Claude API and of GitHub Actions, engineering texts and a standard of named issuers, and papers. Every source was fetched, saved as text and read first-hand, and every quotation below was found again in the saved text by a script, apart from the sources of X-16, G-07 and L-17.

The search ran in two passes. The first opened the twenty sources an earlier draft of the rules cited, statement by statement: of 79 attributions, 18 stood as worded, 60 said less than the statement attributed to them, and one was not found. The second searched for the rules no source had been named for. No source states a rule of the skill whole except the one recorded as a norm; the others say part of a rule, say it under narrower conditions, or test a neighbouring question. So a rule stands in the skill as its owner's decision, and what a source shows stands beside the rule's hypothesis, where it supports nothing.

A later comparison of the skill with its owner's own found practices the first table lacked: the handover layer of a long run and twenty-two further rules. For these no new search of papers was run. The documentation of Claude Code was read again as served in November 2026, and a rule whose source card the two passes had covered keeps what they found.

For three rules, X-16, G-07 and L-17, the sources are reader studies, norms and one benchmark of models that the research report `research/2026-12-10_pictures-and-colour-evidence.md` gathered, and each stands under its rule with the report's row, class and fit. This note saved no text of them: their quotations are as that report's run read them, by the full text or the abstract each entry names, and an entry without a quotation gives that report's reading of its figures.

The table has 123 rules, 102 of them with a hypothesis, and 107 distinct source addresses. For 6 rules a published test comes near the rule; each is named under its rule with the difference between its conditions and the rule's.

The pages of product documentation carry no date of their own; they are quoted as served in November 2026, and GitHub's page under G-07 as served in December 2026.

## Code or agent

### C-01

Keep a stored mark for each input source, such as the last message, commit or item read, and advance it only after the run completes, so the next run reads only the units newer than the mark.

No published source was found that bears on this rule's own point.

### C-02

Parse and prepare an agent's input records with a command that writes them as ready files; the agent works only from those files.

- **Anthropic Engineering, engineering blog, Published Nov 4, 2025** — `https://www.anthropic.com/engineering/code-execution-with-mcp`, Code execution with MCP: Building more efficient agents > Benefits of code execution with MCP > State persistence and skills
  > Agents can also persist their own code as reusable functions. Once an agent develops working code for a task, it can save that implementation for future use:

  States that code execution with filesystem access lets agents maintain state across operations, writing intermediate results to files so that they can resume work and track progress, and that an agent that develops working code for a task can save it as a reusable function for later executions, shown as a function saveSheetAsCsv that fetches a sheet, writes it as a CSV file and returns the file's path. It bears on the claim by describing records fetched and kept in files by code that an earlier execution of the agent wrote, where the claim's command prepares the records before the agent starts. The section's closing note names reduced token costs and lower latency among the benefits of code execution, to be weighed against implementation costs that direct tool calls avoid, which points the way of the time and token halves without a measure, and the passage is silent on agent calls and on records missing or misparsed. Conditions: Agents that call MCP tools by writing code in an execution environment with filesystem access, the code written by the agent, no measure of time, calls or tokens. The post says running agent-generated code needs a secure environment with sandboxing, resource limits and monitoring, whose operational overhead and security considerations direct tool calls avoid.

- **Anthropic Engineering, engineering blog, Published Dec 19, 2024; carries a later note that much of its tooling landscape has changed since December 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, Building effective agents > What are agents?, and the next section, When (and when not) to use agents
  > Workflows are systems where LLMs and tools are orchestrated through predefined code paths.

  Defines workflows as systems where LLMs and tools are orchestrated through predefined code paths, and agents as systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks. It bears on the claim by naming the predefined code path the command belongs to, a definition without a comparison, and the passage is silent on time, agent calls, tokens and records lost. The post's next section bears both ways without a test: agentic systems often trade latency and cost for better task performance. Conditions: General guidance on agentic systems, December 2024, with a later note that much of the tooling landscape it describes has changed since. The statement on latency and cost stands under When (and when not) to use agents, which compares agentic systems with simpler solutions, not code with an agent, and holds workflows for predictability and consistency on well-defined tasks and agents for flexibility and model-driven decision-making at scale. No test.

### C-03

Before any agent sees a window of inputs, drop by script every unit that carries no signal, such as duplicates, items already recorded and text that only repeats a template.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs.md`, Manage costs effectively > Reduce token usage > Offload processing to hooks and skills
  > Custom [hooks](https://code.claude.com/docs/en/hooks.md) can preprocess data before Claude sees it. Instead of Claude reading a 10,000-line log file to find errors, a hook can grep for `ERROR` and return only matching lines, reducing context from tens of thousands of tokens to hundreds.

  States that custom hooks can preprocess data before Claude sees it: in place of Claude reading a 10,000-line log file to find errors, a hook can grep for ERROR and return only the matching lines, reducing context from tens of thousands of tokens to hundreds. It bears on the claim by pointing the way of its token half, by an example without a reported run, and is silent on findings lost and on duplicates, recorded items or template text. Conditions: Hooks of a Claude Code session, as served in November 2026. The figures are the page's example, not a measured run.

- **Anthropic Engineering, engineering blog, Published Nov 4, 2025** — `https://www.anthropic.com/engineering/code-execution-with-mcp`, Code execution with MCP: Building more efficient agents > Benefits of code execution with MCP > Context efficient tool results
  > When working with large datasets, agents can filter and transform results in code before returning them.

  States that when working with large datasets agents can filter and transform results in code before returning them, shown on a 10,000-row spreadsheet filtered in code to its pending orders, of which the code logs the count and the first five rows, so that the agent sees five rows in place of 10,000. It bears on the claim by pointing the way of its token half, by an illustration without a measure, and is silent on findings lost and on duplicates, recorded items or template text. Conditions: Agents that call MCP tools by writing code in an execution environment, the filter written by the agent for its task. The post says running agent-generated code needs a secure environment with sandboxing, resource limits and monitoring, whose operational overhead direct tool calls avoid.

### C-04

Cap each raw input an agent receives, such as a diff at 40,000 characters, and when it runs over, cut the largest files first.

- **Anthropic Engineering, engineering blog, Published Sep 11, 2025** — `https://www.anthropic.com/engineering/writing-tools-for-agents`, Writing effective tools for agents — with agents > Principles for writing effective tools > Optimizing tool responses for token efficiency
  > We suggest implementing some combination of pagination, range selection, filtering, and/or truncation with sensible default parameter values for any tool responses that could use up lots of context. For Claude Code, we restrict tool responses to 25,000 tokens by default.

  Suggests some combination of pagination, range selection, filtering and/or truncation with sensible default parameter values for any tool responses that could use up lots of context, and states that Claude Code restricts tool responses to 25,000 tokens by default. It bears on the claim's token half by suggesting truncation, among pagination, range selection and filtering, with sensible defaults for any response that could use up lots of context, as a suggestion without a test, and is silent on defects found and on which part of an input to cut. Conditions: Responses of tools written for agents, September 2025. The post adds that a tool that truncates should steer agents with helpful instructions, such as many small and targeted searches in place of one broad search, and expects the effective context length of agents to grow over time while the need for context-efficient tools remains. 25,000 tokens is a product default, not a tested size.

- **Chroma Research, technical report, Chroma Technical Report, July 14, 2025** — `https://www.trychroma.com/research/context-rot`, Context Rot: How Increasing Input Tokens Impacts LLM Performance > LongMemEval > Results
  > Across all models, we see significantly higher performance on focused prompts compared to full prompts.

  On 306 LongMemEval prompts averaging about 113k tokens, mostly content irrelevant to the question and sometimes distractors, every model tested showed significantly higher performance on focused prompts of about 300 tokens that hold only the relevant parts, outputs judged by GPT-4.1 as an aligned LLM judge with over 99% alignment to human judgment. It bears on the claim's defect half where a cut removes only irrelevant text, and is silent on a cut that removes relevant text, as cutting a diff's largest files may, and on code review. Its token figures are the lengths of the two inputs, not a cost measured. Conditions: Question answering over chat histories, the knowledge-update, temporal-reasoning and multi-session tasks of LongMemEval_s, manually cleaned of 38 prompts too ambiguous or unanswerable, models of July 2025. The Claude models show the largest gap, which the report ascribes largely to abstentions under ambiguity. With thinking enabled both conditions gain and a gap remains. Not code review, and the full prompts carry irrelevant text the focused ones drop.

- **Anthropic Engineering, engineering blog, Published Sep 29, 2025** — `https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents`, Effective context engineering for AI agents > Why context engineering is important to building capable agents
  > Studies on needle-in-a-haystack style benchmarking have uncovered the concept of context rot: as the number of tokens in the context window increases, the model’s ability to accurately recall information from that context decreases. While some models exhibit more gentle degradation than others, this characteristic emerges across all models. Context, therefore, must be treated as a finite resource with diminishing marginal returns.

  States that studies on needle-in-a-haystack style benchmarking have uncovered context rot: as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases, more gently in some models, across all of them, so that context must be treated as a finite resource with diminishing marginal returns. It bears on the claim by pointing the way of keeping an input small, as an account of others' studies, and is silent on which part to cut and on defects found. Conditions: Needle-in-a-haystack style benchmarks as the post reports them, September 2025. No test of its own.

### C-05

Let a script settle every item it can decide (a link by literal id or best word match, a class by a rule, a measurable limit on generated text) and give agents only the rest, with an index narrowed to those items.

- **Anthropic Engineering, engineering blog, Published Dec 19, 2024; carries a later note that much of its tooling landscape has changed since December 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, Building effective agents > Building blocks, workflows, and agents > Workflow: Routing
  > Routing works well for complex tasks where there are distinct categories that are better handled separately, and where classification can be handled accurately, either by an LLM or a more traditional classification model/algorithm.

  States that routing works well for complex tasks with distinct categories better handled separately, where classification can be handled accurately, either by an LLM or by a more traditional classification model or algorithm. It bears on the claim's first half by admitting classification by a traditional algorithm on the condition that it is accurate, the condition the claim's agreement measure tests, without a test. Its example of routing easy questions to smaller, cost-efficient models splits items by cost between models, not between a script and agents, and the passage is silent on a measure of tokens, agent calls or agreement and on a narrowed index. Conditions: General guidance on agentic workflows, December 2024, with a later note that much of the tooling landscape it describes has changed since. Its examples route customer queries to different processes and easy questions to smaller models. No test.

- **Anthropic Engineering, engineering blog, Published Nov 4, 2025** — `https://www.anthropic.com/engineering/code-execution-with-mcp`, Code execution with MCP: Building more efficient agents > Benefits of code execution with MCP > Context efficient tool results
  > The agent sees five rows instead of 10,000. Similar patterns work for aggregations, joins across multiple data sources, or extracting specific fields—all without bloating the context window.

  States that with code execution the agent sees five rows of a 10,000-row spreadsheet in place of all of them, and that similar patterns work for aggregations, joins across multiple data sources or extracting specific fields, all without bloating the context window. It bears on the token measure of both halves of the claim, the model seeing only what code selected from the data, by an illustration without a measure, and is silent on agent calls, on agreement with a reference, on literal ids and word matches and on an index narrowed by shared words. Conditions: Agents that call MCP tools by writing code in an execution environment, an illustration, not a measured comparison. The post says running agent-generated code needs a sandboxed, monitored environment whose operational overhead direct tool calls avoid.

- **Anthropic Engineering, engineering blog, Published Dec 19, 2024; carries a later note that much of its tooling landscape has changed since December 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, Building effective agents > Building blocks, workflows, and agents > Workflow: Prompt chaining
  > Prompt chaining decomposes a task into a sequence of steps, where each LLM call processes the output of the previous one. You can add programmatic checks (see "gate" in the diagram below) on any intermediate steps to ensure that the process is still on track.

  States that programmatic checks, a gate, can be added on any intermediate step of a prompt chain, where each LLM call processes the output of the previous one, to ensure that the process is still on track. It bears on the claim by admitting a check in code between model calls, such as a measurable limit, without a test, and is silent on tokens, agent calls and agreement. Conditions: Prompt chains, which the post calls ideal where a task decomposes cleanly into fixed subtasks, trading latency for accuracy. General guidance of December 2024, no test.

- **Anthropic Engineering, engineering blog, Published Nov 4, 2025** — `https://www.anthropic.com/engineering/code-execution-with-mcp`, Code execution with MCP: Building more efficient agents > Benefits of code execution with MCP > More powerful and context-efficient control flow
  > Additionally, being able to write out a conditional tree that gets executed also saves on "time to first token" latency: rather than having to wait for a model to evaluate an if-statement, the agent can let the code execution environment do this.

  States that a conditional tree written out and executed in code saves time-to-first-token latency, the code execution environment evaluating an if-statement in place of the model. It bears on the claim by pointing the way of a decision taken by code, by an illustration of latency without a measure, and is silent on tokens, agent calls, agreement and on sending agents only the items code leaves. Conditions: Agents that call MCP tools by writing code in an execution environment. No measured comparison.

### C-06

Once tests or other finished artefacts exist, run them by script, spread over the available environments into one log, and wait on outside jobs such as CI or a deploy with a background command that notifies on completion.

- **Anthropic Engineering, engineering blog, Published Dec 19, 2024; carries a later note that much of its tooling landscape has changed since December 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, Building effective agents > Building blocks, workflows, and agents > Workflow: Prompt chaining
  > Prompt chaining decomposes a task into a sequence of steps, where each LLM call processes the output of the previous one. You can add programmatic checks (see "gate" in the diagram below) on any intermediate steps to ensure that the process is still on track.

  States that programmatic checks, a gate, can be added on any intermediate step of a prompt chain, where each LLM call processes the output of the previous one, to ensure that the process is still on track. It bears on the claim by admitting a check run by code between model calls, without a test. The latency it names is that of a chain of easier LLM calls traded for accuracy, not that of a scripted step, and the passage is silent on tokens and verdicts, on running tests across environments into one log and on waiting in the background. Conditions: Prompt chains, which the post calls ideal where a task decomposes cleanly into fixed subtasks, trading latency for accuracy. General guidance of December 2024, no test.

- **Anthropic Engineering, engineering blog, Published Dec 19, 2024; carries a later note that much of its tooling landscape has changed since December 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, Building effective agents > What are agents?, and the next section, When (and when not) to use agents
  > Workflows are systems where LLMs and tools are orchestrated through predefined code paths.

  Defines workflows as systems where LLMs and tools are orchestrated through predefined code paths, and agents as systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks. It bears on the claim by naming the predefined code path a scripted run belongs to, a definition without a comparison, and the passage is silent on time, tokens, verdicts and waiting. The post's next section bears both ways without a test: agentic systems often trade latency and cost for better task performance. Conditions: General guidance on agentic systems, December 2024, with a later note that much of the tooling landscape it describes has changed since. The statement on latency and cost stands under When (and when not) to use agents, which compares agentic systems with simpler solutions, not code with an agent, and holds workflows for predictability and consistency on well-defined tasks and agents for flexibility and model-driven decision-making at scale. No test.

### C-07

Keep a run's state in the script: record each finished step as a compact summary with the path of its result file, and give an agent that needs a step's result that file's path.

- **Anthropic Engineering, engineering blog, Published Nov 4, 2025** — `https://www.anthropic.com/engineering/code-execution-with-mcp`, Code execution with MCP: Building more efficient agents > Benefits of code execution with MCP > Privacy-preserving operations
  > When agents use code execution with MCP, intermediate results stay in the execution environment by default. This way, the agent only sees what you explicitly log or return, meaning data you don't wish to share with the model can flow through your workflow without ever entering the model's context.

  States that when agents use code execution with MCP, intermediate results stay in the execution environment by default and the agent sees only what is explicitly logged or returned, so data not meant for the model can flow through the workflow without entering its context. It bears on the claim's token half by its mechanism, data that stays in the execution environment never entering the model's context, said of privacy and without a token measure, and the passage is silent on the agreement of a step's result with a reference, on a run's state and on per-step summaries with result-file paths. Conditions: Agents that call MCP tools by writing code in an execution environment, the data being tool results kept from the model for privacy, which the harness can also tokenize. Not a multi-step run's state.

### C-08

Do the bookkeeping between a run's rounds by script: record each result, apply the answers the operator has already given, perform the outward writes already consented to and print the arguments that resume the run.

- **Anthropic Engineering, engineering blog, Published Dec 19, 2024; carries a later note that much of its tooling landscape has changed since December 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, Building effective agents > Building blocks, workflows, and agents > Workflow: Parallelization
  > LLMs can sometimes work simultaneously on a task and have their outputs aggregated programmatically.

  States that LLMs can sometimes work simultaneously on a task and have their outputs aggregated programmatically, in two variations, sectioning a task into independent subtasks run in parallel and voting, the same task run multiple times for diverse outputs. It bears on the claim by admitting code that aggregates agents' outputs, as the recording of each result does, without a test. The speed it names comes from subtasks run in parallel, not from the aggregation by code, and the passage is silent on tokens and missing records, and on applying answers, outward writes and resume arguments. Conditions: General guidance on agentic workflows, December 2024, with a later note that much of the tooling landscape it describes has changed since. The post holds parallelization effective when subtasks can be parallelized for speed or when multiple perspectives or attempts are needed for higher-confidence results. No test.

- **Anthropic Engineering, engineering blog, Published Dec 19, 2024; carries a later note that much of its tooling landscape has changed since December 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, Building effective agents > What are agents?, and the next section, When (and when not) to use agents
  > Workflows are systems where LLMs and tools are orchestrated through predefined code paths.

  Defines workflows as systems where LLMs and tools are orchestrated through predefined code paths, and agents as systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks. It bears on the claim by naming the predefined code path the bookkeeping belongs to, a definition without a comparison, and the passage is silent on tokens, time and missing records. The post's next section bears both ways without a test: agentic systems often trade latency and cost for better task performance. Conditions: General guidance on agentic systems, December 2024, with a later note that much of the tooling landscape it describes has changed since. The statement on latency and cost stands under When (and when not) to use agents, which compares agentic systems with simpler solutions, not code with an agent, and holds workflows for predictability and consistency on well-defined tasks and agents for flexibility and model-driven decision-making at scale. No test.

### C-09

Have a script classify the diff of each fix, and let a fix that changes only comments, documentation or other text no build or test reads land without a re-run of the test environments; every other fix runs them.

- **Anthropic (Engineering), engineering article: Building effective agents, published Dec 19, 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, Building blocks, workflows, and agents, Workflow: Routing
  > Routing works well for complex tasks where there are distinct categories that are better handled separately, and where classification can be handled accurately, either by an LLM or a more traditional classification model/algorithm.

  The article says routing classifies an input and directs it to a specialized followup task, allowing separation of concerns, and that it works well for complex tasks with distinct categories better handled separately, where classification can be done accurately by an LLM or by a more traditional classification model or algorithm; without it, optimizing for one kind of input can hurt performance on other inputs. A neighbouring pattern: classify by an algorithm and send each class down its own path, which bears on the decision to class fixes in a script, not on the claim's count of suite failures; it is silent on tests, fixes and whether a text-only change can fail a suite. Conditions: A design pattern for LLM applications, not a test; the page carries a note that much of its tooling landscape has changed since December 2024.

- **Anthropic (Engineering), engineering article: Code execution with MCP, published Nov 4, 2025** — `https://www.anthropic.com/engineering/code-execution-with-mcp`, Benefits of code execution with MCP, More powerful and context-efficient control flow
  > Additionally, being able to write out a conditional tree that gets executed also saves on "time to first token" latency: rather than having to wait for a model to evaluate an if-statement, the agent can let the code execution environment do this.

  The article says an agent that writes a conditional tree executed by the code execution environment saves time-to-first-token latency, the model not having to evaluate the if-statement, and that loops, conditionals and error handling written in code are more efficient than alternating MCP tool calls and sleep commands through the agent loop. A neighbouring point: a condition decided in code takes no model turn, which bears on the decision that a script decides the class, not on the claim's failure count; it concerns an agent's code calling MCP tools, not test suites or diffs. Conditions: Agents that call MCP servers through code execution.

### C-10

Give code every step whose input and output can be stated formally and an agent only the judgement; a step that is mostly prose, or costs under about 1 % of the run on the path to publication, stays with its agent.

- **Anthropic (Engineering), engineering article: Building effective agents, published Dec 19, 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, Introduction, When (and when not) to use agents
  > When building applications with LLMs, we recommend finding the simplest solution possible, and only increasing complexity when needed. This might mean not building agentic systems at all.

  The article recommends finding the simplest solution possible and increasing complexity only when needed, which may mean building no agentic system at all, and says agentic systems often trade latency and cost for better task performance, and that for many applications optimizing single LLM calls with retrieval and in-context examples is usually enough. A neighbouring prescription that bears on the decision both ways: it names an agentic system as complexity to add only when needed, which cuts against keeping an agent step; the record reads a new script between a run and its published result as added complexity as well, which points the other way, though the article does not speak of scripts. It does not speak to the claim's share of tokens or count of defects, and is silent on a step's share of cost, on prose and on publication. Conditions: Advice for building LLM applications, not a test; the page carries a note that much of its tooling landscape has changed since December 2024.

## The brief

### B-01

Give any step that takes more than a tenth of a run's cost its own brief and call budget.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs.md`, Manage costs effectively > Why usage climbs in a long session, closing paragraph
  > To see what to change on a Pro, Max, Ultra, Team, or Enterprise plan, run [`/usage`](#plan-usage-breakdown) at the Claude Code prompt. Its breakdown recommends a change for behaviors behind 10% or more of your recent usage. Those behaviors include long context and cache misses.

  States that on a Pro, Max, Ultra, Team or Enterprise plan the /usage breakdown recommends a change for behaviors behind 10% or more of recent usage, which include long context and cache misses. It bears on the claim as a neighbouring choice of the same share, by which the product picks the behaviors worth changing, and is silent on briefs, call budgets and the tokens a change saves. Conditions: Plan usage of recent sessions on Pro, Max, Ultra, Team or Enterprise plans, as served in November 2026. The page sets 10% or more where the rule takes more than a tenth, a product's threshold for a recommendation, not a tested one.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents.md`, Create custom subagents > Configure subagents > Frontmatter reference, maxTurns row
  > Maximum number of agentic turns before the subagent stops. When the subagent reaches the limit, Claude Code returns its output marked as partial, and Claude can [resume it](#resume-subagents) to continue. The partial marking requires Claude Code v2.1.246 or later

  States that maxTurns is the maximum number of agentic turns before a subagent stops, and that at the limit Claude Code returns its output marked as partial, which Claude can resume to continue. It bears on the claim by naming a hard stop on turns beneath which a call budget written in a brief can sit, and is silent on briefs and on the tokens they save. Conditions: Custom subagents of Claude Code, as served in November 2026. The partial marking requires Claude Code v2.1.246 or later.

### B-02

A step's brief holds the rules that step applies and no others, its data inline, the result schema, lookup commands that read anything too large to inline by record, the write zone and the call budget.

- **Anthropic Engineering, engineering blog, Published Jun 13, 2025** — `https://www.anthropic.com/engineering/multi-agent-research-system`, How we built our multi-agent research system > Prompt engineering and evaluations for research agents > Teach the orchestrator how to delegate
  > Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries. Without detailed task descriptions, agents duplicate work, leave gaps, or fail to find necessary information.

  States that each subagent needs an objective, an output format, guidance on the tools and sources to use and clear task boundaries, and that without detailed task descriptions agents duplicate work, leave gaps or fail to find necessary information, as the team saw when short instructions led subagents to misinterpret the task or repeat each other's searches. It bears on the claim by pointing the way of its quality half, from its builders' observation without a measured comparison, and is silent on calls and tokens, inline data, lookup by record, a write zone and a call budget. Conditions: Anthropic's multi-agent research system, a lead agent delegating web research to subagents, June 2025. Observations of its builders, no reported comparison of prompts.

- **Anthropic Engineering, engineering blog, Published Jun 13, 2025** — `https://www.anthropic.com/engineering/multi-agent-research-system`, How we built our multi-agent research system > Prompt engineering and evaluations for research agents > Scale effort to query complexity
  > Agents struggle to judge appropriate effort for different tasks, so we embedded scaling rules in the prompts. Simple fact-finding requires just 1 agent with 3-10 tool calls

  States that agents struggle to judge appropriate effort for different tasks, so scaling rules were embedded in the prompts: simple fact-finding takes 1 agent with 3-10 tool calls, direct comparisons 2-4 subagents with 10-15 calls each and complex research more than 10 subagents, and these guidelines prevent overinvestment in simple queries, a common failure of early versions. It bears on the claim by pointing the way of a call budget in the brief, from its builders' observation without a measured comparison, and is silent on agreement with a reference. Conditions: Research queries of varying complexity in Anthropic's research system, June 2025. No reported comparison.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs.md`, Manage costs effectively > Reduce token usage > Write specific prompts
  > Vague requests like "improve this codebase" trigger broad scanning. Specific requests like "add input validation to the login function in auth.ts" let Claude work efficiently with minimal file reads.

  States that vague requests like improve this codebase trigger broad scanning, while specific requests like adding input validation to the login function in auth.ts let Claude work efficiently with minimal file reads. It bears on the claim by pointing the way of its calls half for a request that names its targets, without a measure, and is silent on the other parts of a brief and on agreement with a reference. Conditions: Requests in a Claude Code session, as served in November 2026. No measure given.

- **Anthropic Engineering, engineering blog, Published Sep 29, 2025** — `https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents`, Effective context engineering for AI agents > The anatomy of effective context
  > Regardless of how you decide to structure your system prompt, you should be striving for the minimal set of information that fully outlines your expected behavior. (Note that minimal does not necessarily mean short; you still need to give the agent sufficient information up front to ensure it adheres to the desired behavior.)

  Prescribes striving for the minimal set of information that fully outlines the expected behavior, minimal not necessarily meaning short, and advises starting from a minimal prompt tested on the best model available and adding instructions and examples for the failure modes found. It bears on the claim by pointing the way of a brief that holds only its step's rules yet gives enough up front, as guidance without a test, and is silent on calls, tokens and agreement. Conditions: System prompts of agents, September 2025. Guidance without a test.

### B-03

When an agent starts without the project's CLAUDE.md files or below the top effort, its brief states the conventions it is judged against, where things lie, facts a script can precompute, known findings to check against and what a deeper pass finds unasked.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents.md`, Create custom subagents > Work with subagents > Manage subagent context > What loads at startup
  > The main conversation still has your full CLAUDE.md when it reads these subagents' results, so most rules don't need to reach the subagent itself. If a rule must, such as "ignore the `vendor/` directory," restate it in the prompt you give Claude when delegating.

  States that the main conversation still has the full CLAUDE.md when it reads these subagents' results, so most rules don't need to reach the subagent itself, and that a rule which must, such as ignoring the vendor/ directory, is restated in the prompt given when delegating. It bears on the claim by pointing the way of stating in the prompt what a subagent without CLAUDE.md files must follow, as a product's advice without a test, and is silent on results per unit, on effort, and on places, precomputed facts and known findings. Conditions: Claude Code subagents that start without the user, project and local CLAUDE.md files, Explore, Plan and types with omitClaudeMd, as served in November 2026. For these a subdirectory's CLAUDE.md and matching path-scoped rules still load when the subagent works with files there, and an omitClaudeMd type loads the managed policy files unless its definition comes from managed settings.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents.md`, Create custom subagents > Configure subagents > Frontmatter reference, omitClaudeMd row
  > Use it for subagents that take everything they need from the delegation prompt. Ignored when the agent runs as the main session agent via `--agent` or the `agent` setting. Requires Claude Code v2.1.271 or later

  States that omitClaudeMd set to true starts a subagent without the user, project and local CLAUDE.md files in its initial context, managed policy files still loading except for managed subagents, and that it is for subagents that take everything they need from the delegation prompt. It bears on the claim by naming the case the rule's first half covers, without a test, and is silent on results per unit and on effort. Conditions: Custom subagents of Claude Code v2.1.271 or later, as served in November 2026. The field is ignored when the agent runs as the main session agent through --agent or the agent setting.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs.md`, Manage costs effectively > Reduce token usage > Offload processing to hooks and skills
  > A [skill](https://code.claude.com/docs/en/skills.md) can give Claude domain knowledge so it doesn't have to explore. For example, a "codebase-overview" skill could describe your project's architecture, key directories, and naming conventions.

  States that a skill can give Claude domain knowledge so it doesn't have to explore, such as a codebase-overview skill describing the project's architecture, key directories and naming conventions, which gives Claude this context at once in place of tokens spent reading multiple files. It bears on the claim by pointing the way of stating where things lie, delivered by a skill and not a brief, and is silent on results per unit and on effort. Conditions: A Claude Code session with skills, as served in November 2026. No measure given.

### B-04

For a step that edits named places in code, have a script build one file holding the code at those places and the tests the plan lists, line-numbered and stamped with the commit, read in one call.

- **Anthropic Engineering, engineering blog, Published Sep 29, 2025** — `https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents`, Effective context engineering for AI agents > Context retrieval and agentic search, paragraph on the trade-off of runtime exploration
  > Of course, there's a trade-off: runtime exploration is slower than retrieving pre-computed data. Not only that, but opinionated and thoughtful engineering is required to ensure that an LLM has the right tools and heuristics for effectively navigating its information landscape. Without proper guidance, an agent can waste context by misusing tools, chasing dead-ends, or failing to identify key information.

  States that runtime exploration is slower than retrieving pre-computed data, that thoughtful engineering is needed to give an LLM the right tools and heuristics for navigating its information landscape, and that without proper guidance an agent can waste context by misusing tools, chasing dead-ends or failing to identify key information. It bears on the claim by pointing the way of its calls and tokens half, as guidance without a test, and is silent on edit quality and on a line-numbered, commit-stamped pack. Conditions: Agents retrieving context at run time, September 2025, guidance without a test. The paragraph before it holds that exploration by progressive disclosure keeps an agent focused on relevant subsets of the context.

- **Anthropic Engineering, engineering blog, Published Sep 29, 2025** — `https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents`, Effective context engineering for AI agents > Context retrieval and agentic search, paragraph on the hybrid strategy
  > In certain settings, the most effective agents might employ a hybrid strategy, retrieving some data up front for speed, and pursuing further autonomous exploration at its discretion. The decision boundary for the ‘right’ level of autonomy depends on the task.

  States, hedged, that in certain settings the most effective agents might employ a hybrid strategy, retrieving some data up front for speed and pursuing further autonomous exploration at their discretion, the right level of autonomy depending on the task, and names Claude Code as such a hybrid: CLAUDE.md files dropped into context up front, glob and grep retrieving files just-in-time. It bears on the claim by admitting data retrieved up front for speed, without a test, and is silent on calls, tokens and edit quality. Conditions: Agents in general, no test, the boundary left to the task. The post says just-in-time retrieval bypasses the issues of stale indexing, and that the hybrid might be better suited for contexts with less dynamic content, such as legal or finance work.

### B-05

Have an agent that reads code fetch several places in each turn of tool use, through one command that prints several named bodies under headers or several reads issued together, since in Claude Code each turn sends a request carrying the whole conversation.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs.md`, Manage costs effectively > Why usage climbs in a long session, bullet Long context
  > **Long context**: Claude Code sends your full conversation with every request, and each time Claude uses tools it sends another request carrying that batch of tool results.

  States that Claude Code sends the full conversation with every request, that each time Claude uses tools it sends another request carrying that batch of tool results, and that with prompt caching the history is re-read at the cached token rate, so a one-line question in a session open all day still draws usage for the whole conversation. It bears on the claim by giving the mechanism of its requests half, fewer turns of tool use making fewer requests, and is silent on wall-clock time and on verdicts. Conditions: Claude Code sessions, as served in November 2026. With prompt caching each extra request re-reads the history at the cached token rate.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs.md`, Manage costs effectively > Reduce token usage > Install code intelligence plugins for typed languages
  > A single "go to definition" call replaces what might otherwise be a grep followed by reading multiple candidate files.

  States that code intelligence plugins give Claude precise symbol navigation, and that a single go-to-definition call replaces what might otherwise be a grep followed by reading multiple candidate files. It bears on the claim by pointing the way of reaching code places in fewer calls, through a code-intelligence plugin and not a reader command, and is silent on several reads in one turn, on time and on verdicts. Conditions: Typed languages with a code-intelligence plugin installed, as served in November 2026. No measure given.

### B-06

Have an agent record its result through one command that checks it against the schema and reports every error at once; on a rewrite the agent fixes only what the command reported and sends only the changed fields of a large result.

- **John Yang, Carlos E. Jimenez, Alexander Wettig, Shunyu Yao, et al., preprint, arXiv 2405.15793v3, 11 Nov 2024** — `https://arxiv.org/abs/2405.15793`, SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering > 5.1 Analysis of ACI Design, Table 3
  > we add an intervention to the edit logic that lets a modification apply only if it does not produce major errors. We compare this interface with the No edit and edit w/o linting alternatives in Figure 6. This intervention improves performance considerably

  In an ablation on the 300 instances of SWE-bench Lite, the SWE-agent edit command whose linting lets a modification apply only if it produces no major errors resolved 18.0%, the same command without linting 15.0% and no edit command 10.3%, and the paper says linting stymies the cascading errors that start with an error-introducing edit. It bears on the claim by pointing the way of a check at the write, on a neighbouring artefact, code edits checked by a linter, and a neighbouring measure, resolved instances, and is silent on calls to a valid result, schema errors and tokens. Conditions: SWE-agent in its GPT-4 configuration on SWE-bench Lite, arXiv 2405.15793v3. Edits rejected for errors a linter finds, not results checked against a schema.

- **Anthropic (Claude API docs), product documentation, as served in November 2026** — `https://platform.claude.com/docs/en/build-with-claude/structured-outputs`, Structured outputs > Why use structured outputs
  > Even with careful prompting, you might encounter: * Parsing errors from invalid JSON syntax * Missing required fields * Inconsistent data types * Schema violations requiring error handling and retries

  Lists what careful prompting can still leave without structured outputs: parsing errors from invalid JSON syntax, missing required fields, inconsistent data types and schema violations requiring error handling and retries, and states that structured outputs guarantee schema-compliant responses through constrained decoding. It bears on the claim by naming the errors a free write can leave, and is silent on a validating write command, on calls to a valid result and on tokens. Conditions: Claude API requests that use structured outputs or strict tool use, as served in November 2026. A guarantee of the API, with no measured rate of the errors it lists.

### B-07

Pass a workflow's arguments as real structured objects, or a file path for a large list; a script that shortens them cuts only free text, keeps every key its logic reads whole, and validates them before launch.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows › Have Claude write a workflow › Pass input to a saved workflow
  > Claude passes the list as structured data, so the script can call array and object methods on `args` directly. If `args` is omitted, the global is `undefined` inside the script.

  States that a saved workflow takes input through the args parameter, read in the script as a global, and that a list passed as structured data lets the script call array and object methods on it directly; it bears on the rule's first clause by its mechanism, and says nothing of shortening or validating arguments. Conditions: Saved workflows in Claude Code; the passage speaks of a list Claude passes at invocation.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows › How a workflow runs › Behavior and limits
  > No direct filesystem or shell access from the workflow itself | Agents read, write, and run commands. The script coordinates the agents

  Lists among the runtime's constraints that the workflow itself has no direct filesystem or shell access, while agents read, write and run commands; it bears on the rule's file path by naming who reads the file, the agents, and says nothing of large lists. Conditions: The workflow runtime of Claude Code.

### B-08

Put an executor's standing rules in its agent type's definition: write only where the task names, git read-only, no sub-agents, the report's shape, the completion marker; a task then states what to do, in which files, what to read first and how to verify.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Configure subagents, Write subagent files
  > The body becomes the system prompt that guides the subagent's behavior. Subagents receive this system prompt plus basic environment details like the working directory, not the Claude Code system prompt.

  The page says a definition's body becomes the subagent's system prompt, received with basic environment details like the working directory and without Claude Code's own system prompt; the note of the same section says Claude Code watches `~/.claude/agents/` and `.claude/agents/`, the next delegation using an edited definition with no restart. It bears on the claim by stating where one arm's standing rules land: in the system prompt. It reports nothing on how well a subagent keeps a rule placed there. Conditions: Custom subagents; in non-interactive mode `--append-subagent-system-prompt` (v2.1.205 or later) appends text to every subagent's system prompt, nested ones included, and a fork reuses the conversation's own prompt; directories added with `--add-dir` are not watched, and sessions started with `--disable-slash-commands` watch none.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, How a workflow runs, Prompt caching in a fan-out
  > Two agents that run with the same model, effort level, agent type, tools, output schema, and working directory build the same tools-and-system-prompt prefix, so an agent that starts after a matching sibling's response has begun reads that sibling's cache on its first request.

  The page says agents of one run can read each other's prompt cache: two that run with the same model, effort level, agent type, tools, output schema and working directory build the same tools-and-system-prompt prefix, and one that starts after a matching sibling's response has begun reads that sibling's cache on its first request. A neighbouring question: the rule's cost side, rules in the definition sitting in the shared prefix, which the claim does not measure; it does not address how well rules are kept. Conditions: Agents of one workflow run; a workflow agent's cache holds five minutes by default, an hour with `subagentPromptCacheTtl` set to `1h`; Claude Code holds matching agents started together until the first one's response begins, for at most `CLAUDE_CODE_WORKFLOW_PREFIX_STAGGER_MS`, 5000 by default.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Manage subagent context, What loads at startup
  > The main conversation still has your full CLAUDE.md when it reads these subagents' results, so most rules don't need to reach the subagent itself. If a rule must, such as "ignore the `vendor/` directory," restate it in the prompt you give Claude when delegating.

  The page says the main conversation still has the full CLAUDE.md when it reads the results of subagents that skip it, so most rules don't need to reach the subagent itself, and that a rule that must, such as "ignore the `vendor/` directory", is restated in the prompt given when delegating. A neighbouring prescription: for a CLAUDE.md rule its choice lies between the delegation prompt and not reaching the subagent at all, not between the prompt and the definition's body, so it does not speak to the claim's comparison; it reports no measure of rules kept. Conditions: Subagents that skip CLAUDE.md: Explore, Plan and those with `omitClaudeMd`.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Control subagent capabilities, Restrict which subagents can be spawned
  > In a subagent definition, listing `Agent` in `tools` lets that subagent spawn subagents of its own while the [depth limit](#let-subagents-spawn-their-own-subagents) allows it, but any type list inside the parentheses is ignored.

  The page says that in a subagent definition listing `Agent` in `tools` lets the subagent spawn subagents of its own while the depth limit allows, a type list in parentheses being ignored there, and that the `Agent(agent_type)` allowlist applies only to an agent running as the main thread with `claude --agent`, which cannot spawn subagents when `Agent` is left out of its `tools`. A neighbouring question: the tool list, apart from any written rule, governs whether an agent can spawn; it is silent on how often an agent keeps a written rule. Conditions: Subagent definitions; the depth limit the section links is three layers below the main conversation by default, changed by `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`.

### B-09

Have a script write each agent's brief to a file, and give the agent a prompt that names the command which writes it and prints its path, so the brief's text stands in one place.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, How a workflow runs, Behavior and limits, table of constraints
  > No direct filesystem or shell access from the workflow itself | Agents read, write, and run commands. The script coordinates the agents

  The page lists among the runtime's constraints that the workflow itself has no direct filesystem or shell access: agents read, write and run commands, and the script coordinates them. A neighbouring question: a condition of workflows, under which a brief written to a file reaches an agent through a command the agent runs, the script being unable to read it; it is silent on Agent-tool dispatches from a session and on the quality of results. Conditions: Dynamic workflows; the constraint is the workflow script's, not its agents'.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, How a workflow runs
  > The workflow runtime executes the script in an isolated environment, separate from your conversation. Intermediate results stay in script variables instead of landing in Claude's context.

  The page says the workflow runtime executes the script in an isolated environment, separate from the conversation, its intermediate results staying in script variables instead of landing in Claude's context. A neighbouring question: what reaches the conversation from a workflow, not what writing an agent's prompt costs; the claim's cost half is scoped to Agent-tool fan-outs from one session, and the page says nothing of the output tokens spent on prompts or of the quality of results. Conditions: Dynamic workflows.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Manage subagent context, What loads at startup
  > **Task message**: the delegation prompt Claude writes when it hands off the work.

  The page lists the task message, the delegation prompt Claude writes when it hands off the work, in a non-fork subagent's initial context, beside its system prompt, the CLAUDE.md files, a git status snapshot, preloaded skills and a sibling roster. It bears on the claim's cost half by the mechanism it leans on: in an Agent-tool dispatch the delegation prompt is text Claude writes, so a brief copied into it is written by the session, while a command named there is short. It is silent on quality and on briefs. Conditions: Non-fork subagents started with the Agent tool; a fork inherits the parent conversation instead.

## Executor, model and effort

### X-01

The orchestrator records the tree's state before launch and, after the checks of G-07 pass, makes the commit itself.

- **Yubin Kim, Chanwoo Park, Taehan Kim, Eugene Park, Samuel Schmidgall, Salman Rahman, Chunjong Park, Cynthia Breazeal, Xin Liu, Hamid Palangi, Hae Won Park, Daniel McDuff (MIT, Google Research, Google DeepMind), preprint, arXiv:2605.07073v1, 8 May 2026** — `https://arxiv.org/abs/2605.07073`, TeamBench: Evaluating Agent Coordination under Enforced Role Separation › Abstract
  > Verifiers approve 49% of submissions that fail the deterministic grader, and removing the verifier improves mean partial score in the ablation.

  The abstract reports that prompt-only and sandbox-enforced teams reach statistically indistinguishable pass rates, that verifiers approve 49% of submissions that fail the deterministic grader, and that removing the verifier improves mean partial score in the ablation; it answers a neighbouring question, the failures an agent verifier passed that a deterministic grader caught, and leaves untouched the claim's second half, a failure an agent's check catches that the scripted checks let through; it is silent on token cost. Conditions: TeamBench, 851 task templates and 931 seeded instances, teams of Planner, Executor and Verifier roles under operating-system-enforced role separation; preprint v1; its verifiers are agents judging a submission from the specification and the workspace, not agents running the grader's commands; no orchestrator running checks or commits.

- **Anthropic (Anthropic Engineering), engineering blog, Published Dec 19, 2024; carries a later note that much of its tooling landscape has changed since December 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, Building effective agents › When (and when not) to use agents
  > When building applications with LLMs, we recommend finding the simplest solution possible, and only increasing complexity when needed. This might mean not building agentic systems at all. Agentic systems often trade latency and cost for better task performance, and you should consider when this tradeoff makes sense.

  Recommends finding the simplest solution possible and increasing complexity only when needed, since agentic systems often trade latency and cost for better task performance, and calls workflows the option for predictability on well-defined tasks; it bears on the claim by pointing the way of its cost half as a recommendation, and says nothing of who runs the checks or the commit. Conditions: LLM applications in general, as written in December 2024, with a later note that its tooling landscape has changed.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs.md`, Manage costs effectively › Reduce token usage › Offload processing to hooks and skills
  > Custom [hooks](https://code.claude.com/docs/en/hooks.md) can preprocess data before Claude sees it. Instead of Claude reading a 10,000-line log file to find errors, a hook can grep for `ERROR` and return only matching lines, reducing context from tens of thousands of tokens to hundreds. This PreToolUse hook trims test output to its last 100 lines:

  Says a hook can preprocess data before Claude sees it: grepping a 10,000-line log for ERROR and returning only the matching lines cuts context from tens of thousands of tokens to hundreds; it bears on the claim by pointing the way of its cost half, mechanical work done by code before the model reads it, and is silent on checks and commits. Conditions: Tool output in one Claude Code session; not a workflow's checks or commits.

### X-02

Name the model and the effort in every agent call of a workflow: when nothing else assigns a workflow agent a model, it runs on the session's model.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Create custom subagents › Choose an effort level, and its subsection When a subagent has no effort field or parameter
  > When you ask Claude to run a non-fork subagent at a specific effort level, it can also pass an `effort` parameter for that invocation. The parameter overrides the `effort` field

  States that when Claude runs a non-fork subagent at a specific effort level it can pass an effort parameter for that invocation, which overrides the type's effort field and holds when the subagent is resumed, the CLAUDE_CODE_EFFORT_LEVEL variable taking precedence over both; the next subsection lists the sources of a level for a subagent with neither, the task prompt not among them; it bears on the claim by stating it for an invocation Claude makes, and is silent on a workflow's agent calls. Conditions: Non-fork subagents Claude runs; the per-invocation parameter needs Claude Code v2.1.292 or later; CLAUDE_CODE_EFFORT_LEVEL overrides parameter and field.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows › Cost
  > A model the script names for a stage counts as the per-invocation model in that order. When nothing else assigns one, the agent runs on your session's model.

  States that Claude Code picks each workflow agent's model in the order it uses for subagents, a model the script names counting as the per-invocation model, and that an agent runs on the session's model when nothing else assigns one; it bears on the claim by showing a workflow following the subagent order for the model, a neighbouring question, and says nothing of effort. Conditions: Workflow agents in Claude Code; the order itself stands on the subagents page.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/model-config`, Model configuration › Setting your model
  > because Claude Code resolves their model from the one your session is using when Claude starts them. Switch to Opus before Claude delegates research or test runs to one of them, and that work runs on Opus too. To keep a custom subagent on a smaller model, set `model` in its definition.

  Says a /model switch reaches subagents that inherit the main conversation's model, since Claude Code resolves their model from the session's when Claude starts them, and advises setting model in the definition to keep a custom subagent on a smaller model; it bears on the rule's model half, and is silent on workflow calls and on effort. Conditions: Custom subagents that inherit the session's model; nothing on workflow calls or on effort.

- **Anthropic (Claude API documentation), product documentation, as served in November 2026** — `https://platform.claude.com/docs/en/build-with-claude/effort`, Effort › Recommended effort levels › Claude Opus 4.7
  > If you observe shallow reasoning on complex problems with Claude Opus 4.7, raise effort rather than prompting around it.

  Advises, for shallow reasoning on complex problems with Claude Opus 4.7, raising effort rather than prompting around it, and, where effort must stay low for latency, adding targeted guidance such as a request to think carefully; it bears on setting depth by the parameter, a neighbouring question, and is silent on how an agent call's effort is applied. Conditions: Claude Opus 4.7 through the Claude API; silent on agent types.

### X-03

Before a role runs ten times or more, run it on three to five items of its real input against a reference result, and record the quality and the token cost before choosing its model and effort for the series.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows › Manage runs › Cost, paragraph on gauging the spend
  > run the workflow on a small slice first: one directory instead of the whole repo, or a narrow question instead of a broad one. The `/workflows` view shows each agent's token usage as the run progresses

  Advises running the workflow on a small slice first, one directory or a narrow question, to gauge the spend before a large task, and says the /workflows view shows each agent's token usage as the run progresses; it bears on the claim by pointing the way of its cost half, and is silent on a reference result, on quality and on a pilot per role. Conditions: Claude Code workflows before a large task; spend, not quality; runs count toward the plan's usage and rate limits.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows › Manage runs › Cost, paragraph on the Large workflow warning
  > When a workflow schedules more than 25 agents, or its projected token total passes 1.5 million, its progress line in the task panel below the input box shows a `Large workflow` warning.

  Claude Code shows a Large workflow warning when a workflow schedules more than 25 agents or its projected token total passes 1.5 million; it bears on the claim by naming the product's own size at which a run is large, a neighbouring question, and says nothing of pilots. Conditions: The warning is advisory and neither pauses nor limits the run; a size guideline the user chooses replaces the 25-agent threshold; sessions with ultracode on do not show it.

### X-04

Start a role's effort from its model's documented guidance, lower for a well-specified task and higher for a harder or longer one, and step it down only where a pilot on the role's own kind of input shows quality holds.

- **Anthropic (Claude API documentation), product documentation, as served in November 2026** — `https://platform.claude.com/docs/en/build-with-claude/effort.md`, Effort › Recommended effort levels › Claude Opus 4.8 (Opus 4.7 guidance), also Best practices, item 3 Test your use case
  > The guidance for Claude Opus 4.7 also applies to Claude Opus 4.8. **Start with `xhigh` for coding and agentic use cases**, use `high` for most other intelligence-sensitive workloads, and step down to `medium` or `low` only when you've measured that the lower level holds quality on your evals.

  For Claude Opus 4.8, carrying over the Opus 4.7 guidance, it says to start with xhigh for coding and agentic use cases, high for most other intelligence-sensitive workloads, and to step down to medium or low only when measured on one's evals that the lower level holds quality; Best practices item 3 says to evaluate one's own use cases before deploying; it bears on the claim by prescribing a measured step-down, and is silent on a pilot per role. Conditions: Claude Opus 4.7 and 4.8 through the Claude API; the API default is high.

- **Anthropic (Claude API documentation), product documentation, as served in November 2026** — `https://platform.claude.com/docs/en/build-with-claude/effort`, Effort › Recommended effort levels › Claude Sonnet 5.5, also Effort levels table, row low
  > For agentic coding and multistep tool use, start with `medium` for well-specified tasks and move to `high` for harder or longer ones.

  For Claude Sonnet 5.5 it says to start with high unless the workload is agentic or latency-sensitive, and for agentic coding and multistep tool use to start with medium for well-specified tasks and move to high for harder or longer ones; the levels table names low for simpler tasks that need speed and low cost, such as subagents; the Claude Opus 5.5 entry above gives no such split and says to run an effort sweep on one's own evals; it bears on the claim by grounding a start per kind of task, and is silent on a pilot per role. Conditions: Claude Sonnet 5.5 through the Claude API, its levels calibrated differently from Claude Sonnet 5; agentic coding and multistep tool use.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/model-config.md`, Model configuration › Adjust effort level › Choose an effort level
  > When you move from Opus 5 to Opus 5.5, start at `medium` rather than carrying over the level you used on Opus 5. To test levels against your own work, see [Calibrate effort](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5#calibrate-effort) in the Opus 5.5 prompting guide.

  Says Opus 5.5 defaults to medium, which in Anthropic's testing matches or exceeds Opus 5 at high on coding and knowledge-work evaluations, advises starting Opus 5.5 at medium instead of carrying over the Opus 5 level, and points to calibrating levels against one's own work; it bears on the claim by grounding a documented start, and is silent on a pilot per role and on when to step down. Conditions: Claude Code sessions moving from Opus 5 to Opus 5.5.

- **Kaiser Sun, Yongchan Kwon, Zain Hasan, Shang Zhu, Kaitlyn Zhou, Federico Bianchi (Johns Hopkins University, Together AI, Cornell University), preprint, arXiv:2610.34491v1, 25 Oct 2026** — `https://arxiv.org/abs/2610.34491`, What Effort Level Should I Choose? On the Economics of Reasoning Effort in LLM Agents › Abstract
  > on the subset of easy tasks that every effort level solves, higher effort is generally more costly, with the highest effort level costing up to 42× as much as the lowest.

  The abstract reports that higher effort often fails on tasks lower effort solved, that on easy tasks every level solves the highest level costs up to 42 times the lowest, and that starting at the lowest effort and escalating only after a verified failure matches or improves on fixed top effort across all models and benchmarks, at lower cost for most proprietary models; it bears on the claim by pointing the way of its cost half per task, a neighbouring comparison, and is silent on a level set per role. Conditions: Proprietary and open-weight models on four benchmarks spanning single-call reasoning and long-horizon agentic tasks; preprint v1.

### X-05

Move a role to a cheaper model only when its spend lies on the price lines where that model is cheaper, as for a brief-fed role making few calls, and the pilot of X-03 holds quality.

- **Yubin Kim, Chanwoo Park, Taehan Kim, Eugene Park, Samuel Schmidgall, Salman Rahman, Chunjong Park, Cynthia Breazeal, Xin Liu, Hamid Palangi, Hae Won Park, Daniel McDuff (MIT, Google Research, Google DeepMind), preprint, arXiv:2605.07073v1, 8 May 2026** — `https://arxiv.org/abs/2605.07073`, TeamBench: Evaluating Agent Coordination under Enforced Role Separation › §3.5 Cross-Provider Role Mixing, Figure 4
  > PGEAVA (Google Planner, Anthropic Executor, Anthropic Verifier) reaches 26.7% at $20.52, outperforming the all-Anthropic team (22.7%, $39.58) by 4 points at roughly half the cost.

  Across three seeds, a Google planner with an Anthropic executor and verifier reached 26.7% at $20.52 against 22.7% at $39.58 for the all-Anthropic team, and the all-OpenAI team 18.7% at $2.09; fine-grained configuration ranks were unstable across seeds (Spearman 0.09 to 0.28, 28.9% of configuration task pairs flipping); it bears on the claim by showing a model chosen per role cutting cost at an equal or higher pass rate, a neighbouring comparison across providers, and is silent on briefs and call counts. Conditions: A 25-task stratified subset, three seeds, the 27 assignments of three providers' models to three roles; preprint v1.

- **Mingxiu Cai, Haoyang Xian, Xinyu Ma, Yutong Wang, Zhenxi Song, Jing Li, Xuebo Liu (Harbin Institute of Technology, Shenzhen), preprint, arXiv:2610.31743v2, 26 Oct 2026** — `https://arxiv.org/abs/2610.31743`, Not Every Agent Needs the Strongest Model: Unified Prompt-Model Optimization for Heterogeneous LLM-based Multi-Agent Systems › Abstract
  > Under centralized execution, it improves the average score from 69.79 to 70.40 while reducing token-weighted deployment cost by 85.2% relative to DeepSeek-V4-Pro with MASPO.

  The abstract reports that choosing prompts and models per agent together raised the average score from 69.79 to 70.40 under centralized execution while cutting token-weighted deployment cost by 85.2% relative to DeepSeek-V4-Pro with MASPO; it bears on the claim by pointing the way of a cheaper model per role at equal quality, and is silent on briefs, call counts and context rereading. Conditions: Five benchmarks and five execution topologies; the cited figures under centralized execution; preprint v2.

- **Anthropic (Anthropic Engineering), engineering blog, Jun 13, 2025** — `https://www.anthropic.com/engineering/multi-agent-research-system`, How we built our multi-agent research system › Benefits of a multi-agent system
  > We found that a multi-agent system with Claude Opus 4 as the lead agent and Claude Sonnet 4 subagents outperformed single-agent Claude Opus 4 by 90.2% on our internal research eval.

  Reports that a multi-agent system with a Claude Opus 4 lead and Claude Sonnet 4 subagents outperformed a single Claude Opus 4 agent by 90.2% on Anthropic's internal research eval, and the same section that multi-agent systems use about 15 times the tokens of chats; it bears on the claim as a neighbouring question, since no all-Opus team was compared, and is silent on the subagent model's share of the gain. Conditions: Anthropic's internal research eval; Claude Opus 4 and Sonnet 4; size not stated in the passage.

- **Anthropic (Claude Help Center), help article, October 30, 2026 (date under the title)** — `https://support.claude.com/en/articles/11049741-what-is-the-max-plan`, What is the Max plan? › Does the Max plan have any usage limits?
  > Yes. The Max plan includes five times the Pro plan's usage every five hours and every week. If you need more usage, learn more about the Ultra plan. Max plans have a five-hour limit, a weekly usage limit that applies across all models, and a separate weekly limit for Fable.

  States that the Max plan includes five times the Pro plan's usage every five hours and every week, with a five-hour limit, a weekly limit across all models and a separate weekly limit for Fable, and names no weight per model; it bears on the claim by leaving the limit's weighting unpublished, so the scope assumes API price. Conditions: Max plan of Claude subscriptions, as of October 30, 2026; further limits may apply at Anthropic's discretion.

### X-06

For important work, run the one independent check that closes it, the verifier before publishing or the arbiter over a refutation, in a fresh context on a model other than the one that did the work and its earlier checks.

Nearest published test: Song's cross-model review preprint (arXiv 2610.01471) found one fresh same-model review plus one cross-model review matching 56.7% of 150 planted errors against 42.7% for two same-model reviews, which entails the rule, but on artifacts with planted errors and reviewers from two developers, where a run's models may all come from one developer, and a cross-model reviewer alone did not differ in F1.

- **Song Tae-Eun (Daejeon Jungang Cheonggua Co., Ltd.), preprint, arXiv 2610.01471v2, 6 Oct 2026** — `https://arxiv.org/abs/2610.01471`, When Does a Second Model Help? Cross-Model Review in LLM Verification › Abstract
  > (2) the two find partly different errors (Jaccard 41.2%); and (3) at two review calls, one CCR plus one cross-model review matches more planted errors than two CCR reviews (56.7% vs. 42.7%; Holm-adjusted p = .006), but not significantly more than two reviews by the top-tier cross-model reviewer

  A top-tier cross-model reviewer did not differ significantly in F1 from same-model review in a fresh session, the two found partly different errors (Jaccard 41.2%), and at two review calls one fresh same-model review plus one cross-model review matched more planted errors than two same-model reviews (56.7% against 42.7%, Holm-adjusted p = .006), but not significantly more than two reviews by the top-tier cross-model reviewer, so model difference and reviewer capability are not separated; it bears on the claim by measuring the two reviews' joint coverage, not the closing check's own share. Conditions: 30 artifacts with 150 planted errors, 10 review conditions, 900 review sessions, three reviewer models from two developers; preprint v2.

- **Elliot Kim, Avi Garg, Kenny Peng, Nikhil Garg (Cornell University), peer-reviewed paper, Proceedings of the 42nd International Conference on Machine Learning (ICML 2025), PMLR 267; arXiv 2506.07962v1** — `https://arxiv.org/abs/2506.07962`, Correlated Errors in Large Language Models › Abstract, 1 Introduction, question (2)
  > Through a regression analysis on the datasets above, we find that models with the same provider (company), with the same base architecture, or with similar sizes have more correlated errors.

  The abstract reports that on Helm pairs of models agree about 60% of the time when both are wrong; the introduction's regression finds more correlated errors among models of the same provider, the same base architecture or similar size, and, with those held, among models that are more accurate individually; it bears on the claim by pointing the way of a check on another model, and warns that two models of one provider, or two strong models, share more errors. Conditions: Over 350 LLMs on two leaderboards, 71 of them on 14,042 Helm questions, and 20 LLMs on 1,800 resume-job description pairs; agreement on errors, not review.

- **Arjun Panickssery, Samuel R. Bowman, Shi Feng, preprint, arXiv 2404.13076v1, 15 Apr 2024** — `https://arxiv.org/abs/2404.13076`, LLM Evaluators Recognize and Favor Their Own Generations › 1 Introduction, finding 1
  > Frontier LLMs exhibit self-preference in selfevaluation. On two summarization tasks, LLMs (GPT3.5 Turbo, GPT-4, and Llama 2) disproportionately favor summaries written by themselves over those by other LLMs and from humans.

  Finding 1: on two summarization tasks, GPT-3.5 Turbo, GPT-4 and Llama 2 disproportionately favoured summaries written by themselves over those by other LLMs and by humans; it bears on a judge of the work's own model, a neighbouring question, and is silent on finding errors. Conditions: GPT-3.5 Turbo, GPT-4 and Llama 2 on two summarization datasets.

### X-07

When a role runs on a model with a usage limit of its own, retry it once in the same role on a model outside that limit when its agent fails or returns nothing.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/errors`, Error reference › Usage limits › You've hit your session limit, What to do
  > For the Opus or Sonnet limit, run `/model` and switch to a model outside that family to keep working.

  For the Opus or Sonnet limit it says to run /model and switch to a model outside that family to keep working, noting that each model has its own prompt cache, so the next request re-reads the whole conversation with no cache hits; it bears on the claim by naming limits per model family and a switch of model as the way past one, and is silent on a once-only retry of one role and on an empty return. Conditions: A Claude Code session at its session limit; a manual switch of the session's model.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/model-config`, Model configuration › Fallback model chains
  > When the primary model is overloaded, unavailable, or returns another non-retryable server error, Claude Code can switch to a fallback model instead of failing the request. Authentication, billing, rate-limit, request-size, and transport errors

  When the primary model is overloaded, unavailable or returns another non-retryable server error, Claude Code can switch to a configured fallback model, while authentication, billing, rate-limit, request-size and transport errors never trigger a switch, and a switch lasts for the current turn only; it bears on the claim by leaving a rate limit outside the fallback chain. Conditions: Configured fallback model chains of at most three models; server errors, not rate limits.

- **Anthropic (Claude Help Center), help article, October 30, 2026** — `https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan`, Use Claude Code with your Pro, Max, or Ultra plan › What happens when you hit usage limits
  > Pro and Max plans have a five-hour session limit and a weekly limit. Ultra plans have a weekly limit, and verified Ultra accounts don't have a five-hour session limit. Learn more. Max and Ultra plans also have a separate weekly limit for Fable. These limits are shared across Claude and Claude Code, meaning all activity in both tools counts against the same limits.

  States that Pro and Max plans have a five-hour session limit and a weekly limit, Ultra a weekly limit with no five-hour limit for verified accounts, and Max and Ultra a separate weekly limit for Fable, all shared across Claude and Claude Code; it bears on the claim by naming the model that has a limit of its own. Conditions: Pro, Max and Ultra subscription plans, as of October 30, 2026.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows › When a run hits your usage limit
  > the run pauses rather than failing that agent. The agents that hit the limit wait for the reset, and no new agents start. Shortly after the limit resets, the waiting agents run again and the run continues on its own.

  When an agent hits the claude.ai usage limit, the run pauses, the agents that hit it wait for the reset and the run continues on its own; when any listed condition fails, among them a reset within 24 hours, which a weekly limit can miss, the affected agent fails instead; it bears on the claim by marking where a step at a limit fails, and is silent on a retry on another model. Conditions: Claude Code v2.1.271 or later, v2.1.319 or later in the Desktop Code tab; a claude.ai subscription without usage-based billing, an interactive terminal or local Code tab session, autoContinueAtUsageLimit on, a reset within 24 hours, and no more than two earlier waits in the run.

### X-08

When a workflow calls a custom agent type the session may lack, catch the type-not-found error, run the step on the default agent, log it once and send that type's later calls straight to the default.

- **Microsoft (Azure Architecture Center), framework documentation, Last updated on 2025-03-21** — `https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker`, Circuit Breaker pattern › Problems and considerations › Exception handling
  > For example, an application might temporarily degrade its functionality, invoke an alternative operation to try to perform the same task or obtain the same data, or report the exception to the user and ask them to try again later.

  Names, among the ways an application handles the exception of an operation that is unavailable, temporarily degrading its functionality and invoking an alternative operation to perform the same task; the pattern itself fails calls fast once failures pass a threshold and tests the fault again with trial calls; it bears on the rule's fallback by analogy, and differs from it in that the rule sends later calls to the default with no trial call. Conditions: Remote services and resources in distributed applications; not agent types.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/errors`, Error reference › Tool errors › subagent_type is required
  > Usually nothing: the message lists the subagents the session does have, so Claude can retry with one of them

  When Claude calls the Agent tool without a subagent_type in a session that has no general-purpose subagent, the message lists the subagents the session does have so Claude can retry with one of them, and before v2.1.235 the same call failed with Agent type 'general-purpose' not found; it bears on the claim by showing a missing type reported as an error, and covers the Agent tool's call, not a workflow's, with no logging and no routing of later calls. Conditions: A Claude Code session without its general-purpose subagent: CLAUDE_AGENT_SDK_DISABLE_BUILTIN_AGENTS set in non-interactive mode, or a main-thread Agent allowlist that leaves it out.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Create custom subagents › Write subagent files, note on watched directories
  > Claude Code doesn't watch `.claude/agents/` inside directories added with `--add-dir` or `/add-dir`, so after adding or editing a subagent there, restart to load the change.

  Claude Code watches ~/.claude/agents/ and .claude/agents/ and uses an added or edited file at the next delegation with no restart, does not watch .claude/agents/ inside directories added with --add-dir or /add-dir, which need a restart, and does not watch them at all in sessions started with --disable-slash-commands; it bears on the claim by showing how a type can be missing from a running session. Conditions: Subagent files on disk, as served in November 2026.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/plugins/loading`, Plugin loading reference › Check which stage a plugin reached
  > **Loaded, in the running session**: the plugin set Claude Code loaded at startup or at the last reload.

  Names the loaded stage as the plugin set Claude Code loaded at startup or at the last reload, and says to run /reload-plugins or start a new session after installing, updating, enabling or disabling a plugin outside the /plugin panel; it bears on the claim by showing how a plugin's type can be missing from a running session, and says nothing of catching the error or falling back. Conditions: Plugins installed, updated or enabled outside the /plugin panel.

### X-09

Launch a workflow whose script was edited during the session by its script path, or reload the workflow directories before calling it by name: a call by name runs the version the session last read.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows › Edit a saved script
  > To run the edited version in the current session, run [`/reload-skills`](https://code.claude.com/docs/en/commands#all-commands) to re-read the workflow directories, then run `/<name>` again.

  Says that to run an edited saved workflow in the current session one runs /reload-skills to re-read the workflow directories, then /<name> again; it bears on the claim by pointing its way for a run started with /<name>, and is silent on the Workflow tool's name input and on when a session reads a script. Conditions: Saved workflows in the workflow directories, run by name in a Claude Code session.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/agent-sdk/typescript`, Agent SDK reference - TypeScript › Tool Input Types › Workflow
  > Path to a workflow script file on disk, such as the `scriptPath` a previous run returned. Takes precedence over `script` and `name`.

  The Workflow tool's input table gives scriptPath as the path to a workflow script file on disk, taking precedence over script and name, and name as a built-in or saved workflow's name resolved to a script; it bears on the claim by the launch by path, and is silent on when a name is resolved and whether the resolution is kept. Conditions: The Workflow tool's input as typed in the TypeScript Agent SDK; scriptPath is rejected with an error when the session's tools don't include Read.

### X-10

Run the pilot of X-03 at two neighbouring settings of model and effort, such as the planned one and the next cheaper, on the same units, scoring both against one reference.

- **Anthropic (Claude API documentation), product documentation: Effort, as served in November 2026** — `https://platform.claude.com/docs/en/build-with-claude/effort`, Recommended effort levels, the paragraph on Claude Opus 5.5
  > Run an effort sweep on your own evals rather than carrying settings over from an earlier model.

  For Claude Opus 5.5 the page advises an effort sweep on one's own evals rather than settings carried over from an earlier model, and a large `max_tokens` at `xhigh` or `max`; the same paragraph gives Opus 5.5 the default `medium`, one level below the `high` of Claude Opus 5 and earlier Opus models. A neighbouring prescription: a sweep compares effort levels on one's own work before one is settled on, which bears on the rule's pilot of two settings; it does not speak to the claim's comparisons, naming no count of eval items, no reference and no comparison of models, and nothing on whether a sweep over a few units gives a series' verdict or costs less than it saves. Conditions: Claude API; the paragraph for Claude Opus 5.5; the page gives like advice for Claude Fable 5.2 and Sonnet 5.5 in their own paragraphs, and for Claude Opus 5 where settings were carried over from an earlier model; effort levels only, not models; advice, not a test.

- **Anthropic (Claude API documentation), product documentation: Effort, as served in November 2026** — `https://platform.claude.com/docs/en/build-with-claude/effort`, Best practices, item 3: Test your use case
  > The impact of effort levels varies by task type. Evaluate performance on your specific use cases before deploying.

  The page says the impact of effort levels varies by task type and advises evaluating performance on one's specific use cases before deploying; the same list advises setting effort explicitly, the right starting point depending on model and workload, and low effort for speed-sensitive or simple tasks. A neighbouring prescription: a test on one's own use cases before deploying, which bears on the rule's pilot before a series; its sentence that the impact varies by task type bears on the claim's condition that a pilot's units are of its series' one kind. It states no sample size and no reference, and compares neither the verdict nor the cost of a small test with a deployment's. Conditions: Claude API; effort levels only; advice, not a test.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Manage runs, Cost
  > To gauge the spend before committing to a large task, run the workflow on a small slice first: one directory instead of the whole repo, or a narrow question instead of a broad one. The `/workflows` view shows each agent's token usage as the run progresses

  The page advises running a workflow on a small slice first, one directory instead of the whole repo or a narrow question instead of a broad one, to gauge the spend before committing to a large task, and says the /workflows view shows each agent's token usage as the run progresses; the same section advises asking Claude for a smaller model for stages that don't need the strongest one. A neighbouring prescription: a small run before a large one to gauge its spend, which bears on the rule's pilot as a step before the series; it does not speak to the claim's comparisons, giving no figure for a slice's tokens against what a cheaper setting saves, no reference, no measure of quality and no count of units in a slice. Conditions: Claude Code dynamic workflows; the slice is advised to gauge the spend of a large task; the smaller model is chosen by stage, with no test of its quality named.

### X-11

Set a subagent's effort through the Agent tool's `effort` parameter, else its definition's `effort` field; the documentation names three places where typed `ultrathink` raises a turn to `xhigh`, the terminal prompt, VS Code's chat box and a local desktop Code-tab session, and no task prompt.

- **Anthropic (Claude Code documentation), product documentation: Model configuration, as served in November 2026** — `https://code.claude.com/docs/en/model-config`, Adjust effort level, Use ultrathink for one-off deep reasoning
  > Include `ultrathink` anywhere in your prompt to request deeper reasoning on that turn without changing your session effort setting. Claude Code recognizes the keyword and adds an in-context instruction. Claude Code passes other phrases such as "think", "think hard", and "think more" through as ordinary prompt text and doesn't recognize them as keywords. To raise that turn to `xhigh` effort as well, type the word in one of these places:

  The page says `ultrathink` anywhere in a prompt requests deeper reasoning on that turn without changing the session's effort setting, Claude Code adding an in-context instruction, and that "think", "think hard" and "think more" pass as ordinary prompt text; the turn is also raised to `xhigh` when the word is typed in one of three places: the terminal prompt, VS Code's chat box, a local session in the desktop app's Code tab. It bears on the rule by stating the places its keyword clause names. The section does not mention a subagent's task prompt, for the in-context instruction or for the level, so the rule speaks of the effort level alone. Conditions: The terminal prompt from v2.1.311, VS Code and the desktop app from v2.1.316; where the word does not raise a turn, the section names as remedies retyping it outside quotes, brackets, a path or a command, in a prompt that does not start with `/`, unsetting a `CLAUDE_CODE_EFFORT_LEVEL` below `xhigh`, raising a `maxEffortLevel` or organization limit, and switching to an Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 or Fable 5.1 model; on Amazon Bedrock, Google Cloud's Agent Platform or a Claude apps gateway, where the word cannot raise a turn, it says to set the effort level; `CLAUDE_CODE_DISABLE_ULTRATHINK=1` turns the keyword and its instruction off, from v2.1.316.

- **Anthropic (Claude Code documentation), product documentation: Model configuration, as served in November 2026** — `https://code.claude.com/docs/en/model-config`, Adjust effort level, Set the effort level
  > A [`maxEffortLevel`](https://code.claude.com/docs/en/settings-reference#maxeffortlevel) or [organization effort cap](#organization-effort-limits) still limits the level the skill or subagent runs at.

  The page says a `maxEffortLevel` setting or an organization effort cap still limits the level a skill or subagent runs at; the paragraph before it says a subagent's `effort` applies while the subagent runs unless its invocation overrides it, and that `CLAUDE_CODE_EFFORT_LEVEL`, when set, applies instead. It bears on the rule by bounding the level its parameter or field asks for. The section, a list of the ways to set effort, does not name `ultrathink`. Conditions: Skills and subagents; an `effortLevel` in managed settings applies at the settings step of the session's order and users can change it; `max` is accepted in neither `modelSettings` nor `effortLevel`.

- **Anthropic (Claude Code documentation), product documentation: Model configuration, as served in November 2026** — `https://code.claude.com/docs/en/model-config`, Adjust effort level, Effort level of subagents and teammates
  > On another model, that level doesn't apply. To pick a subagent's level, set `effort` in its definition.

  The page says that on the main conversation's model a subagent or teammate with no other level set runs at the level picked in the session or set with `--effort`, that on another model that level doesn't apply, and that a subagent's level is picked with `effort` in its definition. It bears on the rule by stating what follows when no level is set for the subagent, which the rule leaves out. It does not name the per-invocation parameter and does not say which level applies on another model. Conditions: Subagents and teammates with no other level set; the section is one paragraph.

- **Anthropic (Claude Code documentation), product documentation: Model configuration, as served in November 2026** — `https://code.claude.com/docs/en/model-config`, Adjust effort level, the paragraphs before Choose an effort level
  > If you set a level the active model does not support, Claude Code falls back to the highest supported level at or below the one you set.

  The page says a level the active model does not support falls back to the highest supported level at or below it, giving `xhigh` running as `high` on Opus 4.6 as its example, that the organization's or one's own settings can also cap the levels a model offers, and that models its table does not list do not support effort. It bears on the rule by bounding it: the level a call or definition names is the level asked for, not always the level run. Its resolution order is the session's, for subagents it points to the section on subagents and teammates, and it does not name `ultrathink`. Conditions: The levels per model in the page's table: Opus 4.6 and Sonnet 4.6 lack `xhigh`, and models the table does not list support no effort level.

### X-12

When a role moves to a cheaper model under X-05, name in its call the effort level it ran at on the dearer model and pilot it there; lowering that level is a further change with a pilot of its own under X-04.

- **Anthropic (Claude Code documentation), product documentation: Model configuration, as served in November 2026** — `https://code.claude.com/docs/en/model-config`, Adjust effort level, Choose an effort level
  > The effort scale is calibrated per model, so the same level name does not represent the same underlying value across models.

  The page says the effort scale is calibrated per model, so the same level name does not represent the same underlying value across models. The same section reports that in tests on Opus 5.5 and Fable 5.1 Claude at a higher level tested more edge cases and verified more of its work before answering, and at a lower level returned a starting point sooner; it says Opus 5.5 at `medium` matches or exceeds Opus 5 at `high` on coding and knowledge-work evaluations, and advises a move from Opus 5 to Opus 5.5 to start at `medium` rather than carry over the level used on Opus 5. It bears on the claim by its tests, in the claim's direction within one model: at a lower level Claude verified less; it gives no figures and no count of findings. The calibration and the advice on moving to Opus 5.5 answer a neighbouring question, whether a level name should be carried to another model, and cut against the rule's carrying of the name, for the move from Opus 5 to Opus 5.5; the section names no price of either model and says that at a given level Opus 5.5 tends to think more per turn than Opus 5. Conditions: Claude Code, models that support effort; the tests named are on Opus 5.5 and Fable 5.1, reported without figures, with a pointer to a blog post; the advice against carrying a level over concerns the move from Opus 5 to Opus 5.5.

- **Anthropic (Claude Code documentation), product documentation: Model configuration, as served in November 2026** — `https://code.claude.com/docs/en/model-config`, Adjust effort level, Effort level of subagents and teammates
  > On another model, that level doesn't apply. To pick a subagent's level, set `effort` in its definition.

  The page says that on the main conversation's model a subagent or teammate with no other level set runs at the level picked in the session or set with `--effort`, that on another model that level doesn't apply, and that a subagent's level is picked with `effort` in its definition. A neighbouring question: where a moved role's level comes from when nothing names one, which bears on the rule's naming of the level in the call, not on the claim's comparison of two levels on the cheaper model; it reports no measure of findings. Conditions: Subagents and teammates with no other level set; the section does not name the per-invocation parameter and does not say which level applies on another model.

- **Anthropic (Claude API documentation), product documentation: Effort, as served in November 2026** — `https://platform.claude.com/docs/en/build-with-claude/effort`, How effort works, the paragraphs above the table of levels, the table and its note
  > Effort is a behavioral signal, not a strict token budget. At lower effort levels, Claude still thinks on sufficiently difficult problems, but thinks less than it would at higher effort levels for the same problem.

  The page says effort is a behavioural signal, not a strict token budget, and that at lower levels Claude still thinks on sufficiently difficult problems but thinks less than at higher levels on the same problem; the same section says lowering effort optimizes for speed and cost while accepting some reduction in capability, that effort applies to every output token, lower effort meaning fewer and terser tool calls, and gives `low` significant token savings with some capability reduction. It bears on the claim in its direction, within one model: a lower level thinks less and accepts some loss of capability on the same input. It reports no count of findings and no size of the loss for one step down, and compares no two models at one level. Conditions: Claude API, models that support effort; the page's per-model recommendations override its table where they differ.

### X-13

Do the discovery of what a task needs, the verdict that a defect is real and a design decision in the main session; agents may gather, triage and check the evidence for each, and the session decides from their results.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Work with subagents, Choose between subagents and main conversation
  > The task needs frequent back-and-forth or iterative refinement * Multiple phases share significant context, such as planning, implementation, and testing

  The page advises the main conversation when the task needs frequent back-and-forth or iterative refinement, when several phases share significant context such as planning, implementation and testing, for a quick targeted change, and where latency matters, a non-fork subagent starting fresh and possibly needing time to gather context; and subagents when the task produces verbose output not needed in the main context, when tool restrictions or permissions are to be enforced, and when the work is self-contained and can return a summary. A neighbouring prescription that bears both ways: a decision that draws on the user's exchange falls under its main-conversation cases, while a decision whose inputs a brief holds whole can be read as self-contained work that returns a summary, a subagent case. It names no kind of decision and reports no comparison of how often decisions are overturned. Conditions: Claude Code subagents; advice, not a test; the section also points to skills for reusable prompts that run in the main conversation, and to /btw for a question about something already in the conversation.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Manage subagent context, What loads at startup
  > Each subagent starts with a fresh, isolated context window. It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read. Claude composes a delegation message that summarizes the task, and the subagent works from there.

  The page says each subagent starts with a fresh, isolated context window, without the conversation history, the skills already invoked or the files Claude has already read, and works from a delegation message Claude composes that summarizes the task; a fork inherits the parent conversation instead. It bears on the claim by the mechanism its comparison leans on: of the main conversation's exchange, a delegated decision receives what the delegation message summarizes, while the session decides with the exchange in its context. It reports no measure of how often a decision is overturned. Conditions: Non-fork subagents. The same section lists what else a non-fork subagent's initial context holds: its own system prompt, the task message, the CLAUDE.md files the main conversation loads (only the managed policy files for an `omitClaudeMd` type, which loads a subdirectory's CLAUDE.md and matching path-scoped rules once it works with files there), a git status snapshot, preloaded skills, and a sibling roster when its tools include SendMessage; output style and auto memory never reach it; it reads further files with its own tools.

### X-14

Choose each step's executor by its work: a script for a step C-10 gives to code; `agent-runs:brief-worker` to execute a finished brief; `agent-runs:brief-judge` for one judgement whose inputs the brief holds; an agent loading the project's instruction files for work that navigates the project.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Configure subagents, Frontmatter reference, field `omitClaudeMd`
  > Use it for subagents that take everything they need from the delegation prompt.

  The page defines `omitClaudeMd: true` as starting a subagent without the user, project and local CLAUDE.md files in its initial context, managed policy files still loading except for managed subagents, and advises it for subagents that take everything they need from the delegation prompt. A neighbouring prescription in the direction of the claim's first half: it advises the setting for a subagent whose prompt holds what it needs, and reports no measure of score, tokens or conventions; it says nothing of scripts or of work that navigates the project. Conditions: Claude Code v2.1.271 or later; ignored when the agent runs as the main session agent via `--agent` or the `agent` setting; managed subagents load no CLAUDE.md at all.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Manage subagent context, What loads at startup
  > For Explore, Plan, and subagents with `omitClaudeMd`, a subdirectory's `CLAUDE.md` and matching [path-scoped rules](https://code.claude.com/docs/en/memory.md#path-specific-rules) still [load](https://code.claude.com/docs/en/memory.md#how-claude-md-files-load) when the subagent works with files there.

  The page says that for Explore, Plan and subagents with `omitClaudeMd` a subdirectory's CLAUDE.md and matching path-scoped rules still load when the subagent works with files there. The same section says the main conversation still has the full CLAUDE.md when it reads these subagents' results, so most rules don't need to reach the subagent itself, and that a rule that must, such as "ignore the `vendor/` directory", is restated in the prompt given when delegating. It bears on the claim's first half by bounding it, a brief-fed step that works in such a subdirectory carrying part of the project's instructions, and points that half's way, the page holding that most rules need not reach such a subagent and that one that must goes in its prompt, as a brief holds it. It bears on the second half in its direction: such a subagent starts without the user, project and local CLAUDE.md files, a subdirectory's CLAUDE.md and matching path-scoped rules loading when it works with files there; the section is silent on what a subagent learns from the files it reads with its tools. It reports no measure of cost or quality. Conditions: Explore, Plan and subagents with `omitClaudeMd`, which still load the managed policy files, their own system prompt and any preloaded skills; the main conversation's full CLAUDE.md is said of its reading of these subagents' results.

- **Anthropic (Engineering), engineering article: Building effective agents, published Dec 19, 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, Building blocks, workflows, and agents, Workflow: Routing
  > Routing works well for complex tasks where there are distinct categories that are better handled separately, and where classification can be handled accurately, either by an LLM or a more traditional classification model/algorithm.

  The article says routing classifies an input and directs it to a specialized followup task, allowing separation of concerns and more specialized prompts, and that it works well for complex tasks with distinct categories better handled separately, where classification can be done accurately by an LLM or by a more traditional classification model or algorithm; its examples send customer queries by type to different processes, prompts and tools, and easy questions to smaller models and hard ones to more capable models. A neighbouring pattern: work divided by kind, each kind on its own path, which bears on the decision to choose the executor by the step's work, not on the claim's comparison; it is silent on instruction files and reports no measure of score, tokens or conventions. Conditions: A design pattern described for LLM applications, not a test; the page carries a note that much of its tooling landscape has changed since December 2024.

### X-15

Where no pilot has set a role's effort, the owner's working start is `xhigh` for a judging role, such as a skeptic, and `high` for a role that executes a finished brief; X-04 names the documented start and the pilot that moves either.

- **Anthropic (Claude API documentation), product documentation: Effort, as served in November 2026** — `https://platform.claude.com/docs/en/build-with-claude/effort`, Recommended effort levels, the paragraph on Claude Sonnet 5.5
  > For agentic coding and multistep tool use, start with `medium` for well-specified tasks and move to `high` for harder or longer ones. For chat and other latency-sensitive work, start with `medium` or `low`. Use `xhigh` or `max` only where your evals show a quality gain.

  For Claude Sonnet 5.5, whose default on the Claude API is `high`, the page advises starting with `high` unless the workload is agentic or latency-sensitive; for agentic coding and multistep tool use, starting with `medium` for well-specified tasks and moving to `high` for harder or longer ones; and using `xhigh` or `max` only where evals show a quality gain; it says the model's levels are calibrated differently from Claude Sonnet 5's and advises a fresh effort sweep. It bears on the claim half by half. On the executing half it points the claim's way: a well-specified task starts at `medium`, a level below `xhigh` being expected to be enough. On the judging half it gives a recommendation and no comparison: `xhigh` only where evals show a gain. It divides tasks by how well specified, how hard and how latency-sensitive they are, not by judging and executing, and reports no test. Conditions: Claude API, the paragraph for Claude Sonnet 5.5; other paragraphs of the page differ: Claude Fable 5.2, Fable 5.1, Fable 5 and Opus 5 start at `high`, Claude Opus 4.8 and 4.7 at `xhigh` for coding and agentic use, Claude Haiku 5.5 at `medium`.

- **Anthropic (Claude API documentation), product documentation: Effort, as served in November 2026** — `https://platform.claude.com/docs/en/build-with-claude/effort`, Recommended effort levels, the paragraph on Claude Opus 5.5
  > Claude Opus 5.5 supports all five effort levels, and `medium` is the default. Claude Opus 5 and earlier Opus models default to `high`, so a request that omits `effort` runs one level lower on Claude Opus 5.5.

  The page says Claude Opus 5.5 supports all five effort levels with `medium` as its default, and that Claude Opus 5 and earlier Opus models default to `high`, so a request that omits `effort` runs one level lower on Opus 5.5; the same paragraph advises an effort sweep on one's own evals rather than settings carried over from an earlier model. A neighbouring question: the level a role on Opus 5.5 gets when nothing names one, which bears on the decision X-15, whose starts lie one and two levels above it; it names no direction for the claim's comparison of `high` with `xhigh`. Conditions: Claude API, Claude Opus 5.5, whose adaptive thinking is always on; at `xhigh` or `max` the paragraph advises a large `max_tokens`.

- **Anthropic (Claude Code documentation), product documentation: Model configuration, as served in November 2026** — `https://code.claude.com/docs/en/model-config`, Adjust effort level, Choose an effort level, table of levels
  > Work where verification matters or edge cases are likely, such as fixing a bug in an existing codebase.

  The table gives `high` to work where verification matters or edge cases are likely, such as fixing a bug in an existing codebase; `xhigh` to deeper reasoning at higher token spend; `medium`, the default on Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5, to day-to-day engineering work with a clear scope on Opus 5.5 and Sonnet 5.5; and `max` to hard problems, with a warning of diminishing returns and overthinking. The same section reports that in tests on Opus 5.5 and Fable 5.1 Claude at a higher level tested more edge cases and verified more of its work before answering. A neighbouring prescription: levels chosen by kind of coding work, not by judging and executing a brief. Its tests point the judging half's way in kind, a higher level verifying more, with no figures, and its `medium` for work with a clear scope points the executing half's way, a level below `xhigh` fitting such work; it reports no comparison of `high` with `xhigh`. Conditions: Claude Code; `high` is the default on the other models of the effort table and `xhigh` on Opus 4.7; the section says the effort scale is calibrated per model; the tests named are reported without figures.

- **Kaiser Sun, Yongchan Kwon, Zain Hasan, Shang Zhu, Kaitlyn Zhou, Federico Bianchi (Johns Hopkins University, Together AI, Cornell University), preprint: What Effort Level Should I Choose? On the Economics of Reasoning Effort in LLM Agents, arXiv:2610.34491v1, 25 Oct 2026** — `https://arxiv.org/abs/2610.34491`, Abstract
  > A simple alternative, starting at the lowest effort and escalating only after a verified failure, matches or improves on fixed top effort across all models and benchmarks at lower cost for most proprietary models.

  The abstract reports that although higher effort can raise accuracy in aggregate, it frequently fails on tasks that lower effort solved; that on easy tasks every level solves, higher effort is generally more costly, the highest level up to 42× the lowest; that at higher effort agents verify their own work more heavily, lengthening trajectories without necessarily altering the outcome; and that starting at the lowest effort and escalating only after a verified failure matches or improves on fixed top effort across all models and benchmarks, at lower cost for most proprietary models. It bears on the claim both ways. On the judging half, the aggregate rise in accuracy points its way, and the frequent failures on tasks lower effort solved cut against a fixed higher level. On the executing half, the higher cost of higher effort on easy tasks points the token measure's way. Its comparison is of effort levels and policies per benchmark task, not of judging and executing roles of a multi-agent run, and it counts no findings or brief items. Conditions: A preprint with no venue, arXiv:2610.34491v1; proprietary and open-weight models on four benchmarks, single-call reasoning and long-horizon agentic tasks; its discussion states the escalation result where a reliable correctness check exists.

### X-16

Record a measured comparison of two arms, a pilot of X-03 or X-10 or a verdict of F-06, with each arm's tokens and seconds beside any percentage, the number of runs with the smallest and largest result of each arm, and the verdict in one sentence with its interval and its n.

- **E. A. Akl, A. D. Oxman, J. Herrin et al., systematic review: Using alternative statistical formats for presenting risks and risk reductions, Cochrane Database of Systematic Reviews 2011** — `doi:10.1002/14651858.CD006776.pub2`, Abstract; row R31 of the research report (`meta-analysis`, fit transfer)
  > Overall there were no differences between health professionals and consumers.

  Over 35 studies, a relative risk reduction was understood no better than the same absolute reduction, SMD 0.02 [−0.39, 0.43], but was perceived as larger, 0.41 [0.03, 0.79], and was more persuasive, 0.66 [0.51, 0.81], and health professionals were affected as much as consumers. It bears on the claim's percentage half and points its way: a percentage given alone makes a difference look larger and persuade more without adding understanding, experts included. It compares formats of a health risk, not records of two arms of a run, and measures understanding, perceived size and persuasion, not a choice between arms. Conditions: health professionals and consumers; risk reductions in health; the abstract alone.

- **S. Zhang, P. R. Heck, M. N. Meyer, C. F. Chabris, D. G. Goldstein, J. M. Hofman, paper: An illusion of predictability in scientific results: Even experts confuse inferential uncertainty and outcome variability, PNAS 120(33), 2023** — `doi:10.1073/pnas.2302491120`, Experiments 1 and 2, read in the full text of the preprint; row R30 of the research report (`experiment`, fit transfer)

  For a drug whose true probability of superiority was 72 %, participants who were mostly medical doctors estimated 88.5 % from bars of the standard error and 65.9 % from bars of the standard deviation; data scientists at a large software company estimated 76.4 % from standard-error bars alone and 60.6 % with the individual outcomes drawn as well, against a true 59 %. It bears on the claim's spread half and points its way: a reader shown only the precision of a mean overestimated the effect, and the spread of the individual results corrected the estimate. It compares chart encodings of a treatment effect, not records of runs, and measures an estimated probability, not a choice between arms. Conditions: three preregistered experiments with 163 participants, mostly medical doctors, 175 data scientists and 368 tenure-track faculty; the report's run read the preprint, not the PNAS version.

- **S. Belia, F. Fidler, J. Williams, G. Cumming, paper: Researchers misunderstand confidence intervals and standard error bars, Psychological Methods 10(4), 2005** — `doi:10.1037/1082-989X.10.4.389`, Results, read in full; row R29 of the research report (`experiment`, fit transfer)

  473 published researchers in psychology, behavioural neuroscience and medicine moved a second mean until the difference was just significant at p < .05; with bars of a 95 % confidence interval their mean response corresponded to p ≈ .009, with bars of the standard error to p ≈ .109, though the caption named the bar. A neighbouring question on the claim's verdict half: experts misread an interval drawn without its verdict, which points toward stating the verdict in a sentence, a remedy the report marks untested. It tests the reading of error bars, not a written record of two arms. Conditions: published researchers outside computing; figures with error bars and a named bar type.

## What a run spends and how the spend is read

### S-01

Give an agent its inputs and lookups in the brief, so that it has nothing to explore for: each round of tool use sends its whole context again, and the context grows by every result.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs.md`, Manage costs effectively › Why usage climbs in a long session (bullet Long context)
  > **Long context**: Claude Code sends your full conversation with every request, and each time Claude uses tools it sends another request carrying that batch of tool results.

  States that Claude Code sends the full conversation with every request and that each time Claude uses tools it sends another request carrying that batch of tool results, which with prompt caching it re-reads at the cached token rate; it bears on the claim by grounding the resend per round of tool use, and is silent on briefs. Conditions: Claude Code sessions, written of a long session; per batch of tool results, not per call; the history re-read at the cached rate under prompt caching.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs.md`, Manage costs effectively › Reduce token usage › Offload processing to hooks and skills, paragraph on skills
  > A [skill](https://code.claude.com/docs/en/skills.md) can give Claude domain knowledge so it doesn't have to explore. For example, a "codebase-overview" skill could describe your project's architecture, key directories, and naming conventions.

  Says a skill can give Claude domain knowledge so it doesn't have to explore, such as a codebase-overview skill describing the architecture, key directories and naming conventions, giving the context at once instead of tokens spent reading several files; it bears on the claim by pointing the way of its token half alone, the tokens spent reading files, for knowledge given up front through a skill and not through a brief; it reports no measured tokens or rounds and is silent on result quality against a reference. Conditions: A Claude Code session's knowledge of its codebase.

- **Anthropic (Anthropic Engineering), engineering blog, Published Sep 29, 2025** — `https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents`, Effective context engineering for AI agents › Context retrieval and agentic search
  > Of course, there's a trade-off: runtime exploration is slower than retrieving pre-computed data. Not only that, but opinionated and thoughtful engineering is required to ensure that an LLM has the right tools and heuristics for effectively navigating its information landscape. Without proper guidance, an agent can waste context by misusing tools, chasing dead-ends, or failing to identify key information.

  Says runtime exploration is slower than retrieving pre-computed data and that, without proper guidance, an agent can waste context by misusing tools, chasing dead ends or missing key information; the next paragraph says that in certain settings a hybrid of data up front and exploration may be most effective, the right level of autonomy depending on the task; it bears on the claim by pointing its way, and is silent on token counts. Conditions: Agents in general; the right level of autonomy depends on the task.

### S-02

State the expected tool calls in the brief (four to seven for an extraction batch, about thirty for a pack of six claims) and set the type's turn cap well above them: an agent stopped at the cap returns a partial result.

- **Anthropic (Anthropic Engineering), engineering blog, Published Jun 13, 2025** — `https://www.anthropic.com/engineering/multi-agent-research-system`, How we built our multi-agent research system › Prompt engineering and evaluations for research agents › Scale effort to query complexity
  > Scale effort to query complexity. Agents struggle to judge appropriate effort for different tasks, so we embedded scaling rules in the prompts. Simple fact-finding requires just 1 agent with 3-10 tool calls, direct comparisons might need 2-4 subagents with 10-15 calls each

  Says agents struggle to judge appropriate effort, so scaling rules were embedded in the prompts: 1 agent with 3 to 10 tool calls for simple fact-finding, 2 to 4 subagents with 10 to 15 calls each for direct comparisons, more than 10 subagents for complex research, guidelines that help the lead agent allocate resources and prevent overinvestment in simple queries; it bears on the claim by pointing the way of its calls half alone, for budgets given to the lead agent; it reports no count of calls with and without them, is silent on result quality against a reference, and says nothing on a turn cap. Conditions: Anthropic's multi-agent research system; research queries.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents.md`, Create custom subagents › Configure subagents › Frontmatter reference, maxTurns row
  > Maximum number of agentic turns before the subagent stops. When the subagent reaches the limit, Claude Code returns its output marked as partial, and Claude can [resume it](#resume-subagents) to continue. The partial marking requires Claude Code v2.1.246 or later

  States that maxTurns is the maximum number of agentic turns before the subagent stops, and that at the limit Claude Code returns its output marked partial, which Claude can resume; it bears on the rule's cap, and is silent on its margin over a budget. Conditions: Custom subagents; the partial marking needs Claude Code v2.1.246 or later.

### S-03

Give an agent that takes everything from its brief a type that starts without the user, project and local instruction files, and disable the MCP servers, skills and plugins no run uses: what they load rides in every agent's prefix.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents.md`, Create custom subagents › Configure subagents › Frontmatter reference, omitClaudeMd row, also What loads at startup, paragraph after the list
  > Set to `true` to start this subagent without the user, project, and local CLAUDE.md files in its [initial context](#what-loads-at-startup); [managed policy files](https://code.claude.com/docs/en/memory.md#how-claude-md-files-load) still load, except for [managed subagents](#choose-the-subagent-scope). Use it for subagents that take everything they need from the delegation prompt.

  Prescribes omitClaudeMd for subagents that take everything from the delegation prompt: the type starts without the user, project and local CLAUDE.md files, managed policy files still loading except for managed subagents; What loads at startup adds that for such subagents a subdirectory's CLAUDE.md and matching path-scoped rules still load when the subagent works with files there; it bears on the claim's first part, and says nothing of skills, plugins or servers. Conditions: Custom subagents on Claude Code v2.1.271 or later; ignored when the agent runs as the main session agent.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs.md`, Manage costs effectively › Reduce token usage › Move instructions from CLAUDE.md to skills, also Reduce MCP server overhead (Disable unused servers)
  > Your [CLAUDE.md](https://code.claude.com/docs/en/memory.md) file is loaded into context at session start. If it contains detailed instructions for specific workflows (like PR reviews or database migrations), those tokens are present even when you're doing unrelated work.

  States that CLAUDE.md loads into context at session start and its workflow instructions cost tokens during unrelated work, while skills load on demand only when invoked; § Reduce MCP server overhead says MCP tool definitions are deferred by default, so only tool names and server instructions enter context, and advises disabling unused servers; it bears on the claim by pointing its way for instruction files and servers, and is silent on what skills and plugins add to a subagent's prefix. Conditions: A Claude Code session's base context; not agent types.

- **Chroma Research, technical report, Chroma Technical Report, July 14, 2025** — `https://www.trychroma.com/research/context-rot`, Context Rot: How Increasing Input Tokens Impacts LLM Performance › Report summary
  > We observe that model performance varies significantly as input length changes, even on simple tasks. In this report, we evaluate 18 LLMs, including the state-of-the-art GPT-4.1, Claude 4, Gemini 2.5, and Qwen3 models. Our results reveal that models do not use their context uniformly; instead, their performance grows increasingly unreliable as input length grows.

  Across 18 models, performance grew increasingly unreliable as input length grew, even on simple tasks; it bears on a smaller prefix keeping quality, a neighbouring question, and is silent on cost. Conditions: Needle-in-a-haystack variants, LongMemEval and repeated-word tasks; not every model in every experiment.

### S-04

Give the agents of one fan-out the same model, effort, agent type, tools, output schema and working directory; inside an agent, keep model, tools and prompt fixed and free of timestamps, and pass new state as an appended message.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows › How a workflow runs › Prompt caching in a fan-out
  > Two agents that run with the same model, effort level, agent type, tools, output schema, and working directory build the same tools-and-system-prompt prefix, so an agent that starts after a matching sibling's response has begun reads that sibling's cache on its first request.

  States that two agents matching on model, effort level, agent type, tools, output schema and working directory build the same tools-and-system-prompt prefix, so one starting after a matching sibling's response has begun reads that sibling's cache on its first request; the same section says a fan-out holds all but the first of several matching agents started at once until the first response begins, and that a workflow agent's cache holds five minutes by default; it bears on the claim's mechanism, and prescribes no sameness. Conditions: Workflow fan-outs in Claude Code; the hold capped by CLAUDE_CODE_WORKFLOW_PREFIX_STAGGER_MS, 5000 ms by default, 0 disabling it; a five-minute cache unless subagentPromptCacheTtl is 1h.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/prompt-caching.md`, How Claude Code uses prompt caching › How the cache is organized, also the settings outside the layer table, Effort level
  > The API caches by matching the start of each request, called the prefix, against content it recently processed. On a normal turn, the prefix is the entire previous request and only the latest exchange is new. The match is exact, so a change anywhere in the prefix recomputes everything after it.

  States that the API caches by matching the start of each request exactly, so a change anywhere in the prefix recomputes everything after it, that each model has its own cache, and that on most models each effort level has its own, the cache staying intact across an effort change by default on Fable 5.1 and later, Opus 5.5, Sonnet 5.5 and Haiku 5.5; it bears on the claim by the exact match, and names no agent type, output schema or timestamp. Conditions: Claude Code requests with an API key or a Claude subscription; on the models named, an effort change keeps the cache.

- **Anthropic (Claude blog), engineering blog, Published Apr 30, 2026** — `https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything/`, Lessons from building Claude Code: prompt caching is everything › Lessons learned
  > Use messages instead of system prompt changes. You may be tempted to edit the system prompt to do things like entering plan mode, changing the date, etc. but it would actually be better to insert these into messages during the conversation. Don't change tools or models mid-conversation.

  Prescribes inserting updates such as entering plan mode or a date change into messages instead of editing the system prompt, and not changing tools or models mid-conversation; it bears on the rule's in-agent part, and says nothing of effort, agent type, output schema or working directory across a fan-out. Conditions: Claude Code's own design as reported by its team.

- **Manus (Yichao 'Peak' Ji), engineering blog, 2025/7/18 (Friday, July 18), Yichao 'Peak' Ji** — `https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus`, Context Engineering for AI Agents: Lessons from Building Manus › Design Around the KV-Cache, key practices 1 and 2
  > A common mistake is including a timestamp—especially one precise to the second—at the beginning of the system prompt. Sure, it lets the model tell you the current time, but it also kills your cache hit rate. 2.Make your context append-only. Avoid modifying previous actions or observations. Ensure your serialization is deterministic.

  Calls a timestamp precise to the second at the start of the system prompt a common mistake that kills the cache hit rate, and prescribes an append-only context and deterministic serialization; it bears on the rule's in-agent part, and says nothing of a fan-out's settings. Conditions: The Manus agent's production design, as its author reports.

### S-05

Keep the five-minute prompt cache, written at 1.25 times base input price, for agents whose requests come under five minutes apart, as it refreshes at no additional charge; the one-hour cache writes at 2 times and suits reuse five to sixty minutes apart.

- **Anthropic (Claude API documentation), product documentation, as served in November 2026** — `https://platform.claude.com/docs/en/build-with-claude/prompt-caching`, Prompt caching › 1-hour cache duration › When to use the 1-hour cache, Pricing, note under the price table
  > If you use a prompt at a regular cadence (for example, a system prompt that you send more often than every 5 minutes), continue to use the 5-minute cache, because it keeps refreshing at no additional charge. The 1-hour cache is best used in the following scenarios: When you have prompts that are likely used less frequently than every 5 minutes, but more frequently than every hour.

  States the rule whole.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/prompt-caching`, How Claude Code uses prompt caching › Cache lifetime
  > It costs more on short bursts of work that never idle past five minutes, where the higher write rate applies and the longer cache lifetime goes unused.

  States that the one-hour cache costs more on short bursts of work that never idle past five minutes, where the higher write rate applies and the longer lifetime goes unused, and the page gives the one-hour lifetime as keeping the cache warm through longer breaks; its table gives requests outside the main conversation, subagents and workflows among them, five minutes by default; it bears on the rule's first clause in Claude Code. Conditions: Claude Code's cache lifetimes by request bucket and billing; environment variables choose the lifetime.

- **Anthropic (Claude API documentation), product documentation, as served in November 2026** — `https://platform.claude.com/docs/en/build-with-claude/prompt-caching`, Prompt caching › Pricing (note under the price table)
  > Cache write tokens with a 5-minute TTL are 1.25 times the base input tokens price. * Cache write tokens with a 1-hour TTL are 2 times the base input tokens price.

  Prices a cache write at 1.25 times the base input price for the five-minute lifetime and 2 times for one hour; the rule's figures come from here. Conditions: Claude API pricing as served in November 2026.

### S-06

Plan a run against the usage limits it shares with the session that launched it, every other run and every sub-agent of the account, and read a saving weighted by API price as an estimate of the saving on those limits.

- **Anthropic (Claude Help Center), help article, October 30, 2026** — `https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan`, Use Claude Code with your Pro, Max, or Ultra plan › What happens when you hit usage limits
  > Pro and Max plans have a five-hour session limit and a weekly limit. Ultra plans have a weekly limit, and verified Ultra accounts don't have a five-hour session limit. Learn more. Max and Ultra plans also have a separate weekly limit for Fable. These limits are shared across Claude and Claude Code, meaning all activity in both tools counts against the same limits.

  States the five-hour and weekly limits of Pro and Max, Ultra's weekly limit with no five-hour limit for verified accounts, a separate weekly limit for Fable on Max and Ultra, and that all activity in Claude and Claude Code counts against the same limits; it bears on the claim by naming the limits a run draws on, and gives no weight per model or token type. Conditions: Pro, Max and Ultra subscription plans; nothing on sub-agents or on agents in flight.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs`, Manage costs effectively › Why usage climbs in a long session (bullet Long context)
  > With [prompt caching](https://code.claude.com/docs/en/prompt-caching.md), Claude Code re-reads that history at the [cached token rate](https://platform.claude.com/docs/en/about-claude/pricing), so a one-line question in a session that has been open all day still draws usage for the whole conversation.

  States that with prompt caching Claude Code re-reads a conversation's history at the cached token rate, so a one-line question in a long session still draws usage for the whole conversation; it bears on the claim by tying one token type, cache reads, to its API rate in a passage about usage, and names no weight per model and no rate for any other token type. Conditions: Claude Code sessions with prompt caching; a passage on why usage climbs in a long session.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/costs`, Manage costs effectively › Delegate verbose operations to subagents
  > The subagent's own requests still draw on your usage.

  States that a sub-agent's own requests draw on the user's usage; it bears on the rule's planning by placing delegated work on the limits of the conversation that launched it. Conditions: Sub-agents of a Claude Code session; nothing on stopping at the limit.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows › When a run hits your usage limit
  > the run pauses rather than failing that agent. The agents that hit the limit wait for the reset, and no new agents start. Shortly after the limit resets, the waiting agents run again and the run continues on its own.

  A workflow's agents that hit the claude.ai usage limit wait for the reset, no new agents start, and the run continues on its own after it; when any listed condition fails, the affected agent fails instead; it bears on the rule's planning, and is silent on the limits' weighting. Conditions: Claude Code v2.1.271 or later, v2.1.319 or later in the Desktop Code tab; a claude.ai subscription without usage-based billing, an interactive terminal or local Code tab session, autoContinueAtUsageLimit on, a reset within 24 hours, and no more than two earlier waits in the run.

### S-07

Read a run's output tokens from the OpenTelemetry API request events, which carry each request's final count and its workflow run id; on Claude Code versions before 2.1.307 a sub-agent transcript can carry the output count taken at the start of the stream.

Nearest published test: GitHub issue #97763 compared 539 sub-agent turns' transcript counts with the OpenTelemetry api_request events and the cost state and found 402 kept start-of-stream counts, which entails the rule on Claude Code 2.1.281 to 2.1.282, but the issue was closed as fixed in 2.1.307, so on later versions the transcripts are not shown to undercount.

- **zaingulel and commenters, anthropics/claude-code repository on GitHub, issue, opened Sep 28, 2026 on Claude Code 2.1.281-2.1.282; closed as completed Nov 15, 2026, 'Fixed in Claude Code 2.1.307'** — `https://github.com/anthropics/claude-code/issues/97763`, Subagent transcripts record start-of-stream output_tokens and no stop_reason for most turns #97763 › Description › Evidence, comments of Oct 5 and Oct 6, 2026
  > The OpenTelemetry claude_code.api_request event for the same request_id does carry the final output_tokens, so the correct figure exists at runtime; it just never reaches the transcript.

  On Claude Code 2.1.281 and 2.1.282, 402 of 539 sub-agent turns carried identical start-of-stream usage with output counts from 1 to 59, against 2 of 2,004 main-session turns, and the reporter states that the OpenTelemetry api_request event for the same request carries the final count; a comment of Oct 5, 2026 reports an affected 2.1.284 session whose cost state gave 877,111 output tokens against 302,119 summed from its transcripts, and an unaffected 2.1.271 session agreeing within 0.2%; a comment of Oct 6, 2026 says the event's four token fields matched finalized transcript records exactly on 2.1.281 and 2.1.291, and that the onset does not seem to be a single version boundary. It bears on the claim's transcripts half by pointing its way in the session the comment of Oct 5 reports, and on its events half by the reporter's statement and that match, with no comparison of the events' sum against the cost state. Conditions: Sub-agent transcripts, reported on Linux and on macOS with Amazon Bedrock; by the comment of Oct 6, 2026 the affected versions differ between installs; closed as completed on Nov 15, 2026 with the note Fixed in Claude Code 2.1.307.

- **mslayton-stealth, anthropics/claude-code repository on GitHub, issue, opened Oct 7, 2026 on Claude Code 2.1.292; labelled duplicate; closed as completed Nov 15, 2026, 'Fixed in Claude Code 2.1.307'** — `https://github.com/anthropics/claude-code/issues/100154`, [BUG] Subagent transcripts record streaming-start usage: output_tokens under-reported ~30x, stop_reason null on every chunk #100154 › Description
  > every assistant entry carries message.usage.output_tokens of 3 to 9 and message.stop_reason: null. The same message.id appears 3 to 4 times with the same small count.

  Reports, on Claude Code 2.1.292, every sub-agent assistant entry carrying output counts of 3 to 9 with a null stop reason, the same message id appearing 3 to 4 times with the same small count, while the parent session's and a headless session's transcripts carry the real counts: one build logged 461 output tokens in the sub-agent's transcript, and the same brief run headless logged 15,575; it bears on the claim's transcripts half alone by pointing its way, and names neither OpenTelemetry nor a cost state. Conditions: Sub-agent transcripts on Claude Code 2.1.292 on macOS; the comparison is with a headless session's transcript of the same brief; the issue carries the label duplicate and was closed as completed on Nov 15, 2026 with the note Fixed in Claude Code 2.1.307.

- **Anthropic (Claude Code documentation), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/monitoring-usage.md`, Monitoring usage › Available metrics and events › Standard attributes
  > `workflow.run_id`: run identifier, prefixed `wf_`, on the API and tool events emitted by agents that belong to a [Workflow](https://code.claude.com/docs/en/workflows.md) tool run. Filtering events by one `workflow.run_id` reconstructs that run's API requests and tool results.

  States that workflow.run_id, prefixed wf_, rides on the API and tool events of agents that belong to a Workflow tool run, and that filtering by one run id reconstructs that run's API requests and tool results; it bears on the rule's reading by run, and says nothing of output counts in transcripts. Conditions: Claude Code's OpenTelemetry log export with events enabled.

- **unxmaal, unxmaal/SoHoT repository on GitHub, issue, opened Oct 23, 2026** — `https://github.com/unxmaal/SoHoT/issues/1160`, Transcripts under-record output tokens by about 3x: cloud usage in soh ledger reads low #1160 › comment of Oct 23, 2026 (revised plan)
  > The ledger takes cloud output from OTel (the Use Claude Code's OpenTelemetry export as a ledger and context source #868 receiver), which comes from the API response rather than the transcript.

  A third-party project, finding transcripts under-recording output tokens by about 3 times, takes cloud output tokens from the OpenTelemetry export, which comes from the API response rather than the transcript; it bears on the claim as one project's decision for its own ledger. Conditions: One project's usage ledger, tracing the undercount especially to sub-agent transcripts on Claude Code 2.1.280 and later.

### S-08

Before choosing a lever to cut a run's spend, break its spend down by step, and compare each step's tool calls per agent with the call budget its brief states.

- **Anthropic (Claude Code documentation), product documentation: Manage costs effectively, as served in November 2026** — `https://code.claude.com/docs/en/costs`, Why usage climbs in a long session, Long context
  > Claude Code sends your full conversation with every request, and each time Claude uses tools it sends another request carrying that batch of tool results.

  The page says Claude Code sends the full conversation with every request, and each time Claude uses tools sends another request carrying that batch of tool results; with prompt caching Claude Code re-reads that history at the cached token rate, so a one-line question in a session open all day still draws usage for the whole conversation. It bears on the claim by the mechanism its comparison leans on: each further round of tool use is a further request carrying the conversation so far, so an agent that uses tools in more rounds sends more requests; the page leaves open how an agent's calls divide into rounds. It gives no figure per call and says nothing of briefs or budgets. Conditions: Said of a long session, in the section on why usage climbs; the same section says every subagent and every agent a workflow spawns sends its own requests on top of the main conversation's, and that the first message after a break longer than the cache lifetime misses the cache and reprocesses the full context.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Manage runs, Cost
  > The `/workflows` view shows each agent's token usage as the run progresses, and you can stop the run there at any time, usually without losing completed work.

  The page says the /workflows view shows each agent's token usage as the run progresses and that the run can be stopped there; the same section names the stage twice: a model the script names for a stage counts as the per-invocation model, and Claude can be asked to use a smaller model for stages that don't need the strongest one. It bears on the claim's measure by showing each agent's tokens during the run. It names the stage as the unit at which a smaller model can be chosen to cut cost, which bears on the decision to choose a lever by step, and gives no spend and no tool calls by stage and no budget. Conditions: Dynamic workflows, during the run; runs count toward the plan's usage and rate limits; the section's Large workflow warning, past 25 agents or a projected 1.5 million tokens, is advisory.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Run a bundled workflow, Watch the run
  > The agent detail lists the agent's prompt, its recent tool calls, and its result. Each call shows its state, such as still running or failed.

  The page says the agent detail of /workflows lists the agent's prompt, its recent tool calls and its result, each call with its state, such as still running or failed, and, expanded, each listed call's input and the start of its result; the progress view shows each phase with its agent counts. It bears on the claim's measure by showing an agent's recent calls during a run, under its phase; it gives no count of calls per step, no tokens per phase and no budget. Conditions: Dynamic workflows, during the run; the detail lists recent calls, and the page does not say that it lists every call.

- **Anthropic (Claude Code documentation), product documentation: Manage costs effectively, as served in November 2026** — `https://code.claude.com/docs/en/costs`, Track your costs, Plan usage breakdown
  > recent usage attributed to skills, subagents, plugins, and individual MCP servers, each shown as a percentage of the total.

  The page says /usage attributes recent usage to skills, subagents, plugins and individual MCP servers, each as a percentage of the total, an MCP server's share counting only the requests that consumed one of its tool results; its recommendations each start with a share of recent usage of at least 10 %, a share that tells how much of the usage the row applies to, not how much the change saves, and one request can count toward several rows. A neighbouring breakdown: of the recent usage of the last 24 hours or 7 days by component, not of one run by step, which bears on the decision to break spend down before choosing a lever, not on the claim's comparison; it counts no tool calls and names no budget. Conditions: Pro, Max, Ultra, Team and Enterprise plans; the last 24 hours or 7 days; approximate figures from local session history on this machine, usage from other devices and claude.ai not included; before v2.1.222 an MCP server's share was overstated after one call to it.

## Fewer agents for the same work

### F-01

Split work across several agents only where it divides into independent parts; keep a task whose steps run in sequence over a shared context in one agent.

Nearest published test: Kim et al., Towards a Science of Scaling Agent Systems, § 4.2: multi-agent against single-agent systems by task decomposability under matched tokens on six agentic benchmarks, two of them coding; it measures benchmark accuracy, not tokens at equal quality, and tests neither shared context as such nor Claude Code workflows.

- **Kim et al., preprint, arXiv:2512.08296v3 [cs.AI] 8 Apr 2026** — `https://arxiv.org/pdf/2512.08296`, Towards a Science of Scaling Agent Systems, Section 4.2 Main Results, the paragraph MAS exhibits domain-dependence with architectural variation for the PlanCraft figures and the run-in heading Domain Complexity Moderates Coordination Efficacy, its second paragraph, for the quote, and Section 4.3 Scaling principles, the run-in heading Overhead Scales Non-Linearly with Task Complexity, for the token overhead, and Section 1 Introduction, for the mechanism the authors name
  > the critical factor is task decomposability: Finance Agent (D = 0.41) achieves +80.8% gains through parallelizable subtask structure, whereas PlanCraft (D = 0.42) degrades by -70% due to strict sequential dependencies despite similar complexity scores.

  With total tokens matched across multi-agent and single-agent systems, multi-agent systems gained up to +80.8% on Finance Agent and degraded under all four multi-agent architectures on PlanCraft, from −39.1% to −70.0%, and the authors name task decomposability the critical factor, Finance Agent's parallelizable subtask structure against PlanCraft's strict sequential dependencies at similar complexity scores; Section 4.3 puts the overhead of the multi-agent architectures at 58% to 515%, which it calls 1.6–6.2× the token budget of a single agent at matched performance; it bears on the claim by pointing its way on both halves, a single agent ahead on the sequential task and the multi-agent teams spending more tokens, though its multi-agent arms are teams of four architectures on whole tasks, not one agent per sequential step, and its Section 1 names the mechanism, a single agent keeping every reasoning step in one memory stream where a multi-agent system has to compress the global context into messages between agents, a condition its tests do not vary by itself. Conditions: Six agentic benchmarks, three LLM families, a single agent against four multi-agent architectures, total tokens matched in the main comparison; benchmark accuracy, Finance Agent and PlanCraft at similar complexity scores of 0.41 and 0.42; not Claude Code workflows.

- **Anthropic Engineering, engineering blog, Published Jun 13, 2025** — `https://www.anthropic.com/engineering/multi-agent-research-system`, How we built our multi-agent research system, Benefits of a multi-agent system, the paragraph There is a downside
  > Further, some domains that require all agents to share the same context or involve many dependencies between agents are not a good fit for multi-agent systems today. For instance, most coding tasks involve fewer truly parallelizable tasks than research, and LLM agents are not yet great at coordinating and delegating to other agents in real time. We’ve found that multi-agent systems excel at valuable tasks that involve heavy parallelization

  States that multi-agent architectures burn through tokens fast, agents typically using about 4× more tokens than chat interactions and multi-agent systems about 15× more, that some domains that require all agents to share the same context or involve many dependencies between agents are not a good fit for multi-agent systems today, that most coding tasks involve fewer truly parallelizable tasks than research, and that multi-agent systems excel at valuable tasks with heavy parallelization, information beyond one context window and many complex tools; it bears on the claim by pointing its way on both halves without a test, a judgement of which work suits several agents and token figures that set agents and multi-agent systems against chats, not one agent against an agent per step on the same shared-context work, and it prescribes no single agent. Conditions: Anthropic's research system as of June 2025; the same section says multi-agent research systems excel especially for breadth-first queries, reports a multi-agent system with a Claude Opus 4 lead and Claude Sonnet 4 subagents outperforming single-agent Claude Opus 4 by 90.2% on its internal research eval, and states that multi-agent systems need tasks valuable enough to pay for the increased performance.

### F-02

Give one agent several items of one kind, such as a pack of six claims to check, all remarks of one review or a dozen failing tests to triage, rather than one agent per item.

Nearest published test: Cheng, Kasai and Yu, Batch Prompting, § 3.3: several samples per call against one per call on ten datasets, cost down up to 5× at equal or better accuracy; it batches samples in one API call without tools, not tool-using agents checking claims or review remarks.

- **Cheng, Kasai, Yu, preprint, arXiv:2301.08721v2 [cs.CL] 24 Oct 2023; the page names no venue** — `https://arxiv.org/pdf/2301.08721`, Batch Prompting: Efficient Inference with Large Language Model APIs, Section 3.3 Main Results, Figure 2 and Table 1, and Section 4.1 Number of Batch Samples, Figure 3
  > Table 1 shows that batch prompting (with the best b, i.e., the number of samples in each batch) performs comparably or even better than standard prompting over all ten datasets. We thus recommend that LLM users consider applying batch prompting to save money and time while maintaining good performance in realistic applications.

  Batch prompting reduced the token and time costs of Codex up to 5× with six samples in each batch, and with the best number of samples per batch performed comparably or even better than standard prompting over all ten datasets, while Section 4.1 reports performance typically decreasing as the batch grows, with a significant drop at six samples on four of five datasets, and suggests fewer than six given twelve in-context examples; the authors recommend batch prompting to save money and time; it bears on the claim both ways for items packed into one call: its way on tokens; both ways on accuracy at the best batch size, where Table 1 has batch prompting below standard prompting on six of the ten datasets and above it on four; against it on accuracy as the batch grows, six samples being the size of the claim's packs of claims; and it is silent on tool-using agents. Conditions: Codex (code-davinci-002) with 12-shot chain-of-thought exemplars on ten commonsense QA, arithmetic reasoning and NLI/NLU datasets, batches of up to six samples, the steepest drop in Table 1 on AQuA, from 46.1 to 42.1; the abstract adds that the benefits hold for GPT-3.5 and GPT-4, and the paper names task complexity and lengthy input contexts as able to lower performance.

- **Jianzhe Lin, Maurice Diesendruck, Liang Du, Robin Abraham, peer-reviewed paper, Published as a conference paper at ICLR 2024** — `https://arxiv.org/pdf/2309.00384v3`, BatchPrompt: Accomplish More with Less, the abstract of the PDF, version 3
  > Simple batching can degrade performance, especially as batch size increases, and data points can yield different answers depending on their position within a prompt.

  Simple batching can degrade performance, especially as batch size increases, and data points can yield different answers depending on their position within a prompt, while with Batch Permutation and Ensembling and Self-reflection-guided Early Stopping, at batch size 32, it used 15.7% of the LLM calls and 27.4%, 18.6% and 30.8% of the tokens with Boolq accuracy 90.6% → 90.9%, QQP 87.2% → 88.4% and RTE 91.5% → 91.1% against single-data prompting; it bears against the claim's quality half for a plain pack, which loses accuracy as it grows, the recovery coming from majority votes over permuted batches that the rule does not prescribe and that spend more tokens than a plain pack, and it is silent on tools and agents. Conditions: Boolq, QQP and RTE, batch size 32 for the reported figures, the abstract naming no batch size at which plain batching begins to lose accuracy; data points classified in one prompt, with no tools and no agents.

- **Jingxuan Chen, Mohammad Taher Pilehvar, Jose Camacho-Collados (Cardiff University), preprint, arXiv 2603.22608v3, 11 Nov 2026** — `https://arxiv.org/abs/2603.22608`, Understanding LLM Performance Degradation in Multi-Instance Processing: The Roles of Instance Count and Context Length, Abstract
  > The results show that all LLMs follow a pattern of slight performance degradation for small numbers of instances (≈20–100), followed by a performance collapse on larger instance counts.

  All LLMs tested showed a slight performance degradation for small numbers of instances (≈20–100) in one input, followed by a collapse at larger instance counts, and the number of instances had a stronger effect on the results than context length, which is associated with the degradation too; it bears against the claim's quality half from about twenty items, the abstract naming slight degradation for about 20 to 100 instances, and it scores one aggregated answer over all instances, not a verdict per item, with no tools and no agents. Conditions: Sixteen LLMs on tasks they solve well one at a time, such as the sentiment of many movie reviews in one input, an output counted correct only when its aggregated answer matches the ground truth; no tools.

### F-03

When more is wanted from each source, add fields to the per-source result schema and keep the number of agents as it is.

Nearest published test: Loem and Hosaka, Joint Extraction Matters, § 4.2: one prompt for all fields against one prompt per field, two to six fields, joint extraction more accurate; vision-language models reading document images in single prompts, not agents reading sources with tools.

- **Mengsay Loem, Taiju Hosaka (Sansan, Inc.), preprint, arXiv 2503.16868v1, 21 Mar 2025** — `https://arxiv.org/abs/2503.16868`, Joint Extraction Matters: Prompt-Based Visual Question Answering for Multi-Field Document Information Extraction, 4.2 Effect of Increasing the Number of Target Fields, Figure 2, and Tables 5 and 7 for the field-level figures
  > Across all evaluated conditions, joint extraction maintains higher accuracy than separate extraction, even as the query size grows. In contrast, separate extraction accuracy declines more rapidly for larger numbers of fields, likely due to errors compounding with each additional independent query.

  As the number of fields in one prompt grew from two to six, joint extraction kept higher document-level accuracy than separate extraction across all evaluated conditions, while separate extraction declined more rapidly, which the authors attribute, as likely, to errors compounding with each additional independent query; it bears on the claim's accuracy half both ways: its way on document-level accuracy, and against the claim's every-field wording in its field-level tables, where Table 5 has Address at 0.98 under separate and 0.95 under joint extraction for one of its two models and Table 7 has Cash, asked together with weakly related fields, at 0.71 under separate and 0.60 under joint extraction for one of its two models; it measures no tokens, its Limitations naming the overhead of a longer joint prompt and of repeated separate prompts without measuring either, and it tests prompts, not agents. Conditions: Section 4.2 on CORDv2 receipts, two to six fields per prompt, document-level accuracy counting a receipt correct when all specified fields are; Figure 2 shows Llama-3.2-11B-Vision-Instruct and Qwen2-VL-2B-Instruct, and GPT-4o, which the paper evaluates elsewhere, is not in it.

- **Guijin Son, Sangwon Baek, Sangdae Nam, Ilgyun Jeong, Seungone Kim, preprint, arXiv 2402.11597v2, 6 Jun 2024** — `https://arxiv.org/abs/2402.11597`, Multi-Task Inference: Can Large Language Models Follow Multiple Instructions at Once?, Abstract, and Section 5.2 Inference Latency with the appendix paragraph Hardware Specifications, for where time was measured
  > contrary to the expectation that LLMs would perform better when tasks are divided, we find that state-ofthe-art LLMs, such as L LAMA -2-C HAT-70B and GPT-4, show up to 7.3% and 12.4% improved performance with M ULTI -TASK I NFER ENCE compared to S INGLE -TASK I NFERENCE on the MTI B ENCH.

  On MTI Bench, whose tasks each involve 2 to 3 sub-tasks, multi-task inference reduced total inference time by ×1.46 on average, and state-of-the-art LLMs such as Llama-2-Chat-70B and GPT-4 showed up to 7.3% and 12.4% improved performance against single-task inference; it bears on the claim's accuracy half both ways, its way for the strongest models, against it for smaller open-source models on the paper's Free-Form Generation subset, which the authors conjecture comes from weaker dependence between sub-tasks, and on the claim's token half it offers a neighbouring measure alone, inference time, which Section 5.2 measured on four Tulu models of 7b to 65b parameters, with no count of tokens; it is silent on agents and on more than three parts. Conditions: MTI Bench, 5,000 instances across 25 tasks of 2 to 3 sub-tasks each, 11 LLMs evaluated one-shot, the gains stated for the strongest models, while on the Free-Form Generation subset, Table 8, smaller open-source models did better with single-task inference by 0.02 to 0.15 and GPT-4 differed by 0.01; NLP sub-tasks in calls, not schema fields filled by agents.

### F-04

Brief an agent that checks a pack of claims to mark a verdict partial whenever its reason names a limit of its coverage, and to check each rejection against the current branches and running environments, not only the text given.

- **Zhibin Gou, Zhihong Shao, Yeyun Gong, Yelong Shen, Yujiu Yang, Nan Duan, Weizhu Chen (Tsinghua University, Microsoft), peer-reviewed paper, Published as a conference paper at ICLR 2024; arXiv 2305.11738v4** — `https://arxiv.org/abs/2305.11738`, CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing, 1 Introduction, for the quoted finding, 4.1 Free-form Question Answering, Results, for the F1 figures
  > our results underscore the unreliability of all tested LLMs, when it comes to validating their own results. We observe that exclusive reliance on self-correction without external feedback may yield modest improvements or even deteriorate performance.

  The authors state that their results underscore the unreliability of all tested LLMs at validating their own results, and that exclusive reliance on self-correction without external feedback may yield modest improvements or even deteriorate performance; on free-form question answering CRITIC improved F1 by 5.6 on text-davinci-003 and 7.7 on ChatGPT, while the models' own critiques contributed −0.03 and +2.33 F1; it bears on the claim's second half by pointing its way, a check through outside tools beating the model's own critique, though there a model checks and revises its own answer rather than a rejection of a claim given to it, and it is silent on packs and on marking a verdict partial. Conditions: Free-form question answering for the F1 figures, with text-davinci-003 and ChatGPT, where the authors find CRITIC working better with the more powerful LLM and the models' own critiques falling short of the initial output; the paper also covers mathematical program synthesis and toxicity reduction and LLaMA-2 7B, 13B and 70B; the external tools are search engines and code interpreters.

- **Jingxuan Chen, Mohammad Taher Pilehvar, Jose Camacho-Collados (Cardiff University), paper, arXiv 2603.22608v3, 11 Nov 2026** — `https://arxiv.org/abs/2603.22608`, Understanding LLM Performance Degradation in Multi-Instance Processing: The Roles of Instance Count and Context Length, Abstract, and Section 5.2 with Table 3 for the instance-level variant
  > The results show that all LLMs follow a pattern of slight performance degradation for small numbers of instances (≈20–100), followed by a performance collapse on larger instance counts.

  All LLMs tested showed a slight performance degradation for small numbers of instances (≈20–100) in one input, followed by a collapse at larger counts, instance count weighing more than context length; it bears on the claim by naming the number of items as what weakens answers in a pack, its degradation finding is scored on one aggregated answer over all instances, and a variant in its Section 5.2 asks for instance-level predictions and counts the wrong ones in Table 3, as a failure analysis; it tests no instruction that marks or prevents weaker verdicts. Conditions: Sixteen LLMs on tasks they solve well one at a time, such as the sentiment of many movie reviews in one input, an output counted correct only when its aggregated answer matches the ground truth; no tools.

- **Jianzhe Lin, Maurice Diesendruck, Liang Du, Robin Abraham, peer-reviewed paper, Published as a conference paper at ICLR 2024** — `https://arxiv.org/abs/2309.00384`, BatchPrompt: Accomplish More with Less, Abstract
  > Simple batching can degrade performance, especially as batch size increases, and data points can yield different answers depending on their position within a prompt.

  Simple batching can degrade performance, especially as batch size increases, and data points can yield different answers depending on their position within a prompt; majority voting over permuted batches with self-reflection-guided early stopping made BatchPrompt at batch size 32 competitive with or higher than single-data prompting while using far fewer LLM calls and input tokens; it bears on the claim by showing accuracy lost to packing regained by means other than this rule's two instructions, and it tests neither instruction. Conditions: Boolq, QQP and RTE, batch size 32 for the reported figures; data points classified in one prompt, with no tools and no agents.

### F-05

Let each skeptic judge a verdict on its own, and call an arbiter only on a refutation; give a low-stakes verdict one skeptic holding every lens, and spend none where a later step checks the verdict anyway.

- **Choi, Zhu, Li, peer-reviewed paper, arXiv:2508.17536v2 [cs.CL] 23 Oct 2025; 39th Conference on Neural Information Processing Systems (NeurIPS 2025)** — `https://arxiv.org/pdf/2508.17536`, Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?, Abstract, for the finding, Section 3.2 Key Observations, for the sentence on the single-agent baseline, and Table 1, for the averages
  > Surprisingly, we find that Majority Voting accounts for most of the performance gains in MAD. In fact, in most cases, majority voting without any debate performs on par with MAD, as seen in Figure 2.

  The abstract finds that majority voting alone accounts for most of the performance gains typically attributed to multi-agent debate, across seven NLP benchmarks. Section 3.2 states that debate consistently outperforms the single-agent baseline, while in Table 1 a debate configuration can average below the single agent, Centralized MAD with two rounds at 0.6551 against 0.7205 on Qwen2.5-7B-Instruct. In the same table five agents voting without debate average 0.7691 against the single agent's 0.7205 on Qwen2.5-7B-Instruct and 0.7242 against 0.6203 on Llama3.1-8B-Instruct. It bears against the claim's second part as a neighbouring question: several agents voting score above one agent, on answers to benchmark questions and not on low-stakes verdicts. It is silent on an arbiter called only on refutation and on a check that a later step makes. Conditions: Seven benchmark datasets; Qwen2.5-7B-Instruct and Llama3.1-8B-Instruct, five agents in 2-, 3- and 5-round debates in the main comparison, with Qwen2.5-32B-Instruct in Section 6 still drawing most of its gains from majority voting; answer accuracy on questions, not verdicts on claims.

### F-06

When tuning a workflow, check each pair of neighbouring steps: keep apart a pair that divides, merge into one agent a pair that runs in sequence over one context, and record each verdict with its measured difference in tokens and time.

- **Kim et al., preprint, arXiv:2512.08296v3 [cs.AI] 8 Apr 2026** — `https://arxiv.org/pdf/2512.08296`, Towards a Science of Scaling Agent Systems, Section 6 Conclusion, and Section 4.3 Scaling principles, the run-in heading Overhead Scales Non-Linearly with Task Complexity, for the token overhead
  > Performance gains vary substantially by task structure, from +80.8% on Finance Agent to −70.0% on PlanCraft, demonstrating that coordination benefits depend on task decomposability rather than team size.

  Performance gains varied by task structure from +80.8% on Finance Agent to −70.0% on PlanCraft, which the authors read as coordination benefits depending on task decomposability rather than team size; it bears on the claim by pointing its way on result quality, a sequential task faring worse under coordination, and it compares whole tasks under matched total budgets, not neighbouring steps of one workflow, the passage naming no tokens, though Section 4.3 puts the overhead of the multi-agent architectures at 58% to 515%, which it calls 1.6–6.2× token budgets relative to a single agent at matched performance. Conditions: 260 configurations, six agentic benchmarks, three LLM families, matched total tokens; benchmark accuracy.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, How a workflow runs > Prompt caching in a fan-out
  > Two agents that run with the same model, effort level, agent type, tools, output schema, and working directory build the same tools-and-system-prompt prefix, so an agent that starts after a matching sibling's response has begun reads that sibling's cache on its first request.

  Two agents of one run with the same model, effort level, agent type, tools, output schema and working directory build the same tools-and-system-prompt prefix, and an agent that starts after a matching sibling's response has begun reads that sibling's cache on its first request; a workflow agent's cache holds five minutes by default; it bears against the claim's tokens half in part, since a separate agent for the second step that matches its sibling reads its system prefix from cache, which narrows what a merge saves, and the passage is silent on the context one step hands to the next and on result quality. Conditions: Claude Code workflow agents matching on model, effort level, agent type, tools, output schema and working directory; a cache held five minutes by default, one hour with subagentPromptCacheTtl set to 1h, whose writes the API bills at a higher rate.

- **Anthropic Engineering, engineering blog, Published Jun 13, 2025** — `https://www.anthropic.com/engineering/multi-agent-research-system`, How we built our multi-agent research system, Benefits of a multi-agent system, the paragraph There is a downside
  > some domains that require all agents to share the same context or involve many dependencies between agents are not a good fit for multi-agent systems today

  States that some domains that require all agents to share the same context or involve many dependencies between agents are not a good fit for multi-agent systems today, in the paragraph that puts the token use of multi-agent systems at about 15× that of chats against about 4× for agents; it bears on the claim as an unmeasured judgement pointing its way on which work suits one agent, and it says nothing of pairs of steps, of merging or of a measured saving. Conditions: Anthropic's research system as of June 2025.

### F-07

Split a bounded research question, one whose themes can be listed before launch, among a few researchers, one per theme, and send all their proposals to one skeptic.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows, § Research a topic across many sources, with § Run a bundled workflow and § Bundled workflows on /deep-research
  > Fan out readers across changelogs, issues, and docs, then synthesize.

  The section describes a research workflow that fans readers out across changelogs, issues and docs and then synthesizes, with an example prompt that reads three competitors' public docs and recent changelog entries in parallel and then compares the approaches, and says that the bundled /deep-research workflow does this. The same page describes /deep-research as fanning out web searches on a question across several angles, fetching and cross-checking the sources it finds, voting on each claim and returning a cited report with the claims that didn't survive cross-checking filtered out, and says that when its verifier agents can't check a claim, as after a rate limit or an API error, the report lists that claim as unverified. It is a neighbouring design, not a test of the claim's comparison: one question split by angle, close to a split by theme, with each claim checked by verifier agents; the page does not say how many claims one verifier sees, and gives no tokens and no share of claims kept for this design or any other. Conditions: Claude Code dynamic workflows as documented in November 2026; /deep-research requires the WebSearch tool; an example prompt and a bundled workflow offered to users, with no comparison and no measurement.

- **Cheng, Kasai, Yu (authors), preprint: Batch Prompting: Efficient Inference with Large Language Model APIs, arXiv:2301.08721v2, 24 Oct 2023; the page names no venue** — `https://arxiv.org/pdf/2301.08721`, Section 3 Experiments, its opening paragraph, Section 3.3 Main Results, Table 1, Section 4.1 Number of Batch Samples
  > Table 1 shows that batch prompting (with the best b, i.e., the number of samples in each batch) performs comparably or even better than standard prompting over all ten datasets. We thus recommend that LLM users consider applying batch prompting to save money and time while maintaining good performance in realistic applications.

  The passage reports that batch prompting, several samples in one prompt at the best batch size b, performs comparably or even better than standard prompting, one sample per call, over all ten datasets, and recommends it to save money and time; Table 1 itself has batch prompting below standard prompting on six of the ten datasets (StrategyQA 73.3 to 71.0, SVAMP 83.7 to 81.3, AQuA 46.1 to 42.1, AddSub 86.6 to 84.8, RTE 76.9 to 74.7, SST-5 51.3 to 49.7) and above it on four; the opening of Section 3 reports at most 5x token and time efficiency with six samples in a batch; Section 4.1 reports that performance typically decreases as b increases, with a significant drop at b = 6 across four of five datasets, and suggests b < 6 given 12 in-context examples. It bears on the claim both ways, by analogy from batched questions to proposals before one skeptic: its way on cost, fewer calls spending fewer tokens; against it on keeping results, accuracy falling as the batch grows, while the claim puts 10 to 60 proposals before one skeptic. Its comparison is of batched questions with one question per call, measured by accuracy, not of research schemes measured by proposals upheld, and it is silent on agents that use tools and on researchers split by theme. Conditions: OpenAI Codex (code-davinci-002) with 12-shot in-context exemplars and chain-of-thought steps on ten commonsense, arithmetic and NLI/NLU datasets, five of them on their first 300 test samples; batches of 2, 3, 4 and 6 samples inside one API call, not agents, while the claim's scope puts 10 to 60 proposals before one skeptic; Table 1 at the best batch size per dataset; preprint version 2 of 24 Oct 2023, the page naming no venue.

## Quality guards

### G-01

Before a fan-out, run one item through every step that has never run, and launch the parallel items only after it passes.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, Manage runs > Cost
  > To gauge the spend before committing to a large task, run the workflow on a small slice first: one directory instead of the whole repo, or a narrow question instead of a broad one.

  Advises running the workflow on a small slice first, one directory instead of the whole repo or a narrow question instead of a broad one, to gauge the spend before committing to a large task, and notes that a run can be stopped from the /workflows view, usually without losing completed work; it bears on the claim by pointing its way on trying a small part first, and it names spend as the purpose and is silent on defects of a step and on holding a launch until a pass. Conditions: Claude Code workflows as documented in November 2026; the purpose named is gauging spend, not finding defects.

### G-02

Before a new or cheaper scheme takes over a series, pilot it on three to five finished batches; a blind judge compares each unit with the old output; each kind of loss becomes a brief demand, and the pilot repeats until none is unexplained.

- **Anthropic (Claude Code docs), product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, Manage runs > Cost
  > To gauge the spend before committing to a large task, run the workflow on a small slice first: one directory instead of the whole repo, or a narrow question instead of a broad one.

  Advises running the workflow on a small slice first, one directory or a narrow question, to gauge the spend before committing to a large task; it bears on the claim by pointing its way on trying a new scheme on a part first, and it names spend as the purpose and is silent on comparing a new scheme's outputs with the old ones and on a blind judge. Conditions: Claude Code workflows as documented in November 2026; the purpose named is gauging spend.

- **Ante Kapetanovic, Kemal Altwlkany, Andro Mercep, Tomislav Duricic, Emanuel Lacic (Infobip), peer-reviewed paper, CIKM '26, Rome (Proceedings of the 35th ACM CIKM); arXiv 2608.25869v1, 26 Aug 2026** — `https://arxiv.org/abs/2608.25869`, Anchoring Bias in LLM-as-a-Judge Systems: Prior Scores Compromise Evaluation Independence, Abstract
  > On categorical industry data with human-labeled ground truth, anchored metadata blocks 48% of error corrections and flips 10.18% of correct judgments toward assigned wrong label, demonstrating the bias extends beyond numerical scoring to categorical decisions.

  Prior scores, even when included only as context metadata, anchored judgments and shifted ratings toward their values, seven of the eight evaluated models showing 95% intervals below zero for the total anchored-metadata effect; on categorical industry data, anchored metadata blocked 48% of error corrections and flipped 10.18% of correct judgments toward the assigned wrong label, and neither chain-of-thought nor a warning to disregard the metadata reduced the total effect, though the warning improved the paired accuracy effect in the industry experiment; it bears on a condition the claim holds fixed, the blindness of the pilot's judge, as a neighbouring question pointing its way, earlier evaluations in a judge's context pulling its verdict, and it is silent on a pilot against no pilot and tests no label of old and new outputs. Conditions: Eight models, 192,000 attempted evaluations (185,271 successful) of 20 fixed texts, plus categorical industry data with human-labelled ground truth; the cue is revision, attempt and prior-score fields, and the authors say an effective mitigation must be validated for the intended model and the specific task or domain.

### G-03

Run worker agents' tests in a harness that refuses connections beyond the loopback interface and reads of credentials, so a test an agent writes or runs can reach only what listens on its own machine.

No published source was found that bears on this rule's own point.

### G-04

Reject an outcome that carries no reason: a failing test names its mechanism and anchors it in a line of code, and a skip names what the environment lacked and does not count as coverage.

No published source was found that bears on this rule's own point.

### G-05

Give an independent verifier the task and the result and withhold the author's claims; it anchors each finding in a quoted line. One fix round follows, then a recheck of the closures only; before it the author sweeps whole any group the verifier found incomplete.

Nearest published test: Zhang et al., Rethinking Verification in Agent Harnesses, § 5.4: a fresh-context critic given task and changes against one also given the agent's trajectory, on Terminal-Bench, SWE-bench Verified and VisualBench; it measures task accuracy after one revision, not the share of defects found, and a trajectory carries more than the author's claims.

- **Zhengxin Zhang, Erkang Zhu, Yin Lin, Claire Cardie, Bolin Ding, Jingren Zhou (Cornell University, Alibaba Group), preprint, arXiv 2610.34577v1, 25 Oct 2026** — `https://arxiv.org/abs/2610.34577`, Rethinking Verification in Agent Harnesses, 5.4 L3: Independent review, with Section 3 for the two critic strategies and Tables 2 and 3, rows 14 to 17, for the average accuracy gains
  > Across the three benchmarks, the full trajectory does not consistently improve outcomes, and trajectory-based designs incur 29–43% higher critic cost on TB and SWE. Overall, we recommend task requirements and changes as the default context for a separate, low-cost critic.

  Across Terminal-Bench, SWE-bench Verified and VisualBench, giving the critic the agent's full trajectory did not consistently improve outcomes, and trajectory-based designs incurred 29–43% higher critic cost on TB and SWE; on VisualBench changes-based review outperformed trajectory-based review, +21.2 against +13.2 points of net preference without required visual inspection; the authors recommend task requirements and changes as the default context for a separate critic; Tables 2 and 3 also set critics whose checks are guided by the task requirements alone, Task-first, against critics guided also by the agent's assumptions and claims, Claim-guided: the average accuracy gain is +6.9 against +5.9 with the changes and +9.5 against +8.4 with the trajectory on Terminal-Bench, and +6.6 against +5.1 with the changes and +3.9 against +6.1 with the trajectory on SWE-bench Verified. It bears on the claim both ways: task-first review is ahead in three of those four pairs and behind in the fourth, and on VisualBench the review without the trajectory is ahead. The measures are task accuracy after a revision and net preference, not the share of defects found, the claim-guided critic is told to follow the agent's claims where the claim speaks of their presence in the prompt, and a trajectory carries more than the author's claims. Conditions: Seven frontier coding models on Terminal-Bench, SWE-bench Verified and VisualBench; a critic starting in a fresh context, the independent review layer L3; task accuracy and expert net preference, with required visual inspection changes-based review leading +23.8 against +21.6.

- **Shehzaad Dhuliawala, Xian Li, et al. (Meta AI, ETH Zürich), preprint, arXiv 2309.11495v2, 25 Sep 2023** — `https://arxiv.org/abs/2309.11495`, Chain-of-Verification Reduces Hallucination in Large Language Models, 4.3 Results, the run-in heading Factored and 2-step CoVe improve performance
  > All these results support our hypothesis that verifying questions should not attend to the original baseline response as they may be prone to repeating it (as the joint method can do).

  Answering verification questions without the baseline response in context, factored CoVe, improved on answering them with it, joint CoVe, across all tasks, for example FActScore 60.8 → 63.7 in longform generation; the authors read this as support for verifying questions not attending to the original response, which they may be prone to repeat; it bears on the claim by pointing its way on keeping the earlier answer out of the checker's context, though the checker is the same model as the author and the measure is hallucination, not defects found. Conditions: Llama 65B, few-shot, greedy decoding, on Wikidata, Wiki-Category, MultiSpanQA and longform generation; precision and FActScore.

- **Ante Kapetanovic, Kemal Altwlkany, Andro Mercep, Tomislav Duricic, Emanuel Lacic (Infobip), peer-reviewed paper, CIKM '26, Rome (Proceedings of the 35th ACM CIKM); arXiv 2608.25869v1, 26 Aug 2026** — `https://arxiv.org/abs/2608.25869`, Anchoring Bias in LLM-as-a-Judge Systems: Prior Scores Compromise Evaluation Independence, Abstract
  > On categorical industry data with human-labeled ground truth, anchored metadata blocks 48% of error corrections and flips 10.18% of correct judgments toward assigned wrong label, demonstrating the bias extends beyond numerical scoring to categorical decisions.

  Prior scores, even when included only as context metadata, shifted a judge's ratings toward their values; on categorical industry data, anchored metadata blocked 48% of error corrections and flipped 10.18% of correct judgments toward the assigned wrong label; it bears on the claim by pointing its way, what a judge sees of an earlier evaluation pulling its verdict, and it does not test an author's claims as the cue. Conditions: Eight models, 192,000 attempted evaluations (185,271 successful) of 20 fixed texts, plus categorical industry data with human-labelled ground truth; the cue is revision, attempt and prior-score fields.

### G-06

After parts are built in parallel, each builder in its own write zone under one naming contract, run one critic over the assembled whole and one verifier of the contracts between parts before the next step, besides any per-part checks.

- **Kim et al., preprint, arXiv:2512.08296v3 [cs.AI] 8 Apr 2026** — `https://arxiv.org/pdf/2512.08296`, Towards a Science of Scaling Agent Systems, Section 1 Introduction, the third pattern, architecture-dependent error amplification, and Section 4.3 Scaling principles, the run-in heading Error Amplification Exhibits Architecture-Dependent Catastrophic Failure Modes, for the regression
  > Independent systems amplify trace-level errors 17.2× through unchecked error propagation, where individual mistakes cascade to the final output. Centralized coordination, however, contains this to 4.4× by enforcing validation bottlenecks that intercept errors before aggregation.

  Independent multi-agent systems amplified trace-level errors 17.2× through unchecked error propagation, individual mistakes cascading to the final output, and centralized coordination contained this to 4.4× by enforcing validation bottlenecks that intercept errors before aggregation; it bears on the claim by pointing its way on a check placed where parts are assembled, though the regression of Section 4.3 finds error amplification no significant predictor of performance once other coordination metrics are controlled, and it compares whole architectures and tests no critic over an assembled result and no verifier of contracts. Conditions: 260 configurations, six agentic benchmarks, three LLM families, the Conclusion calling the amplification a directional pattern; whole architectures compared, not checks of one assembled result, the authors explaining the performance differences by efficiency and overhead rather than error propagation per se.

- **Zhengxin Zhang, Erkang Zhu, Yin Lin, Claire Cardie, Bolin Ding, Jingren Zhou (Cornell University, Alibaba Group), preprint, arXiv 2610.34577v1, 25 Oct 2026** — `https://arxiv.org/abs/2610.34577`, Rethinking Verification in Agent Harnesses, Abstract
  > Completion gates can yield larger gains but may substantially increase cost. Independent review by a critic offers a more favorable accuracy–cost tradeoff, improving average accuracy by 5.9–9.5 percentage points on TB and 3.9–6.6 on SWE

  Independent review by a critic improved average accuracy by 5.9–9.5 percentage points on TB and 3.9–6.6 on SWE at 1.13–1.25× and 1.00–1.04× baseline cost, which the authors call a more favorable accuracy–cost tradeoff than completion gates; it bears on the claim by pointing its way on an independent critic, though the critic reviews one agent's work, not parts assembled from several, and the passage is silent on defects that per-part checks passed. Conditions: Seven frontier coding models on Terminal-Bench and SWE-bench Verified, 17 designs in four layers; average accuracy.

### G-07

After the agents finish, the orchestrator runs the deterministic checks itself, such as the write-zone check, the schema check and the tests, accepts the run on their exit codes, and in its account of the run names each check with its command and exit status and each check that did not run as not run.

No published source was found that bears on accepting the run on the exit codes of the checks the orchestrator ran; the sources below bear on its account, which names each check and each check that did not run.

- **Drew, Cunningham and Wolfe, paper: When and why might a CAD system interfere with visual search?, 2012** — `doi:10.1016/j.acra.2012.05.013`, Abstract; row R18 of the research report (`experiment`, fit transfer)
  > do not combine with observers' unaided performance in a straightforward manner

  With a computer-aided detection system that marked 75 % of targets and 10 % of distractors, 47 naive observers searching noise images missed unmarked targets more often and searched less of the display; the quoted words are the authors' on the system's signals. A neighbouring question pointing the claim's way: an item left unmarked beside marked ones drew less search, as a check missing from an account of passing checks would. It tests visual search, not an operator reading a run's account. Conditions: naive observers and noise images; the abstract alone.

- **GitHub, product documentation: Using conditions to control job execution, as served in December 2026** — `https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/using-conditions-to-control-job-execution`; row R38 of the research report (`norm`, fit transfer)
  > A job that is skipped will report its status as "Success". ... It will not prevent a pull request from merging, even if it is a required check.

  The page says a skipped job reports its status as Success and does not block a merge even as a required check. It documents the hazard that naming each check not run guards against, a check that did not run read as a pass; it is no test of an account. Conditions: GitHub Actions as served in December 2026.

- **OPC Foundation, standard: OPC UA Part 4: Services, v1.05, § 7.38 StatusCode** — `https://reference.opcfoundation.org/Core/Part4/v105/docs/7.38`, read in full; row R38 of the research report (`norm`, fit transfer)
  > the associated results may be used

  The severity of a StatusCode takes three values: Good, whose associated results may be used; Uncertain, whose results might not be suitable for some purposes; and Bad, whose associated results cannot be used. A norm that keeps a result that may be used apart from one that is uncertain or bad, which bears on naming a check not run apart from a check that passed; it governs the status of process data, not an orchestrator's account to its operator. Conditions: OPC UA Part 4, version 1.05.

### G-08

Check each factual claim in an agent's report against its source, such as the file, log or page it names, before relaying the claim to a reader.

- **Eran Hirsch, David Wan, Han Wang, Elias Stengel-Eskin, Mohit Bansal, Ido Dagan (Bar-Ilan University, UNC Chapel Hill, University of Texas at Austin), preprint, arXiv 2608.24306v1, 25 Aug 2026** — `https://arxiv.org/abs/2608.24306`, Who is the Agent to Blame? Localizing Faithfulness and Citation Mistakes in Agentic Deep Research, Abstract
  > We find that 84.7% of final-report errors in AI-Q originate at the orchestrator, roughly 31% of them hallucinations and the rest citation mistakes.

  In deep-research systems that orchestrate multiple agents, where information passes through agents and both content and citations can get corrupted, 84.7% of the final-report errors in AI-Q originated at the orchestrator, roughly 31% of them hallucinations and the rest citation mistakes, and almost every agent made many mistakes except those that summarize a single document; it bears on the claim both ways as a neighbouring question, errors reaching the final report through a chain of agents, and most of those in AI-Q arising at the orchestrator itself, the step that relays, rather than in the reports it relays, which a check of those reports against their sources would not catch, and it tests no check of claims before relaying. Conditions: Three top-ranked open-source deep-research systems, the 84.7% figure for AI-Q alone; faithfulness and citation errors in a four-type taxonomy.

- **Anthropic, product documentation, as served in November 2026** — `https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations`, Reduce hallucinations, Basic hallucination minimization strategies, Verify with citations
  > Make Claude’s response auditable by having it cite quotes and sources for each of its claims. You can also have Claude verify each claim by finding a supporting quote after it generates a response. If it can’t find a quote, it must retract the claim.

  Prescribes making Claude's response auditable by having it cite quotes and sources for each of its claims, verify each claim by finding a supporting quote after it generates a response, and retract a claim it cannot find a quote for; it bears on the claim by prescribing a like check of claims against their sources, though there the model checks its own claims, not an orchestrator another agent's, and the page reports no measured effect. Conditions: Claude's own answer over supplied documents; a prompting practice.

- **Pranav Narayanan Venkit, Philippe Laban, Yilun Zhou, Kung-Hsiang Huang, Yixin Mao, Chien-Sheng Wu (Salesforce AI Research, Microsoft Research), preprint, arXiv 2509.04499v1, 2 Sep 2025** — `https://arxiv.org/abs/2509.04499`, DeepTRACE: Auditing Deep Research AI Systems for Tracking Reliability Across Citations and Evidence, Abstract
  > Deep-research configurations reduce overconfidence and can attain high citation thoroughness, but they remain highly one-sided on debate queries and still exhibit large fractions of unsupported statements, with citation accuracy ranging from 40–80% across systems.

  Generative search engines and deep-research agents included large fractions of statements unsupported by their own listed sources, and deep-research configurations, though they reduced overconfidence, still did, with citation accuracy ranging from 40–80% across systems; it bears on the claim by showing how often agents' claims fail against their own sources, and it tests no check before relaying. Conditions: Public web-search engines and deep-research configurations, such as GPT-4.5/5, You.com, Perplexity, Copilot/Bing and Gemini, on debate queries among others; statements judged by an LLM judge validated against human raters.

### G-09

Log each quality step's hit rate, the share of outputs it changed or sent back, beside its cost; before cutting a step, count its hits on past outputs, which needs no pilot, and keep the step while its hits justify its cost.

- **Google (ed. Betsy Beyer et al.; O'Reilly Media), book, Copyright 2017 Google, Inc., published by O'Reilly Media** — `https://sre.google/sre-book/monitoring-distributed-systems/`, Site Reliability Engineering, Chapter 6: Monitoring Distributed Systems, As Simple as Possible, No Simpler
  > The rules that catch real incidents most often should be as simple, predictable, and reliable as possible. Data collection, aggregation, and alerting configuration that is rarely exercised (e.g., less than once a quarter for some SRE teams) should be up for removal.

  Prescribes that the rules that catch real incidents most often be as simple, predictable and reliable as possible, and that data collection, aggregation and alerting configuration that is rarely exercised, less than once a quarter for some SRE teams, be up for removal; it bears on the claim's second half as a neighbouring prescription pointing its way, judging a check by how often it is exercised, and it is silent on the first half, concerns alerts, names complexity as the cost and reports no measured effect. Conditions: Monitoring and alerting of distributed systems; the cost named is a monitoring system so complex that it is fragile, complicated to change and a maintenance burden, not tokens per run.

- **İpek Abasıkeleş-Turgut, Edip Gümüş (Iskenderun Technical University), preprint, arXiv 2610.33198v2, 24 Nov 2026** — `https://arxiv.org/abs/2610.33198`, Deletion Is Not Substitution: Component Attribution in a Layered Prompt-Injection Gateway for LLM Tool Calls, Abstract
  > After reproducing its recorded evaluation exactly, we apply deletion, constant substitution, repair and transplant to its arbitration stage.

  After reproducing a gateway's recorded evaluation, deletion credited its arbitration stage with contributions that differ by more than an order of magnitude depending on how switching it off is defined, whereas constant substitution showed that its verdicts can affect only a few inputs, all attacks, and neither repairing the stage nor replacing it with a much stronger classifier changed the system appreciably, its influence set by its position, not its quality; it bears on the claim's first half both ways, against reading a cut's effect off recorded past outputs by one model of removal, deletion's credit moving by more than an order of magnitude with the definition, and its way on counting the inputs whose verdict the stage can change, as constant substitution did, and it is silent on the second half. Conditions: BARBICAN, one four-tier fail-closed gateway for Model Context Protocol tool calls developed in the authors' group; over thirty instrumented runs over 25,000 prompts, two platforms, an independent check set and six versions of the system; a routed stage in a cascade, a cascade of public classifiers reproducing the finding whenever routing concentrates attacks.

- **Zhengxin Zhang, Erkang Zhu, Yin Lin, Claire Cardie, Bolin Ding, Jingren Zhou (Cornell University, Alibaba Group), preprint, arXiv 2610.34577v1, 25 Oct 2026** — `https://arxiv.org/abs/2610.34577`, Rethinking Verification in Agent Harnesses, Abstract
  > Completion gates can yield larger gains but may substantially increase cost. Independent review by a critic offers a more favorable accuracy–cost tradeoff, improving average accuracy by 5.9–9.5 percentage points on TB and 3.9–6.6 on SWE

  Completion gates can yield larger gains but may substantially increase cost, while independent review by a critic improved average accuracy by 5.9–9.5 percentage points on TB and 3.9–6.6 on SWE at 1.13–1.25× and 1.00–1.04× baseline cost; it bears on the claim by setting each verification design's gain beside its cost, and it measures designs on benchmarks, not a logged hit rate per run. Conditions: Seven frontier coding models on Terminal-Bench and SWE-bench Verified, 17 designs in four layers; benchmark accuracy.

- **Temporal Technologies, framework documentation, as served in November 2026** — `https://docs.temporal.io/develop/python/testing-suite`, Testing - Python SDK, How to Replay a Workflow Execution
  > Download the Event Histories of a representative set of recent open and closed Workflows from each Task Queue, either programmatically using the SDK client or via the Temporal CLI. Run the Event Histories through replay. Fail CI if any error is encountered during replay.

  Recommends, as part of the CI checks of a change to Workflow Definitions, downloading the Event Histories of a representative set of recent open and closed Workflows, running them through replay and failing CI if any error is encountered during replay; it bears on the claim by pointing its way on judging a change by recorded past executions, and it checks the determinism of workflow code, not the removal of a quality step. Conditions: Temporal workflows in the Python SDK; replay succeeds only if the Workflow Definition is compatible with the history from a deterministic point of view.

### G-10

Give a confirming result that no later step checks, such as a claim upheld, a record found consistent or a check found clean, a skeptic of its own.

No published source was found that bears on this rule's own point.

### G-11

While the pilot of G-02 runs beside a live series on the old scheme, pause the live run once the pilot's cost shows a saving above the threshold set before the pilot, and resume the series on the scheme the pilot's comparison accepts.

No published source was found that bears on this rule's own point.

### G-12

Brief G-05's independent verifier to hunt by three lenses: completeness, everything the task asks for is done; meaning kept, no change alters what the original meant; rules, the result keeps each rule the task names.

- **Zhang, Zhu, Lin, Cardie, Ding, Zhou (Cornell University, Alibaba Group), preprint: Rethinking Verification in Agent Harnesses, arXiv:2610.34577v1, 25 Oct 2026** — `https://arxiv.org/abs/2610.34577`, Section 3, the paragraph introducing L3: Independent review, Section 5.4 L3: Independent review
  > We vary the critic’s context and whether its checks are guided by task requirements alone (Task-ﬁrst) or also by the agent’s assumptions and claims (Claim-guided).

  The paragraph describes a separate critic that starts in a fresh context, receives the task specification and the live sandbox, runs its own checks and returns its findings to the agent for revision, and says that the study varies the critic's context, the task and the agent's changes (Changes) or also the agent's execution trajectory (Trajectory), and whether its checks are guided by task requirements alone (Task-first) or also by the agent's assumptions and claims (Claim-guided). Section 5.4 reports that all four L3 designs raised task accuracy, by 5.9 to 9.5 points on TB and 3.9 to 6.6 on SWE, at 1.13 to 1.25 times the baseline cost on TB and 1.00 to 1.04 on SWE, with positive net preference on VisualBench, and recommends task requirements and changes as the default context for a separate, low-cost critic. It is a neighbouring question: it guides a critic's checks by named sources, the task's requirements being the nearest analogue of the completeness lens, and compares critics with no critic and critic contexts with each other by task accuracy, not a brief that names lenses with one that names none by recall of known defects. The paragraph of Section 3 and Section 5.4 hold no guidance on the meaning-kept and rules lenses; the critic prompt "Claim-guided step 1" of Appendix E.4, one of the four designs Section 5.4 reports, tells the critic to ask of each change what it assumes, what it could break and whether it matches the spec's letter, and then what the spec requires that no hunk touches, the nearest analogue of the three lenses. Conditions: seven coding models with Qwen3.7-Plus as the critic, on task subsets of Terminal-Bench 2.1 and SWE-bench Verified, three trials per model and task, and on the 18 tasks of VisualBench; the paper measures task accuracy, net preference and cost, not recall of known defects; preprint version 1 of 25 Oct 2026.

### G-13

Right before the fix step, check each long-lived working copy against the current base branch: fast-forward a copy with no commits of its own, and bring a copy with its own commits up to the base before the fix starts.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Create custom subagents, § Frontmatter reference, field isolation
  > giving it an isolated copy of the repository. By default, the copy branches from your

  The passage says that isolation: worktree runs a subagent in a temporary git worktree, an isolated copy of the repository, which by default branches from the default branch rather than the parent session's HEAD, and that Claude Code can remove the worktree if the subagent makes no changes. It is a neighbouring question: it names the base a temporary copy starts from and says nothing of a copy kept while the base receives commits, of a check before a later step or of conflicts, so it does not speak to the claim's comparison. Conditions: subagents with isolation: worktree in Claude Code as documented in November 2026; the base is a default, the cell linking to the choice of base branch on the worktrees page, which is not saved here; § Subagent names adds that in an interactive session with agent teams enabled a subagent that Claude spawns from the main conversation with a name launches as a teammate in the main session's working directory unless the call is a fork or passes isolation itself, an isolation value in its frontmatter notwithstanding; the passage speaks of one subagent's temporary worktree, not of a copy kept across the steps of a run.

## Concurrency

### P-01

Run at most as many agents at once as the scarcest shared resource holds, such as a test environment or the account's limit; queue the rest visibly, run timing-sensitive work on a quiet machine, and re-run each failure on a free environment before judging it.

- **Anthropic (Gian Segato), engineering blog: Quantifying infrastructure noise in agentic coding evals, Published Feb 5, 2026** — `https://www.anthropic.com/engineering/infrastructure-noise`, How we got here, How this affects measurement, Other sources of variance
  > In our experiments, success rates increased with resource headroom. This was primarily driven by infra error rates dropping monotonically at each step, going from 5.8% at strict enforcement to 0.5% when uncapped.

  In § How we got here, Terminal-Bench 2.0 was run across six resource configurations with the same Claude model, harness and task set. As many as 6% of tasks had failed on pod errors, most unrelated to the model's ability to solve them, and infra error rates fell monotonically from 5.8% at strict enforcement of the per-task specs to 0.5% uncapped (5.8% to 2.1% at 3x headroom, p < 0.001). From 1x through 3x success fluctuated within noise (p = 0.40), most of the tasks that crashed at 1x being ones that would have failed regardless, and the lift of 6 percentage points to uncapped (p < 0.01) came above 3x, put down to approaches that only work with generous allocations. § How this affects measurement reports the direction replicated across Anthropic models with the magnitude varying, and § Other sources of variance names the concurrency level among possible confounders without quantifying it. It bears both ways on the claim's first half, the share of failures that pass on a re-run: a starved resource caused failures in an agent eval, yet most of the tasks it crashed would have failed regardless. It varies each container's resource limit, not the number of agents at once, re-runs no failure, and is silent on wall-clock, the claim's second half. Conditions: Terminal-Bench 2.0 on a Google Kubernetes Engine cluster, six configurations from 1x the per-task specs to uncapped, one Claude model and harness, the direction replicated across Anthropic models with the magnitude varying and not rigorously tested on other models. Container resource limits per task, not concurrency on a shared resource. Most tasks that crashed at 1x would have failed regardless, and success from 1x through 3x stayed within noise (p = 0.40). Post of Feb 5, 2026.

- **Denini Silva, Martin Gruber, Satyajit Gokhale, Ellen Arteca, Alexi Turcotte, Marcelo d'Amorim, Wing Lam, Stefan Winter, Jonathan Bell, preprint: The Effects of Computational Resources on Flaky Tests, arXiv:2310.12132v1, 18 Oct 2023** — `https://arxiv.org/abs/2310.12132`, Abstract, § I Introduction
  > We find that 46.5% of the flaky tests in our dataset are RAFTs, indicating that a substantial proportion of flaky-test failures can be avoided by adjusting the resources available when running tests.

  The abstract reports that 46.5% of the flaky tests in a study of 52 projects and 27 resource configurations are RAFTs, so that a substantial proportion of flaky-test failures can be avoided by adjusting the resources available. § I Introduction defines a RAFT as a test whose failure rates differ with statistical significance under throttling and non-throttling conditions, measured by running tests 300 times on 16 configurations of CPU, memory, disk and network. It finds CPU availability of higher importance than memory and much higher than disk and network, RAFTs more likely below 1 CPU core and 1 GiB of memory, and no significant gain from scaling resources beyond certain configurations, and it calls the finding relevant to tests run on shared hardware whose load varies over time, which can lead to resource contention. It bears on the claim's first half by showing test failures that depend on the resources a machine gives rather than on the code, while the rest of the flaky tests are not RAFTs. It throttles resources rather than varying the number of agents at once, re-runs no failure on a free environment, runs no agents and is silent on wall-clock. Conditions: 52 open-source Java, JavaScript and Python projects, 27 resource configurations in all, the prevalence measured by running each test 300 times on 16 configurations of CPU, memory, disk and network. Flaky tests of CI suites, not agent runs. Preprint v1 of 18 Oct 2023.

- **Apache Software Foundation (Apache Airflow), framework documentation: Pools, Version: 3.4.0** — `https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/pools.html`, Pools
  > Some systems can get overwhelmed when too many processes hit them at the same time. Airflow pools can be used to limit the execution parallelism on arbitrary sets of tasks.

  States that some systems can get overwhelmed when too many processes hit them at the same time, that pools limit the execution parallelism of sets of tasks, and that once a pool's capacity is reached runnable tasks are queued and shown as such in the UI. It bears on the claim by describing the cap and the visible queue of the rule as a scheduler's feature; it counts no failures, measures no run time and says nothing of re-running a failure. Conditions: Apache Airflow 3.4.0 pools in task scheduling against shared systems; no agents and no measurement.

### P-02

With more units than slots, start the next unit the moment a slot frees, up to the documented default caps: 16 concurrent agents in a workflow run, fewer on fewer CPUs, and 20 running Agent-tool subagents per session.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Concurrent subagent limit
  > By default, when 20 subagents are running in a session, spawning another with the Agent tool fails with `Concurrent subagent limit reached`, and the error tells Claude not to retry. Spawning succeeds again when the running count drops below the limit.

  States that by default, when 20 subagents are running in a session, spawning another with the Agent tool fails with `Concurrent subagent limit reached` and the error tells Claude not to retry, and that spawning succeeds again when the running count drops below the limit. It prescribes no order of launch. It bears on the claim by setting the cap within which the Agent tool's slots can be refilled, and it is silent on wall-clock, the claim's measure. Conditions: Claude Code v2.1.217 or later. CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS sets the limit to any positive whole number, and sessions with ultracode active are exempt. The limit blocks only subagents spawned with the Agent tool, yet an in-session fork started with /subtask takes a slot without being blocked, and resuming a finished subagent takes a fresh slot without checking the limit. Workflow agents and agent team teammates follow their own limits. Documentation as served in November 2026.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Behavior and limits
  > Up to 16 concurrent agents by default, fewer when Claude Code has fewer CPUs available, including inside a CPU-limited container.

  States, in the table of constraints the runtime applies to a workflow, up to 16 concurrent agents by default, fewer when Claude Code has fewer CPUs available, including inside a CPU-limited container, the reason given as bounding local resource use. It gives no formula for the CPU case, does not say whether runs started together share the cap, and says nothing of refilling slots. It bears on the claim by setting the cap of a workflow's slots, and it is silent on wall-clock, the claim's measure. Conditions: Workflow runs. CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS sets 1 to 256 on Claude Code v2.1.269 or later. In the same table, agents of a fan-out that share the first agent's prompt-cache prefix start up to 5 seconds after it by default, and a run spawns at most 1,000 agents. Documentation as served in November 2026.

- **Han Lu, Zichen Liu, Shaopan Xiong et al.; Alibaba Group, Shanghai Jiao Tong University, HKUST, preprint: Part II: ROLL Flash - Accelerating RLVR and Agentic Training with Asynchrony, arXiv:2510.11345v1, 13 Oct 2025** — `https://arxiv.org/abs/2510.11345`, §5.1.1 Queue Scheduling, Figure 7
  > queue scheduling reduces average per-step generation time. For example, with 16 redundant prompts and an 8 × 8 configuration (8 prompts, each with 8 responses), the average per-step generation time drops from 125 seconds to 37 seconds (3.4× speedup).

  Under dynamic filtering, with k = 8 responses per prompt and up to 16 additional concurrent prompts, queue scheduling, which keeps GPUs busy, computes rewards promptly and stops generation once enough qualifying samples are in, cut average per-step generation time from 125 s to 37 s (3.4x) at 8 x 8 with 16 redundant prompts against a synchronous baseline that defers reward computation until the entire batch completes generation, with similar gains at larger batch sizes. It bears on the claim by measuring a refill against a batch barrier, a neighbouring question: generation in RL training with redundant prompts and filtering, not agent units of uneven duration. Conditions: LLM rollout generation in RL training under dynamic filtering, 8 responses per prompt, up to 16 additional concurrent prompts, zero-variance groups filtered out; preprint v1; not tool-using agent runs.

- **Apache Software Foundation (Apache Airflow), framework documentation: Pools, Version: 3.4.0** — `https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/pools.html`, Pools
  > Once capacity is reached, runnable tasks get queued and their state will show as such in the UI. As slots free up, queued tasks start running based on the Priority Weights of the task and its descendants.

  States that once a pool's capacity is reached, runnable tasks get queued and shown so in the UI, and that as slots free up queued tasks start running based on the priority weights of the task and its descendants. It bears on the claim by describing the refill as a scheduler's behaviour; it makes no comparison with waves and measures no time. Conditions: Apache Airflow 3.4.0 pools; scheduling of tasks, not agents; no measurement.

### P-03

Before a parallel launch, check that every shared service, setting and credential the briefs rely on is up and as the briefs state, and close each gap first.

- **The Kubernetes Authors (kubernetes.io), framework documentation: Init Containers, Last modified November 16, 2026** — `https://kubernetes.io/docs/concepts/workloads/pods/init-containers/`, Using init containers and Understanding init containers
  > Because init containers run to completion before any app containers start, init containers offer a mechanism to block or delay app container startup until a set of preconditions are met. Once preconditions are met, all of the app containers in a Pod can start in parallel.

  Under Using init containers, states that init containers run to completion before any app containers start, so they can block or delay app container startup until a set of preconditions are met, after which all app containers in a Pod can start in parallel. Under Understanding init containers, a failing init container is restarted by the kubelet until it succeeds, unless the Pod's restartPolicy is Never, under which the Pod is treated as failed. It bears on the claim by describing the order the rule asks for, preconditions checked before a parallel start, as a platform mechanism. It counts no failures avoided and is silent on the claim's measure, tokens per completed unit. Conditions: Kubernetes Pods and their containers. A failing init container is retried until it succeeds unless restartPolicy is Never. The page as last modified November 16, 2026. No agents and no measurement.

- **Docker Inc., product documentation: Control startup and shutdown order in Compose, as served in November 2026** — `https://docs.docker.com/compose/how-tos/startup-order/`, Control startup, with its Example
  > Compose waits for healthchecks to pass on dependencies marked with service_healthy. db is expected to be "healthy" (as indicated by healthcheck) before web is created.

  Under Control startup, states that on startup Compose waits only until a dependency is running, not until it is ready, and that the condition service_healthy makes a dependent service wait until the dependency is healthy as its healthcheck defines. In its Example, Compose waits for healthchecks to pass on dependencies marked service_healthy, so db is expected to be healthy before web is created. It bears on the claim by gating a start on a dependency's checked health. It gates one dependent service, not a batch of agents launched in parallel, and is silent on the claim's measure, tokens per completed unit. Conditions: Docker Compose services and their health checks. Without a condition such as service_healthy, Compose waits only until a dependency is running. The example's healthcheck is retried every 10 seconds up to 5 times. Documentation as served in November 2026. No agents and no measurement.

### P-04

Scope a lock to the resource it protects: a service that runs once per environment takes a per-environment lock, so work on one environment never holds the others; a machine-wide lock only for a resource the whole machine shares.

No published source was found that bears on this rule's own point.

### P-05

When agents run the functional tests of a product that calls a model, run them against a scripted provider double with a time budget on every wait, and keep the live model for the tests that need its real answers.

- **Pydantic, framework documentation: Unit testing (Pydantic AI documentation), as served in November 2026** — `https://ai.pydantic.dev/testing/`, Unit testing, Unit testing with TestModel, Unit testing with FunctionModel
  > Before you deploy an agent, and on every change after, unit tests check your own code around the model: tools, dependencies, output validation and failure handling, with no model requests and the same result every run.

  Under Unit testing, states that unit tests check your own code around the model, tools, dependencies, output validation and failure handling, with no model requests and the same result every run, that they do not tell you whether the model's answers are good, which is what evals are for, and that TestModel or FunctionModel in place of the actual model avoids the usage, latency and variability of real LLM calls. Under Unit testing with TestModel, TestModel cannot emulate provider-executed native tools, and under Unit testing with FunctionModel the TestModel tests never call WeatherService.get_forecast, which takes a FunctionModel to exercise. It bears on the claim both ways: it prescribes a double for the code around the model and names latency among the costs a double avoids, the wall-clock half, yet shows a default double leaving code around the model unexercised, the defect half. It speaks of unit tests, not functional tests, names no wait budgets and measures no defects found and no time saved. Conditions: Pydantic AI agents. Unit tests of tools, dependencies, output validation and failure handling. TestModel cannot emulate provider-executed native tools, and its default calls left one code path of the page's example unexercised. Documentation as served in November 2026.

- **Google (Andrew Trenk, Dillon Bly; ed. Tom Manshreck), book: Software Engineering at Google, Chapter 13: Test Doubles, none stated** — `https://abseil.io/resources/swe-book/html/ch13.html`, Chapter 13, Fidelity and Test Doubles at Google, with the chapter's introduction and Real Implementations, Execution time, for speed
  > In many situations, it is appropriate to use a test double even without perfect fidelity. Unit tests that use test doubles often need to be supplemented by larger-scope tests that exercise the real implementation.

  Under Fidelity, states that a test double whose behaviour significantly differs from the real implementation likely gives the tests that use it little value, that perfect fidelity might not be feasible, that in many situations a test double is appropriate even without it, and that unit tests that use test doubles often need to be supplemented by larger-scope tests that exercise the real implementation. Under Test Doubles at Google, tests built with mocking frameworks required constant effort to maintain while rarely finding bugs. It bears both ways on the claim's defect half: it keeps tests on the real implementation beside those on a double, as the rule keeps the live model, yet warns that a double far from the real behaviour finds little. The chapter's introduction says test doubles can be much more lightweight than real implementations and let tests execute quickly, and its section on execution time says a test double can be very useful when the real implementation is slow, which points the way of the claim's wall-clock half as a recommendation. It speaks of software in general, not of model providers, and measures nothing. Conditions: Test doubles in software at Google in general, the mocking lesson drawn from Google's own experience. No edition or date stated. Nothing on model providers or wait budgets.

- **Vercel (AI SDK documentation), framework documentation: Testing (AI SDK Core), as served in November 2026** — `https://ai-sdk.dev/docs/ai-sdk-core/testing`, Testing
  > Testing language models can be challenging, because they are non-deterministic and calling them is slow and expensive. To enable you to unit test your code that uses the AI SDK, the AI SDK Core includes mock providers and test helpers.

  States that testing language models is challenging because they are non-deterministic and calling them is slow and expensive, and that AI SDK Core includes mock providers and test helpers to unit test code that uses the SDK, with simulateReadableStream to simulate a stream with delays. It bears on the claim by naming slowness and non-determinism as the reasons for a double; it does not say which tests keep the live model and measures nothing. Conditions: Code that uses the AI SDK; unit tests; documentation as served in November 2026; no measurement.

### P-06

Pass each item to the next stage as soon as it is ready unless that stage needs all results at once; give writes that may touch one file to different waves; and allocate the identifiers parallel agents create at execution, in the orchestrator.

- **Seil Kang, Hangoo Kang, Tarun Suresh, Youngeun Kim, Shreyas Pimpalgaonkar, Seong Jae Hwang, Azalia Mirhoseini (Stanford University, Yonsei University, Korea University, Bespoke Labs), preprint: ThunderSync: Lossless Acceleration of Agentic Reinforcement Learning, arXiv:2610.05935v2, 20 Nov 2026** — `https://arxiv.org/abs/2610.05935`, Abstract
  > We introduce ThunderSync, which starts gradient computation as soon as all required inputs are fixed, without policy staleness. For group relative policy optimization (GRPO), ThunderSync computes each trajectory's score gradient as soon as the reward for that trajectory arrives, without waiting for the group.

  States that ThunderSync starts gradient computation as soon as all required inputs are fixed, computing each trajectory's score gradient as soon as its reward arrives without waiting for the group, that the authors prove gradient streaming produces the same GRPO and OPD updates as batch-synchronous training, and that on SWE-bench Verified and Terminal Bench 4.0 it trains models to the same performance up to 1.9x faster than synchronous training. It bears on the claim's first half, the streamed run's wall-clock, as a neighbouring question pointing its way: streaming within a training step of agentic RL, not items passed between agent stages. It is silent on lost writes and on identifiers, the claim's other two halves. Conditions: Agentic RL training with GRPO and OPD on SWE-bench Verified and Terminal Bench 4.0, against synchronous training. Stages of a training step, not stages of agents. Preprint v2 of 20 Nov 2026.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate teams of Claude Code sessions, as served in November 2026** — `https://code.claude.com/docs/en/agent-teams`, Avoid file conflicts
  > Two teammates editing the same file leads to overwrites. Break the work so each teammate owns a different set of files.

  Under Avoid file conflicts, states that two teammates editing the same file leads to overwrites, and prescribes breaking the work so each teammate owns a different set of files. It bears on the claim's second half by naming the overwrite that file-disjoint waves guard against. It splits files between teammates working at the same time, not between waves, counts no overwrites, and is silent on wall-clock and on identifiers. Conditions: Agent teams, several Claude Code sessions working at the same time. Documentation as served in November 2026.

- **open-gsd/gsd-core (GitHub issue), issue: bug(plan-phase): threat-ID collisions the planner writes are only caught at execute-phase; no post-planner scan or plan-checker check #5995, opened on Nov 8, 2026** — `https://github.com/open-gsd/gsd-core/issues/5995`, issue body, § What happened? and § What did you expect?
  > /gsd-plan-phase committed plans with a cross-plan threat-ID collision. The first check that saw it was the hard stop at the start of /gsd-execute-phase, so fixing it meant hand-editing a committed PLAN.

  Under What happened?, reports that /gsd-plan-phase committed plans with a cross-plan threat-ID collision, first seen by the hard stop at the start of /gsd-execute-phase, so fixing it meant hand-editing a committed plan; under What did you expect?, proposes re-running the duplicate scan after each planner pass. It bears on the claim by one case of identifiers colliding when written apart from their use; it proposes a scan after planning, not allocation at execution, and counts nothing. Conditions: One open-source planning tool and one reported case, opened on Nov 8, 2026; no measurement.

### P-07

While one wave of agents runs, prepare the next wave's inputs that do not depend on the running wave's results, in separate runs that only write them, so the next wave starts the moment slots free.

- **Wei Fu, Jiaxuan Gao, Xujie Shen, Chen Zhu, Zhiyu Mei, Chuyi He, Shusheng Xu, Guo Wei, Jun Mei, Jiashu Wang, Tongkai Yang, Binhang Yuan, Yi Wu (Tsinghua University, Ant Group, HKUST), peer-reviewed paper: AReaL: A Large-Scale Asynchronous Reinforcement Learning System for Language Reasoning, NeurIPS 2025 (39th Conference on Neural Information Processing Systems); arXiv:2505.24298v5, 2 Mar 2026** — `https://arxiv.org/abs/2505.24298`, Abstract
  > Generation must wait until the longest output in the batch is completed before model update, resulting in GPU underutilization. We present AReaL, a fully asynchronous RL system that completely decouples generation from training. Rollout workers in AReaL continuously generate new outputs without waiting, while training workers update the model whenever a batch of data is collected.

  The abstract states that in synchronous systems generation waits until the longest output in the batch is completed before the model update, leaving GPUs underused, and that AReaL decouples generation from training, rollout workers generating new outputs without waiting while training workers update the model whenever a batch is collected. To stabilize training it balances rollout and training workers to control data staleness and adopts a staleness-enhanced PPO variant for outdated samples, and with a collection of system-level optimizations it reports up to 2.77x training speedup against synchronous systems with the same number of GPUs, with matched or even improved final performance, on math and code reasoning benchmarks. It bears on the claim's wall-clock half as a neighbouring question pointing its way: the next step's work overlapped with the current one in RL training, not agent waves whose inputs are written ahead. The overlap there yields outdated samples that need their own handling, and the abstract is silent on the compute spent, the claim's tokens half. Conditions: Math and code reasoning RL training, against synchronous systems on equal GPU counts. The speedup is reported for the whole system, its system-level optimizations and staleness-enhanced PPO included. Not agent waves or their inputs.

- **Seil Kang, Hangoo Kang, Tarun Suresh, Youngeun Kim, Shreyas Pimpalgaonkar, Seong Jae Hwang, Azalia Mirhoseini (Stanford University, Yonsei University, Korea University, Bespoke Labs), preprint: ThunderSync: Lossless Acceleration of Agentic Reinforcement Learning, arXiv:2610.05935v2, 20 Nov 2026** — `https://arxiv.org/abs/2610.05935`, 1 Introduction, Figure 3
  > We found that learner GPUs sit idle for 49.5% of step time in synchronous GRPO and OPD training while they wait for rollout and verification (Figure 3).

  Under 1 Introduction, states that in batch-synchronous RL learner engines remain idle until rollout engines finish the batch and all rewards arrive, and that learner GPUs sat idle for 49.5% of step time in synchronous GRPO and OPD training while they waited for rollout and verification. Figure 3 shows this for GRPO training on SWE-smith with four rollout and four learner GPUs, ThunderSync completing 15 optimizer steps in the GPU-hours synchronous training needs for 8. It bears on the claim's wall-clock half by measuring the idle cost of a stage that waits on the previous one, a neighbouring question. It does not measure a next wave prepared ahead and is silent on tokens. Conditions: Synchronous GRPO and OPD agentic RL training, Figure 3 on SWE-smith with four rollout and four learner GPUs. Preprint v2 of 20 Nov 2026. Not agent waves.

- **Apache Software Foundation (Apache Hadoop), framework documentation: mapred-default.xml, none stated (docs/stable)** — `https://hadoop.apache.org/docs/stable/hadoop-mapreduce-client/hadoop-mapreduce-client-core/mapred-default.xml`, property mapreduce.job.reduce.slowstart.completedmaps (default 0.05)
  > Fraction of the number of maps in the job which should be complete before reduces are scheduled for the job.

  Defines mapreduce.job.reduce.slowstart.completedmaps, default 0.05, as the fraction of the number of maps in the job which should be complete before reduces are scheduled, so at the default reduces are scheduled once 5% of the maps are done. It bears on the claim by starting the next stage's scheduling while the current one runs, as a setting; it measures nothing. Conditions: Hadoop MapReduce jobs, docs/stable with no version stated; scheduling of reduce tasks, not agent waves.

### P-08

When agents land a change in several steps, run the full regression once, on the final branch: a script separates new failures from those already known, and an agent triages only the new failures, checking each against the base branch.

- **Emad Fallahzadeh, Amir Hossein Bavand, Peter C. Rigby (Concordia University), peer-reviewed paper: Accelerating Continuous Integration with Parallel Batch Testing, ESEC/FSE '23 (author's accepted version, arXiv:2308.13129v1)** — `https://arxiv.org/abs/2308.13129`, ABSTRACT and INTRODUCTION, the paragraph on batch testing and bisection
  > ConstantBatching, with a batch size of 4, utilizes up to 72% fewer machines to maintain the actual average feedback time and provides a constant execution reduction of up to 75%.

  The abstract reports that ConstantBatching with a batch size of 4 uses up to 72% fewer machines to maintain the actual average feedback time and gives a constant execution reduction of up to 75%, and that BatchAll maintains it with up to 91% fewer machines and a variable execution reduction of up to 99%, on Ericsson's results and 276 million test outcomes from Chrome. The introduction adds that a failing batch must be bisected to find the culprit build, which can slow individual builds, and, citing earlier work, that batching with bisection reduces overall feedback time when fewer than 40% of builds fail. It bears both ways on the claim's environment-hours half: testing changes together saves machines and executions against testing each alone, yet a failure found in a batch costs a bisection. It counts no missed failures and no triage by agent, and it is silent on tokens and on how known failures are classed. Conditions: CI batching of changes on Ericsson's results and 276 million test outcomes from open-source Chrome, against the TestAll baseline. A failing batch is bisected, and the gain is reported for fewer than 40% of builds failing. Author's accepted version of ESEC/FSE '23. Not agent runs.

- **pytest-dev (pytest documentation), framework documentation: How to use skip and xfail to deal with tests that cannot succeed, none stated (stable)** — `https://docs.pytest.org/en/stable/how-to/skipping.html`, How to use skip and xfail to deal with tests that cannot succeed, and strict parameter
  > An xfail means that you expect a test to fail for some reason. A common example is a test for a feature not yet implemented, or a bug not yet fixed. When a test passes despite being expected to fail (marked with pytest.mark.xfail), it's an xpass and will be reported in the test summary.

  Under How to use skip and xfail to deal with tests that cannot succeed, states that an xfail means a test is expected to fail for some reason, such as a feature not yet implemented or a bug not yet fixed, that a test passing despite its xfail mark is an xpass reported in the test summary, and that pytest counts and lists skip and xfail tests separately. Under strict parameter, XFAIL and XPASS do not fail the suite by default, and strict=True makes an XPASS fail it. It bears on the claim's third half, the known list, by keeping known failures apart in a runner's report and reporting a known failure that passes as an xpass, by default without failing the suite. It says nothing of one final run or of agent triage and is silent on environment hours and tokens. Conditions: pytest suites, stable documentation with no version stated. Expected failures marked by hand. XFAIL and XPASS leave the suite passing unless strict is set.

### P-09

Let a run take each reversible decision by default and record it where the operator can overturn it; stop the run only for an irreversible decision or a write outside the local workspace, such as a push or a message.

No published source was found that bears on this rule's own point.

### P-10

When little of the usage limit is left, finish the nearly done, cheap work first, start nothing new while a large run nears the limit, and schedule large runs for hours when nothing else draws on the account.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, When a run hits your usage limit
  > the run pauses rather than failing that agent. The agents that hit the limit wait for the reset, and no new agents start. Shortly after the limit resets, the waiting agents run again and the run continues on its own.

  States that when an agent hits the claude.ai usage limit the run pauses rather than failing that agent, the agents that hit the limit wait for the reset, no new agents start, and shortly after the reset the waiting agents run again and the run continues on its own. On earlier versions, and whenever one of the listed conditions does not hold, the affected agents fail instead. It bears on the claim by fixing what a paused workflow does at the limit, a case the claim's scope admits. It orders no work before the limit, says nothing of Agent-tool fan-outs, and is silent on both halves of the claim, the units unfinished at the limit and the tokens spent again after the reset. Conditions: Workflow runs on Claude Code v2.1.271 or later, or v2.1.319 or later in the Desktop Code tab. The pause holds only on a claude.ai subscription without usage-based billing, in an interactive terminal session or a local Code tab session, not under claude -p, the Agent SDK, a background, Remote Control or teammate session, with autoContinueAtUsageLimit on and a reset within 24 hours, a weekly limit possibly resetting further out. Documentation as served in November 2026.

- **Anthropic (Claude Help Center), help article: Use Claude Code with your Pro, Max, or Ultra plan, October 30, 2026** — `https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan`, What happens when you hit usage limits
  > These limits are shared across Claude and Claude Code, meaning all activity in both tools counts against the same limits.

  Under What happens when you hit usage limits, states that Pro and Max plans have a five-hour session limit and a weekly limit, that the plan's limits are shared across Claude and Claude Code, all activity in both tools counting against the same limits, and that warning messages appear as any limit approaches. At the five-hour limit Claude Code may keep working briefly to finish the step in progress, an allowance that is small and capped, counts toward the weekly limit and applies only to a response already in progress. It bears on the claim by stating that any other activity on the account draws on the limit a large run needs. It orders no work before the limit, measures nothing and is silent on both halves of the claim. Conditions: Pro, Max and Ultra plans, the five-hour session limit and the weekly limits, verified Ultra accounts having no five-hour limit. The wrap-up allowance applies once per weekly period on Pro and at each five-hour limit on Max, and it is rolling out gradually. Article of October 30, 2026.

- **Anthropic (Claude Code documentation), product documentation: Manage costs effectively, as served in November 2026** — `https://code.claude.com/docs/en/costs`, Rate limit recommendations
  > These rate limits apply at the organization level, not per individual user, which means individual users can temporarily consume more than their calculated share when others aren't actively using the service.

  States that Claude Code's API rate limits apply at the organization level, not per individual user, so individual users can temporarily consume more than their calculated share when others aren't actively using the service. It bears on the claim by a neighbouring case of a shared limit that one user can draw on while others are idle; it concerns API rate limits, not a subscription's usage limit, and schedules no runs. Conditions: API rate limits at the organization level; no scheduling of runs.

### P-11

Choose the executor of a decided change by whether a script locates every edit: where it does, brief-driven steps per zone of files in waves and one verifier; otherwise one agent carrying the change, with an independent verifier when a leftover would matter.

- **Mario Corchero, David Williams, László Kiss Kollár, Haowen Liu et al. (Bloomberg, University College London), preprint: Hybrid LLM-Deterministic Pipelines for Enterprise-Scale Code Migration at Bloomberg, arXiv:2611.05457v1, 3 Nov 2026** — `https://arxiv.org/abs/2611.05457`, I. INTRODUCTION, for the design principle, III. SYSTEM ARCHITECTURE, for the Python packaging campaign's agent and its seven rules, and IV. EVALUATION, the paragraph Effort, for the cost of inference
  > maximize deterministic processing and confine the LLM to file transformation within a fully characterized, pre-computed context. The overall pipeline is deterministic, and the LLM handles one bounded task within it.

  Under I. INTRODUCTION, states a design principle the two migration pipelines share: maximize deterministic processing and confine the LLM to file transformation within a fully characterized, pre-computed context, the overall pipeline deterministic and the LLM handling one bounded task within it, with migration context from runtime production data given to the model. In its Python packaging campaign the deterministic stages classify the repository and assemble its context and the model edits the repository, an agent with file and shell tools locked to the repository directory, after which seven rules check for oversights seen in prior experiments, such as legacy configuration left in place. Its section on effort calls the cost of model inference negligible beside the engineering effort of building and operating the pipelines. It bears on the claim as a neighbouring design: a script fixes the place and the context of the model's work, not every edit, and a check looks for leftovers. It gives no count of tokens or of leftovers and compares no executors. Conditions: Two production campaigns at Bloomberg, a Python packaging migration over about 1,900 candidate repositories and a C++ build system migration over about 6,700, both involving semantic adaptation beyond syntactic transformation. Preprint v1.

- **Celal Ziftci, Stoyan Nikolov, Anna Sjövall, Bo Kim, Daniele Codecasa et al. (Google), peer-reviewed paper: Migrating Code At Scale With LLMs At Google, arXiv:2504.09691v1, 13 Apr 2025; accepted at ACM FSE 2025 (preprint notice on the page)** — `https://arxiv.org/abs/2504.09691`, Abstract, for the figures, Introduction, for the quoted steps, Section 3.1, for the discovery of locations, and the paragraph LLM context-window challenges, for the edits the model did not perform
  > automatically identifying areas of code that require modification, using LLMs to obtain the necessary code changes, running several forms of validation to confirm that the code changes are valid, and sending the changes to developers for verification and acceptance

  The introduction lists the workflow's steps: automatically identifying areas of code that require modification, using LLMs to obtain the code changes, running several forms of validation, and sending the changes to developers for verification and acceptance. The abstract reports 595 code changes with 93,574 edits submitted over 39 migrations, 74.45% of the code changes and 69.46% of the edits generated by the model, and a 50% reduction that developers estimated in total time against earlier manual migrations. The paper adds that its discovery of locations can potentially miss some references, and that some edits were not performed by the model because a large file did not fit into the context window, changes the developers then made by hand. It bears on the claim by giving tooling the location of the edits and a model the edits, and it names missed places and edits left to developers without counting them as leftovers. It gives no tokens and compares no executors. Conditions: 39 instances of one migration at Google, 32-bit integers to 64 bits, by three developers over twelve months, compared with earlier manual migrations, every change sent to developers for verification and acceptance. Preprint of a paper accepted at ACM FSE 2025.

- **Anthropic, engineering blog: Building effective agents, Dec 19, 2024** — `https://www.anthropic.com/engineering/building-effective-agents`, When (and when not) to use agents
  > When more complexity is warranted, workflows offer predictability and consistency for well-defined tasks, whereas agents are the better option when flexibility and model-driven decision-making are needed at scale.

  States that when more complexity is warranted, workflows offer predictability and consistency for well-defined tasks, whereas agents are the better option when flexibility and model-driven decision-making are needed at scale. It bears on the claim by the split the rule draws between script-located edits and one agent's own search; it is general guidance and measures nothing. Conditions: LLM systems in general; post of Dec 19, 2024; no measurement.

### P-12

Assign test files to the test environments so that each environment gets a near-equal number of files and a near-equal sum of expected durations; the run lasts as long as its most loaded environment.

No published source was found that bears on this rule's own point.

### P-13

Chain the waves of each test environment with a shell script that waits for the end marker of a wave in its log and starts the next, with no model turn between; one script, parameterized by group, runs once per group on its environment.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows, § When to use a workflow
  > A workflow script holds the loop, the branching, and the intermediate results itself, so Claude's context holds only the final answer.

  The passage says that with subagents, skills and agent teams Claude is the orchestrator, deciding turn by turn what to spawn or assign next with every result going into a context window, while a workflow script holds the loop, the branching and the intermediate results itself, so Claude's context holds only the final answer; the section's table gives the script as what decides what runs next in a workflow. It is a neighbouring question: it moves the loop between steps out of model turns into code, the move the shell chain makes, for the sake of Claude's context; the section says nothing of the time between steps, the claim's measure, of shell scripts or of log markers. Conditions: Claude Code dynamic workflows, JavaScript scripts run by the workflow runtime, as documented in November 2026; no measurement.

- **Anthropic (Claude Code documentation), product documentation: Manage costs effectively, as served in November 2026** — `https://code.claude.com/docs/en/costs`, Manage costs effectively, § Why usage climbs in a long session, Long context
  > Claude Code sends your full conversation with every request, and each time Claude uses tools it sends another request carrying that batch of tool results.

  The passage says that Claude Code sends the full conversation with every request and, each time Claude uses tools, another request carrying that batch of tool results; with prompt caching Claude Code re-reads that history at the cached token rate, so a one-line question in a session open all day still draws usage for the whole conversation. It is a neighbouring question: it prices each request a session makes at the whole conversation, the cost of a turn spent on a wave's end, and gives no time, while the claim measures the seconds from a wave's end to the next wave's start. Conditions: Claude Code sessions on plans with usage limits, as documented in November 2026; the same section adds that the first message after a break longer than the cache lifetime misses the cache and reprocesses the full context.

- **Anthropic (Claude Code documentation), product documentation: Manage costs effectively, as served in November 2026** — `https://code.claude.com/docs/en/costs`, Manage costs effectively, § Why usage climbs in a long session, Scheduled tasks, with Cross-session messages and Goal check-ins
  > fires on its interval even while the session is idle, sending your full context each time

  The passage says that a session-scoped scheduled task fires on its interval even while the session is idle and sends the full context each time; the same section says the same of a message from another session delivered as a new turn to an idle session, and of a goal check-in, a turn Claude Code starts while background work keeps an active goal waiting, at most three per goal between the user's prompts. It is a neighbouring question: it prices the turns an idle session spends waiting on work, the cost of a session that polls for a wave's end, and gives no time from a wave's end to the next launch, the claim's measure. Conditions: session-scoped scheduled tasks, cross-session messages and goal check-ins of Claude Code, as documented in November 2026; idle check-ins require v2.1.236 or later and were uncapped before v2.1.246; crossSessionInbound set to hold holds inbound messages, and CLAUDE_CODE_GOAL_CHECKIN_MINUTES set to 0 turns check-ins off.

### P-14

Let the orchestrator alone write a fan-out's shared state file, folding the sub-agents' markers into it after the fan-out returns; each sub-agent writes its outputs and its own marker, never the state file.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows, § When to use a workflow
  > A workflow script holds the loop, the branching, and the intermediate results itself, so Claude's context holds only the final answer.

  The passage says that a workflow script holds the loop, the branching and the intermediate results itself, so Claude's context holds only the final answer, and the section's table gives script variables as where a workflow's intermediate results live. It bears on the rule by placing a run's intermediate results with the orchestrating script, not with the agents; it is silent on a state file, on markers and on several writers of one file. Conditions: Claude Code dynamic workflows as documented in November 2026; no measurement.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows, § Migrate many files in parallel
  > Discover the files to migrate, transform each one in an isolated copy so edits don't conflict, and verify each result.

  The passage gives an example workflow for a migration that transforms each file in an isolated copy so that edits don't conflict, then verifies each result. It bears on the rule by treating parallel writes into one place as a conflict to design out; it is silent on a shared state file and on who writes it. Conditions: a workflow pattern for file migrations in Claude Code, as documented in November 2026; no measurement.

### P-15

When two sessions share one machine or checkout, agree before either writes which files each may write and when, name one session the only owner of the test environments, and let each commit only its own hunks.

- **Anthropic (Claude Code documentation), product documentation: Manage sessions, as served in November 2026** — `https://code.claude.com/docs/en/sessions`, Manage sessions, § See also, Worktrees
  > run isolated parallel sessions on separate branches

  The passage points to the worktrees page to run isolated parallel sessions on separate branches. It is a neighbouring question: it names another remedy, a worktree and branch per session, which removes the shared checkout both arms of the claim keep; it compares nothing and reports no measurement, and the sessions page says nothing of test environments, write windows or commits by hunk. Conditions: a one-line pointer to the worktrees page, which is not saved here; Claude Code CLI as documented in November 2026.

## Restart without redoing work

### R-01

Have each item's agent write its result to a file before reporting, and continue a cut run by passing the items complete on disk as arguments the script skips: relaunch replay reruns finished agents after a failed one, a changed start order or prompt.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Manage runs > Resume after a pause > Which agents run again, bullet Failed and the example after the list
  > **Failed**: runs again, and so does every agent the script starts after it, even ones that completed.

  The page states that on relaunch a Failed agent runs again, and so does every agent the script starts after it, even ones that completed, that stopping one agent alone counts as failing, and, in its example, that when B of A, B, C and D failed, relaunching returns A from cache and runs B, C and D again. It bears on the claim by naming the reruns of finished agents that the comparison arm makes after a failure, and it is silent on a restart that passes the script a list of items to skip. Conditions: Workflow runs relaunched with the same script, as served in November 2026. An agent failed at a usage limit on v2.1.318 or later runs again while completed agents return their saved results, unless an agent the script called after the failure returned a result, and then every agent started after the failed one runs again. Before v2.1.305 completed agents could also run again in an unedited script whose pipeline() items or parallel() tasks ran more than one agent each.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Manage runs > Resume after a pause > Which agents run again, bullet Completed and the example of an edit that changes the start order
  > returns its saved result. The first agent whose prompt differs from the previous run, because you edited the script or an earlier agent returned something different, runs again, and so does every agent after it, even ones that completed.

  The page states that on relaunch a completed agent returns its saved result, that the first agent whose prompt differs from the previous run, because the script was edited or an earlier agent returned something different, runs again with every agent after it, even ones that completed, and, in its example, that an edit making a script start A, C, B and D where it started A, B, C and D returns A from cache and runs C, B and D again. It bears on the claim by naming the reruns of finished agents that the comparison arm makes after a changed prompt or start order, and it is silent on a skip list. Conditions: Workflow relaunch replay, matched by the order agents start and by their prompts, as served in November 2026.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Manage runs > Resume after a pause > Resume after you leave the session, bullet Exit and stop tasks
  > the run stopped with the session, and Claude Code keeps the run's saved results under that session's directory in `~/.claude/projects/`. Resume the session with `claude --resume` in your shell, then ask Claude to relaunch the workflow. In a fresh session, Claude has no earlier run to relaunch and starts the workflow over.

  The page states that a run stopped with its session keeps its saved results under that session's directory in ~/.claude/projects/, that the session is resumed with claude --resume before Claude is asked to relaunch the workflow, and that in a fresh session Claude has no earlier run to relaunch and starts the workflow over. It bears on the claim by naming the comparison arm's loss on a change of session, where every finished agent runs again, and it is silent on state kept outside the session. Conditions: Local sessions as served in November 2026. A cloud session saves the run's results with its conversation history, and a relaunch that finds no saved results fails with nothing to resume.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Manage runs > Resume after a pause > Which agents run again, opening sentence
  > Claude Code replays the run in the order agents start, and each agent either returns its saved result or runs again:

  The page states that Claude Code replays a run in the order agents start, each agent either returning its saved result or running again. It bears on the claim by stating how the comparison arm matches agents to saved results, and it is silent on a skip list. Conditions: Relaunch of a stopped or failed workflow run with the same script, as served in November 2026.

### R-02

When the loader of a restart finds a run's saved steps on disk but loads no content from them, it raises an error: an empty result would start the run over.

No published source was found that bears on this rule's own point.

### R-03

Treat a `null` from agent() (a stop, an unrecoverable API error or a stall on every attempt) and a subagent result marked ended early or partial as an item not done: retry it or stop the run, never record it as the item's result.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, What the saved script looks like
  > An `agent()` call resolves to `null` if you stop it mid-run or it hits an unrecoverable API error. `pipeline()` keeps each `null` in the results array, which is why the example ends with `.filter(Boolean)` to drop those entries

  The page states that an agent() call resolves to null if it is stopped mid-run or hits an unrecoverable API error, and that pipeline() keeps each null in the results array, which is why its example ends with .filter(Boolean) to drop those entries, including the slot of an agent that stalled on every attempt. It bears on the claim by stating, as documentation that reports no test, the null of a stopped agent, of an unrecoverable API error and of a stall on every attempt, and it is silent on a turn cap. Conditions: Workflow scripts as served in November 2026. A stalled agent leaves null only inside parallel() or pipeline(), and an agent() call awaited directly ends the run with the error. Since v2.1.271 a usage limit pauses the run while its documented conditions hold.

- **Anthropic (Claude Code documentation), product documentation: Error reference, as served in November 2026** — `https://code.claude.com/docs/en/errors`, Server errors > Agent terminated early due to an API error
  > for example because a usage limit was reached or retries for a server error ran out, so the subagent stopped before finishing its task. This message requires Claude Code v2.1.199 or later; before then the API error text was returned to Claude as if it were the subagent's result.

  The page states that a subagent whose API request failed terminally, for example because a usage limit was reached or retries for a server error ran out, stopped before finishing its task, that from v2.1.199 Claude receives the message Agent terminated early due to an API error, that before then the API error text was returned as if it were the subagent's result, and that once the error clears Claude can be asked to retry the task or resume the subagent. It bears on the claim by stating, as documentation that reports no test, the early-termination message of a subagent ended by a terminal API error, and it is silent on a stop, a stall and a turn cap. Conditions: Agent-tool subagents, the message from Claude Code v2.1.199. A foreground subagent that already produced text output receives that partial output marked as incomplete in place of this message.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents.md`, Configure subagents > Frontmatter reference, maxTurns row
  > Maximum number of agentic turns before the subagent stops. When the subagent reaches the limit, Claude Code returns its output marked as partial, and Claude can [resume it](#resume-subagents) to continue. The partial marking requires Claude Code v2.1.246 or later

  The page states that a subagent that reaches its maxTurns limit stops, that Claude Code returns its output marked as partial, and that Claude can resume it to continue. It bears on the claim by naming the partial result the rule catches, and it is silent on runs that record such output as done. Conditions: Subagents with maxTurns set, as served in November 2026, the partial marking from Claude Code v2.1.246.

- **Gün Kaynar, Boshen Yan, Carl Kingsford (Carnegie Mellon University), workshop paper on arXiv: When Tools Fail, Agents Fabricate: Silent Failure and Verification-First Oversight in Tool-Using LLM Agents, arXiv v1, 20 Nov 2026, its footer naming the NeurIPS 2026 Workshop on Who Verifies the Agents? Toward Reliable Agent Development** — `https://arxiv.org/abs/2611.28341`, Section 6.4 Content Triggers Fabrication, Table 6
  > varies only the payload: a misleading partial result, an explicit denial, and a valid but empty result (27 data-target tasks, 4 models, 3 seeds). Fabrication tracks the payload, reaching 35.2% under partial data versus 16.0% under a structurally identical denial.

  The paper's sanitization experiment (Table 6) holds the injection point, target tool and persistence fixed and varies only the faulted tool's payload: fabricated answers reached 35.2% under a misleading partial result, 19.8% under a valid but empty result and 16.0% under an explicit denial, over 27 data-target tasks, 4 models and 3 seeds. It bears on the claim by a neighbouring question: a partial or empty tool result taken as valid by the agent that receives it, not a run that records a subagent's unfinished result as done. Conditions: 27 data-target tasks, 4 models, 3 seeds in the RetryRealistic testbed, tool faults injected into one agent's tool calls, not subagents ended by a limit.

### R-04

In an Agent-tool fan-out, which an interruption restarts, have each agent write a completion marker and a checkpoint after each finished file; resume an agent the orchestrator stopped by a message that states its files' state on disk and asks it to re-read them.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, When to use a workflow (comparison table, row Interruption)
  > | Interruption | Restarts the turn | Restarts the turn | Teammates keep running | Resumable in the same session |

  The page's comparison table gives, in its row Interruption, Restarts the turn for subagents and for skills, Teammates keep running for agent teams, and Resumable in the same session for workflows. It bears on the claim by stating what the comparison arm does, a restart of the turn, and it is silent on what a restarted turn redoes and on markers written by agents. Conditions: Claude Code's comparison of subagents, skills, agent teams and workflows, as served in November 2026.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Manage subagent context > Resume subagents
  > Each subagent invocation creates a new instance rather than continuing an earlier one. To continue an existing subagent's work, ask Claude to resume it. Resumed subagents retain their full conversation history, including all previous tool calls, results, and reasoning.

  The page states that each subagent invocation creates a new instance, that an existing subagent's work is continued by asking Claude to resume it, and that a resumed subagent retains its full conversation history, including all previous tool calls, results and reasoning. The same section states that a subagent Claude stopped with the TaskStop tool resumes on a message once its stopped run has exited, and that one the user stopped, with x in /tasks or an SDK stop_task request, refuses the message until the user types into its transcript. It bears on the claim's resume half by stating the means the rule uses to continue an agent and which stopped agents a message reaches, and it is silent on files changed on disk after that history was written, which the resume message states, and on the claim's first half. Conditions: Agent-tool subagents resumed by their agent ID with SendMessage, as served in November 2026. Before v2.1.304 a subagent messaged or resumed right after it finished could forget its most recent work, and the built-in Explore and Plan agents can finish without giving an ID.

- **Ankit Chadha, Pratyay Banerjee (Amazon), preprint: fork() for Agents: Agent Kernel for Non-blocking LLM Orchestration, arXiv v1, 24 Nov 2026** — `https://arxiv.org/abs/2611.31727`, Abstract
  > Across 14,434 runs on synthetic and standard benchmarks (taubench, Gaia2, AutomationBench, InterruptBench), SGR reaches full recovery within budget=3 where whole-trajectory replay exhausts (100% vs. 55%)

  The abstract reports that across 14,434 runs on synthetic and standard benchmarks (taubench, Gaia2, AutomationBench, InterruptBench) Sub-Graph Recovery, which resets a failed node's descendants while preserving completed siblings, reaches full recovery within budget=3 where whole-trajectory replay exhausts (100% vs. 55%). It bears on the claim by a neighbouring question pointing its way: completed work kept by an agent kernel's runtime, not markers written by agents, read by the abstract alone. Conditions: 14,434 runs on synthetic and standard benchmarks, an agent kernel's runtime state, a preprint without review.

### R-05

Before a long parallel run, commit the work and launch it from a versioned script file in an interactive foreground session: only there does a run wait out a usage limit, and only one resetting within 24 hours.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Edit a saved script
  > To run the edited version in the current session, run [`/reload-skills`](https://code.claude.com/docs/en/commands#all-commands) to re-read the workflow directories, then run `/<name>` again.

  The page states that to run the edited version of a saved workflow in the current session, one runs /reload-skills to re-read the workflow directories and then runs /<name> again. It bears on the claim by pointing its way for the launch by name, the reload being the step the page names for running an edited version, and it is silent on what a launch by name without the reload runs and on a launch from a file's path. Conditions: Saved workflows launched by /<name> within one session, as served in November 2026.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Manage runs > Resume after a pause > Resume after you leave the session, bullet nothing to resume
  > If Claude started the run from the path of a script file outside `~/.claude/projects/`, such as one in your working directory, Claude can't relaunch it in the background session.

  The page states that if Claude started a run from the path of a script file outside ~/.claude/projects/, such as one in the working directory, Claude cannot relaunch it in the background session. It bears on the claim by showing that a run can be launched from a file's path and naming what that costs, a relaunch only outside the background session, and it is silent on which version of the script such a launch executes. Conditions: Runs whose relaunch in a background session failed with nothing to resume, as served in November 2026.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Manage runs > When a run hits your usage limit, opening paragraph
  > When an agent hits your claude.ai [usage limit](https://code.claude.com/docs/en/interactive-mode.md#wait-for-a-usage-limit-to-reset), the run pauses rather than failing that agent. The agents that hit the limit wait for the reset, and no new agents start. Shortly after the limit resets, the waiting agents run again and the run continues on its own. Requires Claude Code v2.1.271 or later

  The page states that when an agent hits a claude.ai usage limit the run pauses rather than failing that agent, the agents that hit the limit wait for the reset, no new agents start, and shortly after the reset the waiting agents run again and the run continues on its own, from Claude Code v2.1.271, or v2.1.319 in the Desktop Code tab, earlier versions failing the affected agents. It bears on the claim only as its setting, the foreground session the rule asks for, and it is silent on launches by path or by name. Conditions: Workflow runs as served in November 2026, under the conditions the page lists after this paragraph.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Manage runs > When a run hits your usage limit, the list of conditions
  > The run pauses only when all of these hold; when one doesn't, the affected agent fails instead:

  The page states that the run pauses only when all of its listed conditions hold and that otherwise the affected agent fails: a claude.ai subscription without usage-based billing, an interactive terminal session or a local session started in the Code tab, autoContinueAtUsageLimit on, in the Code tab the Auto-continue when limits reset checkbox checked, a limit that resets within 24 hours, a weekly limit possibly resetting further out, and a run that has not already waited twice. It bears on the claim only as the setting of the rule's session clause, and it is silent on launches by path or by name. Conditions: No pause with claude -p, the Agent SDK, a background, Remote Control or agent-team teammate session, an SSH, WSL, Dispatch or scheduled-task session, one started from Remote Control or a corporate launcher, or while CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC is set.

### R-06

Keep the state of a run longer than one usage window or one session in the repository — a queue of the units left with its cap, a handover note, snapshots of the run's saved results — and commit it after every finished unit.

- **Anthropic (Justin Young), engineering blog: Effective harnesses for long-running agents, Published Nov 26, 2025** — `https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents`, Environment management > Incremental progress
  > In our experiments, we found that the best way to elicit this behavior was to ask the model to commit its progress to git with descriptive commit messages and to write summaries of its progress in a progress file. This allowed the model to use git to revert bad code changes and recover working states of the code base.

  The post reports that, in Anthropic's experiments, the best way to have the model leave the environment in a clean state after each code change was to ask it to commit its progress to git with descriptive commit messages and to write summaries of its progress in a progress file, which let it revert bad code changes and recover working states, and the next paragraph says these approaches also increased efficiency, an agent no longer having to guess at what had happened. It gives no comparison figures. Each new session reads the git log and the progress file and picks the next entry of a feature list of over 200 entries. It bears on the claim by pointing its way on a neighbouring question: a single agent working one feature at a time across context windows, not a workflow run of parallel agents cut by a usage window, a crash or a change of session, and with no arm that relies on saved run results. Conditions: One long-running coding agent building one feature at a time across context windows, published Nov 26, 2025. Its units are the entries of a feature list, taken one at a time. No usage windows, no parallel agents, no snapshots of run results, no figures.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Manage runs > Resume after a pause > Resume after you leave the session
  > If you background your session or exit Claude Code while a workflow run is in progress, the run doesn't continue on its own.

  The page states that a workflow run does not continue on its own when its session is backgrounded or Claude Code exits, that it continues only when Claude relaunches it, replaying it from its saved results, that a run stopped with its session keeps those results under that session's directory in ~/.claude/projects/ for a relaunch after claude --resume, and that in a fresh session Claude has no earlier run to relaunch and starts the workflow over. It bears on the claim by naming the comparison arm's loss on a change of session, and it is silent on state kept in the repository. Conditions: Local Claude Code sessions as served in November 2026. A cloud session saves the run's results with its conversation history, a background session cannot relaunch a run started from a script file outside ~/.claude/projects/, and a relaunch that finds no saved results fails with nothing to resume.

- **Anthropic (Claude Code documentation), product documentation: All settings, as served in November 2026** — `https://code.claude.com/docs/en/settings-reference`, cleanupPeriodDays
  > Claude Code runs the deletion as a background sweep after a session starts, as long as it can safely determine the retention period. The sweep deletes transcripts without showing a message

  The page states that cleanupPeriodDays sets how many days Claude Code keeps session transcripts and other application data before deleting them, 30 by default, that the deletion runs as a background sweep after a session starts and deletes transcripts without showing a message, and that a session unused past the period no longer appears in the /resume picker. It bears on the claim by naming a limit on how long the comparison arm's session can be resumed, and it is silent on whether a workflow run's saved results fall under the sweep. Conditions: Local session data, the setting cleanupPeriodDays as served in November 2026. By default transcripts of sessions started or most recently continued in Claude Desktop or Cowork are kept past the period, with exceptions such as the HIPAA configuration.

### R-07

During a long run, keep a script-driven watch that reports agents ended without a result or restarted after a stall, and start it again whenever it reaches its deadline; Claude Code restarts a workflow agent silent past its stall window up to five times.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Manage runs > When an agent stalls and restarts
  > An agent whose output stops arriving for long enough starts over from the same prompt.

  The page states that an agent whose output stops arriving for long enough starts over from the same prompt, automatically, that it restarts at most five times, that if the sixth attempt stalls as well the agent() call fails with an error that says why, and that inside parallel() or pipeline() the run carries on with null in place of the agent's result while an agent awaited directly ends the run. It bears on the claim by naming the events the watch reports, and it is silent on how soon an operator learns of them. Conditions: Workflow agents as served in November 2026. Time spent waiting on the agent's own tool calls or on a usage-limit reset does not count toward the window, which stallMs sets per agent and CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS for every agent, subagents outside workflows included.

- **Anthropic (Claude Code documentation), product documentation: Tools reference, as served in November 2026** — `https://code.claude.com/docs/en/tools-reference`, Monitor tool
  > At the deadline the watch ends. Claude gets one notice, so it can start the watch again if it's still needed.

  The page states that every watch Claude starts has a deadline, 5 minutes by default, at most 30 minutes and at most 10 minutes in a non-interactive run with -p, that at the deadline the watch ends, and that Claude gets one notice so it can start the watch again if it is still needed. The same section says that for most watches Claude writes a small script, runs it in the background and receives each output line as it arrives. It bears on the claim by naming the gaps the rule closes by starting the watch again and by pointing its way for the leg from the watch to Claude, and it is silent on watching agents' results or restarts and on the time until the operator is told. Conditions: Claude Code's Monitor tool as served in November 2026, a watch run as a background script or a WebSocket.

- **Apache Software Foundation (Apache Airflow documentation), framework documentation: Tasks, Version: 3.4.0** — `https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html`, Task Instance Heartbeat Timeout
  > No system runs perfectly, and task instances are expected to die once in a while. TaskInstances may get stuck in a running state despite their associated jobs being inactive (for example if the TaskInstance’s worker ran out of memory). Such tasks were formerly known as zombie tasks. Airflow will find these periodically, clean them up, and mark the TaskInstance as failed or retry it

  The page states that task instances are expected to die once in a while, that a TaskInstance may get stuck in a running state while its job is inactive, for example when its worker ran out of memory, and that Airflow finds these periodically, cleans them up and marks them failed or retries them if retries remain. It bears on the claim by a neighbouring question: a workflow engine detecting dead workers, not an operator noticing LLM agents. Conditions: Airflow 3.4.0 DAG task instances detected by a heartbeat timeout, not LLM agents.

### R-08

After a usage-limit message, start one agent with a one-word task on the fleet's model before relaunching the fleet: session and weekly limits bind every model, a model-family limit only its family, and a short server throttle is not your limit.

- **Anthropic (Claude Code documentation), product documentation: Error reference, as served in November 2026** — `https://code.claude.com/docs/en/errors`, Usage limits > You've hit your session limit
  > Claude Code blocks further requests until the reset time shown in the message. The session and weekly limits are shared across all models, so switching models doesn't restore access. The Opus and Sonnet limits each apply only to requests to that model family, so switching to a model outside the family with `/model` keeps you working.

  The page states that at a session limit Claude Code blocks further requests until the reset time shown, that the session and weekly limits are shared across all models so switching models does not restore access, and that the Opus and Sonnet limits each apply only to requests to that model family. It bears on the claim by stating which limits a probe on the fleet's model meets, and it is silent on probes: its steps are to wait for the reset, switch models for a family limit, or run /usage to see the limits and when they reset. Conditions: Claude Code on subscription plans as served in November 2026. Usage counts against the session and weekly allowances at once, and a large workflow fan-out can exhaust the weekly allowance before the session window resets.

- **Anthropic (Claude Code documentation), product documentation: Error reference, as served in November 2026** — `https://code.claude.com/docs/en/errors`, Usage limits > Server is temporarily limiting requests
  > Claude Code tells these apart from your plan limit by the absence of the unified quota headers a real limit response carries.

  The page states that the error Server is temporarily limiting requests (not your usage limit) is told apart from the plan limit by the absence of the unified quota headers a real limit response carries, that from v2.1.199 it is retried automatically with backoff before being shown, and that the step is to wait briefly and try again. It bears on the claim by naming a limit message the probe can find already passed, and it is silent on probes. Conditions: Claude Code v2.1.199 or later for the automatic retry, earlier a session signed in with a claude.ai subscription failed the turn on the first occurrence.

- **Anthropic (Claude API documentation), product documentation: Rate limits, as served in November 2026** — `https://platform.claude.com/docs/en/api/rate-limits`, Rate limits (introduction)
  > The API enforces service-configured limits at the organization level, but you can also set user-configurable limits for your organization’s workspaces.

  The page states that the API enforces service-configured limits at the organization level and that user-configurable limits can be set for an organization's workspaces. It bears on the claim by a neighbouring setting, API usage, where the limit that binds depends on the organization and workspace, and it is silent on subscription plans. Conditions: Claude API usage, not subscription plans, as served in November 2026.

### R-09

Before a planned reboot, stop each run at a step boundary, write its arguments to a resume file, and mark the steps whose output already lies on disk to be skipped: an agent that is running at the stop starts over.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Manage runs > Resume after a pause > Which agents run again, bullet Still running when you stopped
  > **Still running when you stopped**: starts over. Stopping the whole run doesn't count any agent as failed.

  The page states that on relaunch an agent still running when the run was stopped starts over, and that stopping the whole run does not count any agent as failed. It bears on the claim by naming the work the comparison arm loses, the agents running at the stop, and it is silent on stops at a step boundary and on resume files. Conditions: Workflow runs stopped as a whole and relaunched with the same script, as served in November 2026. A completed agent returns its saved result unless its prompt or an earlier agent's differs.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Manage runs > Resume after a pause > Resume after you leave the session, bullet Exit and stop tasks
  > the run stopped with the session, and Claude Code keeps the run's saved results under that session's directory in `~/.claude/projects/`. Resume the session with `claude --resume` in your shell, then ask Claude to relaunch the workflow. In a fresh session, Claude has no earlier run to relaunch and starts the workflow over.

  The page states that a run stopped with its session keeps its saved results under that session's directory in ~/.claude/projects/, that Claude relaunches it after the session is resumed with claude --resume, and that in a fresh session Claude has no earlier run to relaunch and starts the workflow over. It bears on the claim by naming the comparison arm's loss when the reboot is followed by a fresh session, and it is silent on reboots and on resume files. Conditions: Local sessions as served in November 2026, the page naming no reboot and no lifetime for the saved results. A cloud session keeps the run's results with its conversation history.

- **Anthropic (Claude Code documentation), product documentation: All settings, as served in November 2026** — `https://code.claude.com/docs/en/settings-reference`, cleanupPeriodDays
  > Claude Code runs the deletion as a background sweep after a session starts, as long as it can safely determine the retention period. The sweep deletes transcripts without showing a message

  The page states that cleanupPeriodDays sets how many days Claude Code keeps session transcripts and other application data before deleting them, 30 by default, that the deletion runs as a background sweep after a session starts and deletes transcripts without showing a message, and that a session unused past the period no longer appears in the /resume picker. It bears on the claim by naming a limit on how long the comparison arm's session can be resumed, and it is silent on whether a workflow run's saved results fall under the sweep. Conditions: Local session data, the setting cleanupPeriodDays as served in November 2026. By default transcripts of sessions started or most recently continued in Claude Desktop or Cowork are kept past the period, with exceptions such as the HIPAA configuration.

### R-10

Relaunch a workflow right after a message of yours that states its task: in auto mode the classifier judges the agents' actions against your request and reads a script's prompt as computed text. Let agents whose saved result is a refusal run again.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, What the saved script looks like
  > the prompt your script passes to `agent()` doesn't count as a request from you when the classifier reviews that subagent's actions, because Claude Code marks it as text the script computed.

  The page states that in auto mode the prompt a script passes to agent() does not count as a request from the user when the classifier reviews that subagent's actions, because Claude Code marks it as text the script computed. It bears on the claim by naming why the script's prompt cannot carry the task to the classifier, and it is silent on which user message a relaunched run's agents are judged by. Conditions: Auto mode, workflow agents, as served in November 2026.

- **Anthropic (Claude Code documentation), product documentation: Choose a permission mode, as served in November 2026** — `https://code.claude.com/docs/en/permission-modes`, Eliminate permission prompts with auto mode, opening paragraph
  > It looks for actions that go beyond your request, target unrecognized infrastructure, or follow hostile content Claude read.

  The page states that in auto mode a separate classifier model reviews actions before they run and blocks the ones it judges risky, looking for actions that go beyond the user's request, target unrecognized infrastructure or follow hostile content Claude read. It bears on the claim by naming the user's request as what the classifier holds actions against, and it is silent on which message of the conversation it takes that request from. Conditions: Auto mode as served in November 2026. The same page says the classifier re-reads boundaries stated in conversation from the transcript on each check, so context compaction can remove the message that stated one.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Manage runs > Resume after a pause > Which agents run again, bullet Completed
  > returns its saved result. The first agent whose prompt differs from the previous run, because you edited the script or an earlier agent returned something different, runs again, and so does every agent after it, even ones that completed.

  The page states that on relaunch a completed agent returns its saved result, and that the first agent whose prompt differs from the previous run, because the script was edited or an earlier agent returned something different, runs again with every agent after it. It bears on the claim by showing that a saved refusal comes back from the replay unless that agent's prompt or an earlier one changes, and it is silent on refusals. Conditions: Workflow relaunch replay in the same session, as served in November 2026.

- **Anthropic (Claude Code documentation), product documentation: Choose a permission mode, as served in November 2026** — `https://code.claude.com/docs/en/permission-modes`, Approvals you state in conversation
  > If you tell Claude that a blocked action is allowed, the classifier reads that as your approval and can clear the block. How you worded it decides whether the action runs, and how far the approval reaches

  The page states that if the user tells Claude a blocked action is allowed, the classifier reads that as approval and can clear the block, that the wording decides whether the action runs and how far the approval reaches, and that an approval covers the action named unless granted as standing. It bears on the claim by showing the classifier reading the user's messages in the conversation, and it is silent on relaunched workflows. Conditions: Auto mode as served in November 2026. Some blocks stay in place whatever the approval, by the classifier's precedence order.

### R-11

Where auto mode may refuse a run agent's outward write, have the agents prepare each write with its dry run and end the stage; make the writes from the session once the user consents, then run the next stage as its own workflow.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, What the saved script looks like
  > the prompt your script passes to `agent()` doesn't count as a request from you when the classifier reviews that subagent's actions, because Claude Code marks it as text the script computed.

  The page states that in auto mode the prompt a script passes to agent() does not count as a request from the user when the classifier reviews that subagent's actions, because Claude Code marks it as text the script computed. It bears on the claim by naming why the prompt of a script cannot carry the user's request for an agent's write; it is silent on whether the user's own messages in the session reach the classifier's review of that write and on how often such writes are blocked. Conditions: Auto mode, workflow agents, as served in November 2026.

- **Anthropic (Claude Code documentation), product documentation: Choose a permission mode, as served in November 2026** — `https://code.claude.com/docs/en/permission-modes`, What the classifier blocks by default
  > Opening a pull request against a different repository or organization, forking with `gh repo fork`, or pushing to a third-party repository, unless you named that external target

  The page lists among the actions the classifier blocks by default opening a pull request against a different repository or organization, forking with gh repo fork, and pushing to a third-party repository, unless the user named that external target. The same page says that pushing to any branch of the repository the user is working in and creating a pull request that matches the user's request run without a prompt, unless the push or pull request falls under the blocked list, and that a subagent's actions go through the same block and allow rules as the parent session's. It bears on the claim both ways: it names outward writes the agents' arm can have refused, and for a push or a pull request inside the working repository that the blocked list does not cover it points against the claim. It reports no count of refusals. Conditions: Auto mode's classifier as served in November 2026, for the session and for subagents started with the Agent tool; a push to a branch whose name marks it as a deploy or publication target is judged on its own terms.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, How a workflow runs > Behavior and limits (row: No mid-run user input)
  > For sign-off between stages, run each stage as its own workflow

  The page's table of runtime constraints gives No mid-run user input: a run pauses on its own only for agent permission prompts and a usage-limit wait, and for sign-off between stages each stage runs as its own workflow. It bears on the claim by naming the stage boundary at which the rule asks for consent, and it is silent on dry runs, on writes made from the session and on refusals. Conditions: Workflow runs as served in November 2026.

### R-12

When a pipeline improves mid-run, apply the new filters to the unprocessed remainder before resuming, check each finished batch against the rule version it was made under, and run one form of each step throughout a run.

- **Confluent (Confluent Platform documentation), framework documentation: Schema Evolution and Compatibility for Schema Registry on Confluent Platform, as served in November 2026** — `https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html`, Backward compatibility
  > BACKWARD compatibility means that consumers using the new schema can read data produced with the last schema.

  The page states that BACKWARD compatibility means consumers using the new schema can read data produced with the last schema, so that of schemas X-2, X-1 and X a consumer on X can process data written with X or X-1 but not necessarily X-2, and that BACKWARD_TRANSITIVE extends this to all registered schemas. It bears on the claim by a neighbouring question: data written under an earlier schema version kept readable under the new one, not batches checked against the rule version they were made under, and it is silent on re-extraction. Conditions: Message schemas in the Schema Registry of Confluent Platform, as served in November 2026, BACKWARD covering the last schema only. Not batch results of agents.

- **Temporal Technologies (Temporal documentation), framework documentation: Versioning - Python SDK, as served in November 2026** — `https://docs.temporal.io/develop/python/versioning`, Versioning (introduction)
  > With Versioning, you can modify your Workflow Definition so that new executions use the updated code, while existing ones continue running the original version.

  The page states that with Versioning a Workflow Definition can be changed so that new executions use the updated code while existing ones continue running the original version, by Worker Versioning or by patching. It bears on the claim by a neighbouring question: running executions kept on the code version they started under, not finished batches checked against their rule version, and it is silent on filters, checks and re-extraction. Conditions: Temporal Workflow Executions in the Python SDK, as served in November 2026, the versioning requirement applying to deterministic orchestration logic only.

- **Apache Software Foundation (Apache Spark documentation), framework documentation: Structured Streaming Programming Guide: APIs on DataFrames and Datasets, Spark 4.3.0 documentation** — `https://spark.apache.org/docs/latest/streaming/apis-on-dataframes-and-datasets.html`, Recovery Semantics after Changes in a Streaming Query > Types of changes
  > Changes in projection / filter / map-like operations: Some cases are allowed. For example: Addition / deletion of filters is allowed

  The page states that in a streaming query restarted from the same checkpoint, addition or deletion of filters is allowed, and that additions, deletions or schema modifications of stateful operations are not allowed between restarts. It bears on the claim only through the rule's clause on new filters for the remainder, and it is silent on checks of finished batches. Conditions: Spark 4.3.0 Structured Streaming queries restarted from one checkpoint. Not batch results of agents.

### R-13

Word a message that stops an agent for both cases, running or already finished, since a message can resume a finished agent: leave what is written in place, report each change made, and neither revert nor continue.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Create custom subagents, § Resume subagents
  > When Claude sends a completed subagent a message with the `SendMessage` tool, the subagent can resume in the background without a new `Agent` invocation.

  The passage says that when Claude sends a completed subagent a message with SendMessage, the subagent can resume in the background without a new Agent invocation, and that the same applies to a subagent Claude stopped with TaskStop once its stopped run has exited; the section adds that resuming starts a new run under the same ID, that a subagent the user stopped with x in /tasks or an SDK stop_task request doesn't auto-resume and refuses Claude's message, and that the built-in Explore and Plan agents can finish without giving Claude an ID to resume them with. It is a neighbouring question: it establishes that a message reaches a finished agent as a new run, the condition under which the claim's finished arm exists, and compares no wordings; the section's note says that the agent takes a message from its launcher as task direction (the next entry), and the section says that Claude can resume a subagent that stopped at its `maxTurns` limit to continue its work, and that a subagent Claude stopped with `TaskStop` resumes on a message once its stopped run has exited; it says nothing of an agent reverting written work or of what an agent does with a message that tells it to stop. Conditions: Claude Code subagents as documented in November 2026; before v2.1.304 a subagent messaged or resumed right after it finished could forget its most recent work; SendMessage doesn't require agent teams, and it refuses a send to a name a newer agent has taken.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Create custom subagents, § Resume subagents, the note on messages from agents
  > A subagent treats messages from the agent that launched it as normal task direction, including mid-task course corrections, and acts on them within its own permission settings.

  The note says that a subagent treats messages from the agent that launched it as normal task direction, mid-task course corrections included, and acts on them within its own permission settings, and that a message from an agent doesn't count as the user's approval for a pending permission prompt. It is a neighbouring question: both wordings the claim compares reach the agent as task direction, and the note compares no wordings and says nothing of reverting written work or of continuing after a stop. Conditions: Claude Code subagents as documented in November 2026; messages from the agent that launched the subagent, acted on within the subagent's own permission settings.

## The handover layer of a long run

### L-01

Keep a long run's state in one directory inside the repository, under the work it belongs to: `HANDOVER.md`, `queue.json`, `events.jsonl`, `journals/`, `outputs/` and the git-ignored marker directory `_status/` of M-01, whose counts the checkpoint writes into the handover's state block.

No published source was found that bears on this rule's own point.

### L-02

Write the handover file as the present design in five sections, Commission, State, Next action, Runbook and Open questions for the operator, every sentence true of the run as it stands; put chronology, such as pauses, resumptions and dates, in the event log.

No published source was found that bears on this rule's own point.

### L-03

Enter a decision the user took into the handover file as the rule it produced, such as `the cap is two`, in the section it governs, and append the decision itself to the event log as one line.

No published source was found that bears on this rule's own point.

### L-04

One writer per part of a run's state: `queue.py` sets units' states, run ids and the cap; the checkpoint sets agent counts, journal fields and the state block; both rewrite `queue.json` under one lock; the orchestrator writes the handover's prose; the event log only grows.

No published source was found that bears on this rule's own point.

### L-05

Before a run's first launch, create its queue with the cap and the units, run the first checkpoint, which makes the handover file from the template, write the Commission, Next action and Runbook sections, and checkpoint again with a commit.

No published source was found that bears on this rule's own point.

### L-06

Keep each unit in `queue.json` as pending, running, cut, failed or done; launch exactly what `queue.py next` prints, the first pending units whose units waited for are done, as many as the cap leaves free beside the running ones; the user sets the cap, and a cap of 0 pauses the run.

No published source was found that bears on this rule's own point.

### L-07

Mark a unit failed when its input or its product is wrong, otherwise cut when its run ended with agents unfinished, by a limit, a stop or a session end; continue a cut unit, and leave a failed one for the user.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § Resume after a pause › Which agents run again
  > starts over. Stopping the whole run doesn't count any agent as failed.

  The page says that at a relaunch an agent still running when the whole run was stopped starts over, and that stopping the whole run counts no agent as failed, while stopping one agent alone, by selecting it in /workflows and pressing x, counts as failing; a failed agent runs again with every agent the script starts after it, and an agent failed at a usage limit on v2.1.318 or later runs again while completed agents return their saved results, unless a later agent returned a result; a neighbouring question: it says how a relaunch treats a stopped agent and a failed one, not how often a failure on an unchanged input recurs, and the section gives no rate of recurring failures. Conditions: Claude Code as served in November 2026, a relaunch in the session that ran the workflow; before v2.1.305 completed agents could also run again in pipeline() items or parallel() tasks of several agents each; the page's failed agents include failures of any cause, a stop of one agent included, not only a wrong input.

### L-08

Checkpoint after every finished unit and at every check-in: one call copies the journal of each running or cut workflow unit it finds, counts its agents, classifies the markers, rewrites the state block, logs any change and commits the run directory alone, pushing nothing.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § Resume after a pause › Resume after you leave the session
  > the run stopped with the session, and Claude Code keeps the run's saved results under that session's directory in `~/.claude/projects/`.

  The page says that when the user chose Exit and stop tasks, or was not offered Move to background and exit, the run stopped with the session and Claude Code keeps the run's saved results under that session's directory in ~/.claude/projects/, that resuming the session with claude --resume lets Claude relaunch it, and that a fresh session has no earlier run to relaunch; it bears on the rule by placing a run's saved results outside the repository and tying their use to one session, which is why the checkpoint copies what it finds into the run directory; the passage is silent on the name and layout of the file that holds them. Conditions: Claude Code as served in November 2026, a local session; a backgrounded session can relaunch the run, and in a cloud session Claude Code also saves the results with the session's conversation history.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Create custom subagents § Resume subagents (subagent transcripts)
  > Claude Code deletes subagent transcripts after the `cleanupPeriodDays` retention period, 30 days by default

  The page says subagent transcripts are stored under ~/.claude/projects/{project}/{sessionId}/subagents/, persist within their session and are deleted after the cleanupPeriodDays retention period, 30 days by default, following the retention sweep rules; it bears on the rule by bounding how long a session's agent records stay on the machine, past which only a copy in the repository remains; the passage is silent on workflow journals. Conditions: Claude Code as served in November 2026; cleanupPeriodDays is a setting the user can change; the section defers to retention sweep rules on a page not saved here, and the settings reference § cleanupPeriodDays says Claude Code runs the deletion as a background sweep after a session starts, as long as it can safely determine the retention period.

### L-09

At every check-in, checkpoint; for each unit that ended, write its product and set it done, cut or failed; launch the units L-06 names and set each running with its run id; checkpoint again, and rewrite Next action when it changed.

No published source was found that bears on this rule's own point.

### L-10

While long agents run, schedule a check-in every 20 to 30 minutes as a fixed-interval `/loop` whose prompt is the check-in, and name that prompt in Next action, so that a new session arms the loop again.

- **Anthropic (Claude Code documentation), product documentation: Run prompts on a schedule, as served in November 2026** — `https://code.claude.com/docs/en/scheduled-tasks`, Run prompts on a schedule § Limitations, first item
  > Tasks only fire while Claude Code is running and idle. Closing the terminal or letting the session exit stops them firing.

  The page lists among the limits of session-scoped scheduling that tasks only fire while Claude Code is running and idle, and that closing the terminal or letting the session exit stops them firing; a neighbouring question: it bounds when a check-in can fire, which the claim's scope of sessions that stay open keeps, and measures no time from a unit's end to the next launch. Conditions: Claude Code as served in November 2026; the same item says backgrounding the session carries /loop tasks over to a background session, which keeps running without a terminal.

- **Anthropic (Claude Code documentation), product documentation: Run prompts on a schedule, as served in November 2026** — `https://code.claude.com/docs/en/scheduled-tasks`, Run prompts on a schedule § Limitations, items on resuming and on tasks kept across sessions
  > A [self-paced `/loop`](#let-claude-choose-the-interval) isn't restored either. To restart a loop that didn't come back, run `/loop` again.

  The page says claude --resume and --continue restore tasks scheduled with CronCreate except expired recurring tasks and one-shot tasks whose time has passed, that exiting between turns by choosing Exit and stop tasks also loses session-scoped tasks, that a self-paced /loop is not restored, and that a loop which did not come back is restarted by running /loop again; the last item of the same list says that with feature-flag fetching off Claude Code stores a task the user asked to keep across sessions in the project's .claude/scheduled_tasks.json file, and that a saved task runs only in the project folder where it was created; a neighbouring question: it says which later sessions get a loop back, the gap the rule's named prompt fills, and measures no launch times. Conditions: Claude Code as served in November 2026; recurring tasks expire 30 days after creation, and those created with CronCreate before v2.1.330 keep a limit of 7 days (§ Recurring task expiry); a restored recurring task does not fire for the runs it missed while the session was not running.

- **Anthropic (Claude Code documentation), product documentation: Run prompts on a schedule, as served in November 2026** — `https://code.claude.com/docs/en/scheduled-tasks`, Run prompts on a schedule § How session-scoped scheduled tasks run, opening paragraph and Jitter › How late a recurring task runs
  > Unless it runs every five minutes, a recurring task starts each run late by up to half the gap to the next run, and by at most 30 minutes.

  The page says a scheduled prompt fires between turns, waiting until the current turn ends when Claude is busy, and that a recurring task starts each run late by up to half the gap to its next run and by at most 30 minutes, a task with equal gaps being late by the same minutes every time, with 0 to 15 minutes for a task every 30 minutes; a neighbouring question: it says when a check-in fires against its schedule, not how long a unit's end waits for the next launch. Conditions: Claude Code as served in November 2026; a task written */5 * * * * is not delayed; one-shot tasks scheduled on :00 or :30 run up to 90 seconds early; next run times in the task rows require v2.1.299 or later.

- **Anthropic (Claude Code documentation), product documentation: Run prompts on a schedule, as served in November 2026** — `https://code.claude.com/docs/en/scheduled-tasks`, Run prompts on a schedule § Limitations, item on missed fires
  > No catch-up for missed fires.

  The page says a task whose scheduled time passes while Claude is busy on a long-running request fires once when Claude becomes idle, not once per missed interval; a neighbouring question: it says how missed fires are made up, and measures no time from a unit's end to the next launch; the item is silent on task notifications. Conditions: Claude Code as served in November 2026, session-scoped tasks; the same list adds that a restored recurring task does not fire for the runs it missed while the session was not running.

### L-11

The plugin's hooks checkpoint with a commit on `PreCompact` and `SessionEnd`, and on `SubagentStop` and `TaskCompleted` once the run's last commit is 300 seconds old, only where `queue.py` made the queue; `HANDOVER_HOOK_COMMIT=0` stops the commits; set `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS` to give the `SessionEnd` commit time.

- **Anthropic (Claude Code documentation), product documentation: Hooks reference, as served in November 2026** — `https://code.claude.com/docs/en/hooks`, Hooks reference § SessionEnd
  > Timeouts set on plugin-provided hooks don't raise the budget.

  The page says SessionEnd hooks have a default timeout of 1.5 seconds, applied at exit, /clear and an interactive /resume, and names two ways to give a hook more time: a per-hook timeout, which raises the overall budget to the highest per-hook timeout in the user's settings files, up to 60 seconds, a hook without its own timeout keeping the default, while timeouts set on plugin-provided hooks don't raise the budget; and CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS, which overrides the budget and becomes the timeout of each hook without its own; it bears on the claim by showing that the plugin's own timeout of 20 seconds leaves the final checkpoint the 1.5-second budget unless the user sets the variable or a SessionEnd hook in the user's own settings files carries a longer timeout, the page being silent on whether a budget raised that way lets the plugin hook run to its own 20 seconds; the section is silent on how long a checkpoint takes. Conditions: Claude Code as served in November 2026; before v2.1.268 the variable raised only the overall budget, and a hook without its own timeout was still cancelled after 1.5 seconds; SessionEnd hooks cannot block the session's end, and Claude Code discards their JSON output fields.

- **Anthropic (Claude Code documentation), product documentation: Hooks reference, as served in November 2026** — `https://code.claude.com/docs/en/hooks`, Hooks reference § TaskCompleted
  > This fires in two situations: when any agent explicitly marks a task as completed through the TaskUpdate tool

  The page says TaskCompleted runs when a task is being marked as completed, in two situations: an agent marks a task completed through the TaskUpdate tool, or an agent team teammate finishes its turn with in-progress tasks, and that it supports no matchers and fires on every occurrence; it bears on the claim by limiting what this event adds to the enabled arm to runs whose agents mark tasks through TaskUpdate or that run an agent team; the section is silent on workflow runs. Conditions: Claude Code as served in November 2026; the event fires on every occurrence, with no matcher to filter it.

- **Anthropic (Claude Code documentation), product documentation: Hooks reference, as served in November 2026** — `https://code.claude.com/docs/en/hooks`, Hooks reference § SubagentStop
  > Runs when a Claude Code subagent has finished responding.

  The page says SubagentStop runs when a Claude Code subagent has finished responding, matches on agent type, and receives the subagent's agent_id, agent_type, agent_transcript_path and last_assistant_message, and that it also fires when one of Claude Code's internal agents, such as prompt suggestions and /btw side questions, finishes; it bears on the claim by giving the enabled arm a per-agent event for sub-agents; the section is silent on whether a workflow's agents fire it. Conditions: Claude Code as served in November 2026; for the built-in web-fetch subagent Claude Code runs SubagentStop hooks from managed settings only; on v2.1.271 or later last_assistant_message holds a SubagentHandback subagent's closing text, not its delivered report.

- **Anthropic (Claude Code documentation), product documentation: Hooks reference, as served in November 2026** — `https://code.claude.com/docs/en/hooks`, Hooks reference § Reference scripts by path, Plugin scripts tab
  > When a plugin is enabled, its hooks merge with your user and project hooks.

  The page says plugin hooks are defined in hooks/hooks.json and, when the plugin is enabled, merge with the user's and the project's hooks; it bears on the claim by making the four hooks part of the enabled arm in every session where the plugin is enabled and its hooks are not blocked, with no settings block to copy. Conditions: Claude Code as served in November 2026; § Hook locations says allowManagedHooksOnly in managed settings blocks plugin hooks, those of plugins force-enabled in managed settings excepted, and points to another page for which plugins, and so which hooks, reach a cloud session; § Disable or remove hooks says disableAllHooks turns hooks off; the plugin manifest reference adds that a hooks file wraps the event map in a top-level hooks key.

### L-12

When Claude Code warns that most of a usage limit is used, such as `You've used 85% of your session limit`, the user or the orchestrator sets the queue's cap to 0 and checkpoints, and nothing launches until the cap is restored after the reset.

- **Anthropic (Claude Code documentation), product documentation: Error reference, as served in November 2026** — `https://code.claude.com/docs/en/errors`, Error reference § Usage limits › You've hit your session limit
  > Before a window runs out, Claude Code can warn you that you've used most of it, with a message such as `You've used 85% of your session limit, resets 3:45pm`.

  The page says that before a window runs out Claude Code can warn the user that most of it is used, with a message such as You've used 85% of your session limit, resets 3:45pm, and that rate_limits fields added to a custom status line, or the Desktop app's usage ring, show the remaining allowance; the same section says Claude Code blocks further requests until the reset and that a single burst of heavy activity, such as a large workflow fanout, can exhaust the weekly allowance before the session window resets; a neighbouring question: it names the moment the rule acts at and compares no outcomes of pausing; the section is silent on a fixed share at which the warning appears, on whether it reaches the model's context, and on any time given to running agents. Conditions: Claude Code as served in November 2026, sessions signed in with a claude.ai subscription; the page says the warning can appear, not that it always does.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § When a run hits your usage limit
  > The run hasn't already waited twice. When it hits the limit a third time, the agent fails.

  The page says a run pauses at a usage limit, the agents that hit it waiting for the reset, only when all of these hold: a claude.ai subscription without usage-based billing; an interactive terminal session other than a background, Remote Control or agent team teammate session, or a local Code-tab session other than the kinds the page excludes; autoContinueAtUsageLimit on; in the Code tab, the Auto-continue when limits reset checkbox checked; a limit that resets within 24 hours; and a run that has not already waited twice; otherwise the affected agent fails; it bears on the claim by describing its comparison arm: where launching until the limit makes an agent fail (a background session, a -p run, a limit, such as a weekly one, that resets more than 24 hours out, a third hit) and where the agents wait and run again after the reset; the section is silent on a warning before the limit. Conditions: Claude Code v2.1.271 or later, v2.1.319 or later in the Desktop Code tab, as served in November 2026; on earlier versions the affected agents fail.

- **Anthropic (Claude Code documentation), product documentation: Interactive mode, as served in November 2026** — `https://code.claude.com/docs/en/interactive-mode`, Interactive mode § Wait for a usage limit to reset
  > stops Claude mid-task, Claude Code waits in the open session and continues the task on its own after the limit resets.

  The page says that when a claude.ai usage limit stops Claude mid-task, Claude Code waits in the open session and continues the task after the reset, that automatic continue stops after three automatic continuations until the user sends another prompt or picks a wait, that Claude Code starts no wait on its own in Remote Control and agent team teammate sessions, for a reset more than 24 hours away or for an Opus or Sonnet limit while a model outside that family runs, and that it offers none in background sessions and -p runs; a neighbouring question: it concerns the orchestrator's own session waiting out a limit, the step after which the rule restores the cap, and says nothing of a run's agents. Conditions: Claude Code v2.1.234 or later, as served in November 2026, sessions signed in with a claude.ai subscription; API keys, cloud providers and usage-based billing have no reset to wait for; the wait ends without continuing when the user exits, sends a prompt or hands the conversation over, among other cases the page lists; automatic continue also stops after three continuations for a session-scoped scheduled task that runs through several reset windows.

### L-13

Continue a cut unit in a new session: pull, read Next action and the state block, mark cut every unit the dead session left running, skip the R-01 results on disk, then those `journal_done.py --drop-strings` reads from its snapshot, set it running, checkpoint.

- **Anthropic (Claude Code documentation), product documentation: Manage sessions, as served in November 2026** — `https://code.claude.com/docs/en/sessions`, Manage sessions § Where transcripts are stored
  > The entry format is internal to Claude Code and changes between versions, so scripts that parse these files directly can break on any release.

  The page says each line of a session transcript is a JSON object whose entry format is internal to Claude Code and changes between versions, so scripts that parse these files directly can break on any release, and points to /export and the script interfaces instead; a neighbouring question: it speaks of the stability of transcript files, which the claim's scope meets by naming the versions whose journal journal_done.py reads, and is silent on workflow journals. Conditions: Claude Code as served in November 2026; transcripts stored at ~/.claude/projects/<project>/<session-id>.jsonl unless CLAUDE_CONFIG_DIR moves them.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § Resume after a pause › Resume after you leave the session
  > In a fresh session, Claude has no earlier run to relaunch and starts the workflow over.

  The page says that a run stopped with its session, when the user chose Exit and stop tasks or was not offered Move to background and exit, keeps its saved results under that session's directory, that resuming the session with claude --resume lets Claude relaunch it, and that in a fresh session Claude has no earlier run to relaunch and starts the workflow over; it bears on part (a) of the claim by describing its comparison arm, a fresh session that starts the workflow over, and gives no count of agents; it is silent on part (b) and on reading the saved results from another session. Conditions: Claude Code as served in November 2026, a local session; a backgrounded session can relaunch the run; a cloud session keeps the results with its conversation history, and a reopened cloud session's relaunch returns completed agents' results; a relaunch that finds no saved results fails with nothing to resume.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § Resume after a pause › Which agents run again
  > Claude Code replays the run in the order agents start, and each agent either returns its saved result or runs again

  The page says a relaunch replays the run in the order agents start: a completed agent returns its saved result until the first agent whose prompt differs, which runs again with every agent after it; an agent still running when the whole run was stopped starts over; a failed agent runs again with every agent the script starts after it, stopping one agent alone counting as failing; and an agent failed at a usage limit on v2.1.318 or later runs again while completed agents return their saved results, unless a later agent returned a result; a neighbouring question: it concerns a relaunch in the session that ran the workflow, which the claim does not compare, and is silent on a new session. Conditions: Claude Code as served in November 2026; before v2.1.305 completed agents could also run again in pipeline() items or parallel() tasks of several agents each.

### L-14

Within a minute of launching a continuation, compare the first agent labels the new run starts with the labels missing from its skip list; stop a run that starts a finished label again, and check its skip list before relaunching.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § Cost
  > you can stop the run there at any time, usually without losing completed work

  The page says that to gauge the spend before a large task the user can run the workflow on a small slice first, that the /workflows view shows each agent's token usage as the run progresses, and that the run can be stopped there at any time, usually without losing completed work, pointing to Resume after a pause for what a stopped run keeps; it adds that the runtime's agent caps bound the cost of a runaway script; a neighbouring question: it makes a stop available at any point of a run and counts no agents started again before a stop. Conditions: Claude Code as served in November 2026; the page gives this as advice for gauging spend before a large task and says usually, not always; § Resume after a pause adds that Claude Code refuses a relaunch until the stopped run's agents have exited.

### L-15

A cap the user set is consent to continue a cut Agent-tool fan-out: after the M-09 scan, dispatch missing tasks and continue partial ones by M-11 within the cap, retry a task failed on a transient error once, list other failures under Open questions, checkpoint.

- **Anthropic (Claude Code documentation), product documentation: Error reference, as served in November 2026** — `https://code.claude.com/docs/en/errors`, Error reference § Automatic retries
  > Claude Code retries transient failures up to 10 times with exponential backoff before showing you an error.

  The page says Claude Code retries transient failures of its API requests, among them server errors, overloaded responses and request timeouts that arrive before any of the response has streamed, dropped connections and temporary 429 throttles, up to 10 times with exponential backoff before showing an error, that it does not always retry a failure that arrives partway through Claude's response, and that it has already made whatever retries apply when an error is shown; a neighbouring question about request-level retries: the section is silent on the errors a task records in its marker, such as a command or tool timeout, a third-party rate limit or a killed subprocess, and on whether a later dispatch of the whole task succeeds. Conditions: Claude Code as served in November 2026; the page lists the failures it retries, some only up to two times, and those it does not retry, such as a TLS certificate failure or a failure after Claude completed a block of text or a tool call.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Create custom subagents § Resume subagents
  > Resumed subagents retain their full conversation history, including all previous tool calls, results, and reasoning.

  The page says a resumed subagent keeps its full conversation history, that Claude resumes one with SendMessage by its ID or name, that a subagent stopped at its maxTurns limit returns output marked partial and can be resumed, and that a subagent the user stopped with x in /tasks or an SDK stop_task request does not auto-resume; a neighbouring question: it grounds the continuation of partial tasks by M-11, another part of L-15, and does not speak to the claim's comparison of transient with input failures. Conditions: Claude Code as served in November 2026; before v2.1.304 a subagent messaged or resumed right after it finished could forget its most recent work; Claude can resume one it stopped with TaskStop once that run has exited.

### L-16

Read a run's state from its run directory alone: transcripts and a workflow run's saved results lie outside the repository in the configuration directory of Claude Code, which keeps transcripts 30 days by default, and session-scoped scheduled tasks fire only while their session runs.

- **Anthropic (Claude Code documentation), product documentation: Manage sessions, as served in November 2026** — `https://code.claude.com/docs/en/sessions`, Manage sessions § Where transcripts are stored, opening paragraph and table
  > By default, Claude Code stores transcripts as JSONL at `~/.claude/projects/<project>/<session-id>.jsonl`

  The page says Claude Code stores transcripts as JSONL under ~/.claude/projects/<project>/, that CLAUDE_CONFIG_DIR moves the storage, that cleanupPeriodDays changes the 30-day retention, and that the entry format is internal and changes between versions; it bears on the rule by placing transcripts outside the repository and bounding their life; the section is silent on workflow runs. Conditions: Claude Code as served in November 2026; Claude Desktop and Cowork transcripts follow an age limit of their own, desktopSessionCleanupPeriodDays.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Create custom subagents § Resume subagents (subagent transcripts)
  > subagent transcripts persist within their session

  The page says subagent transcripts are stored as agent-{agentId}.jsonl under ~/.claude/projects/{project}/{sessionId}/subagents/, persist within their session, can be resumed after a restart by resuming the same session, and are deleted after the cleanupPeriodDays retention period, 30 days by default; it bears on the rule by placing sub-agent records outside the repository under the same bound; the passage is silent on workflow journals. Conditions: Claude Code as served in November 2026; the section defers to retention sweep rules on a page not saved here, and the settings reference § cleanupPeriodDays says the deletion runs as a background sweep after a session starts, as long as Claude Code can safely determine the retention period.

- **Anthropic (Claude Code documentation), product documentation: Orchestrate subagents at scale with dynamic workflows, as served in November 2026** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § Resume after a pause › Resume after you leave the session, cloud paragraph
  > Claude Code also saves the run's results with the session's conversation history, which survives when the session's VM is reclaimed.

  The page says that in a cloud session Claude Code also saves a workflow run's results with the session's conversation history, which survives when the session's VM is reclaimed, and that the item above it keeps a local run's saved results under the session's directory in ~/.claude/projects/; it bears on the rule by tying a run's saved results to one session's store, local or cloud; the passage is silent on how long they are kept. Conditions: Claude Code as served in November 2026; a relaunch that finds no saved results fails with nothing to resume.

- **Anthropic (Claude Code documentation), product documentation: Run prompts on a schedule, as served in November 2026** — `https://code.claude.com/docs/en/scheduled-tasks`, Run prompts on a schedule § Limitations, first item
  > Tasks only fire while Claude Code is running and idle. Closing the terminal or letting the session exit stops them firing.

  The page says session-scoped tasks only fire while Claude Code is running and idle, and that closing the terminal or letting the session exit stops them firing; it bears on the rule by tying a scheduled heartbeat to its session; the section ends by pointing unattended scheduling to cloud scheduled tasks, GitHub Actions and Desktop scheduled tasks. Conditions: Claude Code as served in November 2026; backgrounding a session carries its /loop tasks to a background session; claude --resume restores unexpired tasks scheduled with CronCreate, none after Exit and stop tasks; with feature-flag fetching off, Claude Code stores a task the user asked to keep across sessions in the project's .claude/scheduled_tasks.json, and a saved task runs only in the project folder where it was created.

### L-17

When a unit consumes the product of another, queue it with `queue.py add <id> --after <id>`, so `queue.json` keeps the dependency as an edge, and read which unit waits for which from the figure the checkpoint draws in the state block.

- **M. Ghoniem, J.-D. Fekete, P. Castagliola, paper: On the readability of graphs using node-link and matrix-based representations: a controlled experiment and statistical analysis, Information Visualization 2005** — `doi:10.1057/palgrave.ivs.9500092`, Abstract; row R1 of the research report (`experiment`, fit transfer)
  > When graphs are bigger than twenty vertices, the matrix-based visualization outperforms node-link diagrams on most tasks. Only path finding is consistently in favor of node-link diagrams.

  On seven generic tasks a matrix beat node-link diagrams past twenty vertices on most of them, and path finding stayed with node-link. A neighbouring question: the reading of a drawn graph in two forms, not an edge list against prose. Finding which unit waits for which follows a path, the one task node-link kept, and the checkpoint's edge list with its arrows is the text form of a node-link figure. Conditions: random graphs and generic tasks; the abstract alone.

- **S. M. Hurley, L. R. Novick, paper: Solving problems using matrix, network, and hierarchy diagrams: the consequences of violating construction conventions, Quarterly Journal of Experimental Psychology 63(2), 2010** — `doi:10.1080/17470210902888908`, Abstract; row R4 of the research report (`experiment`, fit transfer)

  Matrix and network diagrams drawn against their construction conventions slowed inference and made it less accurate, and hierarchies showed no such effect. A neighbouring question: the cost of a figure that breaks its form's conventions, which bears on drawing a dependency as nodes joined by one relation rather than as a list or a tree; it does not compare a figure with prose. Conditions: students; the abstract alone.

- **R. Xiao et al., paper: FlowBench: revisiting and benchmarking workflow-guided planning for LLM-based agents, EMNLP 2024** — `arXiv:2406.14884`, Table 4, read in full; row R35 of the research report (`experiment·models`, fit transfer)

  Over 51 scenarios in 6 domains, workflow knowledge given as text, code or a Mermaid flowchart raised single-scenario success over none, for GPT-4o from 35.1 to 41.7–43.2 and for GPT-4-Turbo from 31.9 to 37.8–41.5, and the formats differed by a few points, with no significance test reported in the parts the report's run read. A neighbouring question: an agent planning from a workflow it is given, not a session or an operator reading in a handover which unit waits for which. It points the claim's way only on giving the dependencies in an explicit form against none; with text, code and flowchart a few points apart, it does not favour a figure over prose. Conditions: GPT-4o, GPT-4-Turbo and GPT-3.5-Turbo, models older than the session that continues a run.

## The completion-marker protocol

### M-01

Each sub-agent of a fan-out writes one completion marker for its task, into a status directory kept out of version control, as its last action after every output is fully written; the orchestrator counts a task done by its marker alone.

- **Apache Software Foundation (Apache Hadoop), project documentation, 3.3.5, last published 2023-03-15** — `https://hadoop.apache.org/docs/stable/hadoop-aws/tools/hadoop-aws/committer_architecture.html`, S3A Committers: Architecture and Implementation, § Job Commit of the v1 file output committer
  > Merge all files/directories in all task committed paths into final destination path. Optionally; create 0-byte _SUCCESS file in destination path.

  The page's v1 job commit merges all files and directories in all task committed paths into the final destination path and then, optionally, creates a 0-byte _SUCCESS file, which its pseudocode touches after the merge loop. It bears on the claim by showing a marker written after all output, the order the claim counts by, while it is silent on how often a marker so placed stands for complete output and on markers written by each task, its marker being one per job, written by the job committer. Conditions: Hadoop FileOutputCommitter v1 job commit, version 3.3.5 of the page, one optional _SUCCESS file per job written by the job committer.

- **Apache Software Foundation (Apache Hadoop), project documentation, 3.3.5, last published 2023-03-15** — `https://hadoop.apache.org/docs/stable/hadoop-mapreduce-client/hadoop-mapreduce-client-core/manifest_committer.html`, Manifest committer page, options table, row mapreduce.fileoutputcommitter.marksuccessfuljobs
  > Create a _SUCCESS marker file on successful completion. (and delete any existing one in job setup)

  The options table describes mapreduce.fileoutputcommitter.marksuccessfuljobs as creating a _SUCCESS marker file on successful completion and deleting any existing one in job setup, with true as its default. It bears on the claim by showing a marker created only on success and cleared when a job is set up, so that one left by an earlier job does not stand for the new one's output, while it is silent on comparing a count by marker with a count by output files. Conditions: Hadoop manifest committer for Azure and Google Cloud Storage, version 3.3.5 of the page, one marker per job output directory.

- **Apache Software Foundation (Apache Airflow), project documentation, 3.4.0** — `https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html`, Best Practices, § Creating a task
  > You should treat tasks in Airflow equivalent to transactions in a database. This implies that you should never produce incomplete results from your tasks.

  Under Creating a task the page says to treat tasks in Airflow as equivalent to transactions in a database and never to produce incomplete results from them, an example being incomplete data in HDFS or S3 at the end of a task. It bears on the claim by naming an incomplete output as the failure to avoid, while it prescribes no marker and is silent on how a task's completion is counted. Conditions: Airflow 3.4.0 tasks, which Airflow can retry, with outputs in databases, HDFS or S3.

### M-02

Install every marker atomically: write it whole under a temporary name in the marker's own directory, a name no reader takes for a marker, then rename it over the final name; a reader sees the previous marker or the new one, never part.

- **The Open Group and IEEE, standard, IEEE Std 1003.1-2024 (Base Specifications Issue 8)** — `https://pubs.opengroup.org/onlinepubs/9799919799/functions/rename.html`, rename, renameat, § DESCRIPTION
  > Otherwise, if the directory entry named by new exists, it shall be removed and old renamed to new. In this case, a directory entry named new shall remain visible to other threads throughout the renaming operation and refer either to the file referred to by new or old before the operation began.

  The DESCRIPTION says that when the directory entry named by new exists it shall be removed and old renamed to new, and that a directory entry named new shall remain visible to other threads throughout the renaming operation and refer either to the file referred to by new or old before the operation began. It bears on the rule by stating the behaviour its last clause relies on, while it is silent on the content of old, which the rule has written whole before the rename, and on what survives a power loss. Conditions: rename() in IEEE Std 1003.1-2024 of a file over an existing entry that is not a directory, old and new not resolving to the same file, visibility to other threads during the operation.

- **Python Software Foundation, library reference, 3.15.2 documentation** — `https://docs.python.org/3/library/os.html`, os — Miscellaneous operating system interfaces, os.replace
  > If dst exists and is a file, it will be replaced silently if the user has permission. The operation may fail if src and dst are on different filesystems. If successful, the renaming will be an atomic operation (this is a POSIX requirement).

  The entry for os.replace says that a dst that exists and is a file is replaced silently if the user has permission, that the operation may fail if src and dst are on different filesystems, and that a successful renaming is an atomic operation, which it calls a POSIX requirement. It bears on the rule by giving the call a Python script uses for the rename and the reason to keep the temporary file on the final name's filesystem, while it is silent on durability. Conditions: Python 3.15.2 documentation of os.replace, a dst that is a file the user has permission to replace, a renaming that succeeds.

- **The Open Group and IEEE, standard, IEEE Std 1003.1-2024 (Base Specifications Issue 8)** — `https://pubs.opengroup.org/onlinepubs/9799919799/functions/rename.html`, rename, renameat, § ERRORS, [EXDEV]
  > The file named by old and the directory in which the directory entry named by new is to be created or replaced are on different file systems and the implementation does not support hard links between file systems.

  Among the errors of rename(), [EXDEV] names the case in which the file named by old and the directory in which the entry named by new is to be created or replaced are on different file systems and the implementation does not support hard links between file systems. It bears on the rule by naming the failure that a temporary file in the marker's own directory avoids. Conditions: rename() in IEEE Std 1003.1-2024, an error the page marks [CX], arising only where the implementation does not support hard links between file systems.

- **Apache Software Foundation (Apache Spark), project documentation, latest, as served in November 2026** — `https://spark.apache.org/docs/latest/cloud-integration.html`, Integration with Cloud Infrastructures, § Spark Streaming and Object Storage
  > Files only appear in an object store once they are completely written; there is no need for a workflow of write-then-rename to ensure that files aren’t picked up while they are still being written.

  Under Spark Streaming and Object Storage the page says that files only appear in an object store once they are completely written, so no workflow of write-then-rename is needed to keep files from being picked up while they are being written, and applications can write straight to the monitored directory. It bears on the rule by naming write-then-rename as the workflow that keeps a file from being read while it is written, and by bounding the need for it, which the page finds absent on an object store. Conditions: Spark Streaming monitoring a path in an object store for new files. The same section says checkpoints belong in a store implementing a fast and atomic rename(), which an object store may lack.

### M-03

Derive each task's id from what defines its unit of work (a record's slug, a chapter's index, a file's path) behind a phase prefix, so that a re-dispatch lands on the same id.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, § Edit a saved script
  > Claude Code makes `Date.now()`, `Math.random()`, and a no-argument `new Date()` throw inside the script, so that a [relaunched run](#resume-after-a-pause) repeats the same `agent()` calls.

  Under Timestamps and randomness the page says Claude Code makes Date.now(), Math.random() and a no-argument new Date() throw inside the script, so that a relaunched run repeats the same agent() calls, and that a timestamp is passed in through args. It bears on the rule by showing the runtime's replay relying on calls that a clock or a random value would change between runs, while it is silent on task ids and on markers. Conditions: Claude Code dynamic workflow scripts as the page was served in November 2026, a relaunch that replays a run from its saved results.

- **The Kubernetes Authors, project documentation, as served in November 2026** — `https://kubernetes.io/docs/concepts/workloads/controllers/job/`, Jobs, § Completion mode
  > Indexed: the Pods of a Job get an associated completion index from 0 to .spec.completions-1.

  Under Completion mode, stable since Kubernetes v1.24, the Pods of an Indexed Job get an associated completion index from 0 to .spec.completions-1, and the Job is considered complete when there is one successfully completed Pod for each index. It bears on the rule by showing completion reckoned per stable index and not per Pod attempt, while the index is a number the controller assigns, not one derived from the unit's content. Conditions: Kubernetes Jobs with a non-null .spec.completions in Indexed completion mode, stable since v1.24, as the page was served in November 2026.

### M-04

Make the marker a JSON object that carries the task's result: its task id equal to its file name, its status, the task's output paths, the error when it failed, and the value the sub-agent also returns as usual, from which resume rebuilds the aggregation.

- **Apache Software Foundation (Apache Hadoop), project documentation, 3.3.5, last published 2023-03-15** — `https://hadoop.apache.org/docs/stable/hadoop-aws/tools/hadoop-aws/committer_architecture.html`, S3A Committers: Architecture and Implementation, § integration testing, SuccessData
  > the _SUCCESS marker file saved is no-longer a 0-byte file, it is a JSON manifest file, as implemented in org.apache.hadoop.fs.s3a.commit.files.SuccessData. This file includes the committer used, the hostname performing the commit, timestamp data and a list of paths committed.

  In the section on integration testing the page says that the _SUCCESS marker file saved is no longer a 0-byte file but a JSON manifest, implemented in org.apache.hadoop.fs.s3a.commit.files.SuccessData, which includes the committer used, the hostname performing the commit, timestamp data and a list of paths committed, and that it served to verify that the correct committer had been invoked. It bears on the rule by showing a completion marker that carries a payload with the outputs, while the payload is read by tests and not used to rebuild a job's result. Conditions: Hadoop S3A committers, version 3.3.5 of the page, one manifest per job, the payload used in assertions of the test suite and since extended to collect metrics.

- **Apache Software Foundation (Apache Hadoop), project documentation, 3.3.5, last published 2023-03-15** — `https://hadoop.apache.org/docs/stable/hadoop-mapreduce-client/hadoop-mapreduce-client-core/manifest_committer.html`, Manifest committer page, § Verifying that the committer was used
  > The new committer will write a JSON summary of the operation, including statistics, in the _SUCCESS file. If this file exists and is zero bytes long: the classic FileOutputCommitter was used.

  Under Verifying that the committer was used the page says the new committer writes a JSON summary of the operation, including statistics, in the _SUCCESS file, that a zero-byte file shows the classic FileOutputCommitter was used, and that the manifest and S3A committers all use the same JSON format. It bears on the rule by showing readers that take the marker's content and not its presence alone, while it is silent on recovering a task's result from it. Conditions: Hadoop manifest committer for Azure and Google Cloud Storage and the S3A committers, version 3.3.5 of the page, one summary per job.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, § When to use a workflow, comparison table
  > | Where intermediate results live | Claude's context window | Claude's context window | A shared task list | Script variables |

  The comparison table under When to use a workflow gives, for where intermediate results live, Claude's context window for subagents and for skills, a shared task list for agent teams and script variables for workflows. It bears on the rule by placing a subagent's result in a context the orchestrator can lose, while it is silent on what survives the loss of that context and on markers. Conditions: Claude Code subagents, skills, agent teams and workflows as the table describes them, as the page was served in November 2026, the table giving a workflow's interruption as resumable in the same session.

### M-05

Treat a marker's times as the agent's own account: before folding them into a state file, check them against facts held apart (the parent stage's completion, the outputs' modification times) and, on a contradiction, keep the consistent value and record the discrepancy.

No published source was found that bears on this rule's own point.

### M-06

A finished task's marker says done, every output complete. On an error it cannot recover from, a task writes a marker that says failed, with the error. Both statuses are final.

- **Apache Software Foundation (Apache Hadoop), project documentation, 3.3.5, last published 2023-03-15** — `https://hadoop.apache.org/docs/stable/hadoop-aws/tools/hadoop-aws/committer_architecture.html`, S3A Committers: Architecture and Implementation, table of the COMMIT_ marker files
  > If there are no COMMIT_ marker files, the job is considered not to have attempted to commit itself yet. The presence of COMMIT_SUCCESS or COMMIT_FAIL are taken as evidence that the previous job completed successfully or unsuccessfully; the AM then completes with a success/failure error code, without attempting to rerun the job.

  The table of COMMIT_ marker files names COMMIT_STARTED, COMMIT_SUCCESS and COMMIT_FAIL, and the page says that with no COMMIT_ marker the job is considered not to have attempted to commit itself, and that COMMIT_SUCCESS or COMMIT_FAIL is taken as evidence that the previous job completed successfully or unsuccessfully, the AM then completing with a success or failure error code without attempting to rerun the job. It bears on the rule by showing a failure marker read as final as a success marker, while the markers are written for a whole job. Conditions: Hadoop MapReduce application master restart during job commit, markers in the AM's staging area, version 3.3.5 of the page. A COMMIT_STARTED without a completion marker leads to a new commit where the committer declares its job commit repeatable.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, § What the saved script looks like
  > An `agent()` call resolves to `null` if you stop it mid-run or it hits an unrecoverable API error.

  The page says an agent() call resolves to null if you stop it mid-run or it hits an unrecoverable API error, and that pipeline() keeps each null in its results array. It bears on the rule by showing that the runtime's result does not separate a stopped agent from a failed one, while it is silent on markers, and an agent ended by an API error writes no failed marker of its own. Conditions: Claude Code dynamic workflows as the page was served in November 2026, the null result of an agent() call, the slot of an agent that stalled on every attempt included.

### M-07

While a task spans several artifacts, rewrite its marker after each one is complete with status partial and the artifacts finished so far, in order, each write atomic; the final done marker replaces it, and partial never counts as done.

- **Temporal Technologies, product documentation, as served in November 2026** — `https://docs.temporal.io/encyclopedia/detecting-activity-failures`, Detecting Activity failures, § Activity Heartbeat
  > A Heartbeat can include an application layer payload that can be used to save Activity Execution progress. If an Activity Task Execution times out due to a missed Heartbeat, the next Activity Task can access and continue with that payload.

  Under Activity Heartbeat the page says a Heartbeat can include an application layer payload that can be used to save Activity Execution progress, and that if an Activity Task Execution times out due to a missed Heartbeat, the next Activity Task can access and continue with that payload. It bears on the claim by describing the practice the claim tests, a checkpoint handed to the next attempt, while it reports no count of work done again with and without the payload. Conditions: Temporal Activities that heartbeat, a timeout due to a missed Heartbeat, as the page was served in November 2026. The page says heartbeating does nothing in Local Activities and that the Worker may throttle Heartbeats.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, § Resume after a pause, Which agents run again
  > **Still running when you stopped**: starts over. Stopping the whole run doesn't count any agent as failed.

  Under Which agents run again the page says an agent still running when you stopped starts over, and that stopping the whole run doesn't count any agent as failed. It bears on the claim by describing the arm without a checkpoint, a relaunch that starts such an agent from its prompt, while it is silent on the artifacts that agent had written before the stop. Conditions: Claude Code dynamic workflows stopped and relaunched from their saved results, as the page was served in November 2026. Claude Code refuses the relaunch until the agents of the stopped run have exited.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents.md`, Create custom subagents, § Resume subagents
  > When a subagent stops at its [`maxTurns`](#supported-frontmatter-fields) limit, Claude Code marks the returned output as partial, and Claude can resume the subagent to continue its work.

  Under Resume subagents the page says that when a subagent stops at its maxTurns limit Claude Code marks the returned output as partial and Claude can resume the subagent to continue its work. It bears on the claim by showing a partial status of the product itself, held in the session and not on disk, while it is silent on what a new dispatch writes again. Conditions: Claude Code subagents that stop at a maxTurns limit, as the page was served in November 2026. The maxTurns row of the frontmatter table says the partial marking requires Claude Code v2.1.246 or later.

- **Apache Software Foundation (Apache Hadoop), project documentation, 3.3.5, last published 2023-03-15** — `https://hadoop.apache.org/docs/stable/hadoop-aws/tools/hadoop-aws/committer_architecture.html`, S3A Committers: Architecture and Implementation, § Job Recovery Before commitJob()
  > The longer the task, the higher the risk of failure, the more value there is in recovering the work in progress.

  Under Job Recovery Before commitJob() the page says that only the failure of the job driver requires a job restart, that its probability is independent of the number of tasks executed in parallel and due simply to the duration of the query, and that the longer the task, the higher the risk of failure and the more value there is in recovering the work in progress. It bears on the claim by tying the value of recovering work in progress to a task's length, while it gives no figures and says that fast queries can recover by rerunning the entire job. Conditions: Hadoop job recovery after an application master failure, version 3.3.5 of the page, a statement of design without figures.

### M-08

Before the fan-out, derive the expected task ids from the artifact that defines the work and save them, one per line, beside the markers; then give each sub-agent its id, the marker directory and the marker instructions as its prompt's last section.

- **Apache Software Foundation (Apache Hadoop), project documentation, 3.3.5, last published 2023-03-15** — `https://hadoop.apache.org/docs/stable/hadoop-aws/tools/hadoop-aws/committer_architecture.html`, S3A Committers: Architecture and Implementation, § Job Recovery Before commitJob()
  > The job history file of the previous attempt is loaded and scanned to determine which tasks were recorded as having succeeded.

  Under Job Recovery Before commitJob() the page says that the job history file of the previous attempt is loaded and scanned to determine which tasks were recorded as having succeeded, that a successful task the committer recovers is not re-executed, and that all other tasks are queued for execution. It bears on the rule by showing recovery reckoned against the job's whole task set, while it is silent on where that set is kept. Conditions: Hadoop MapReduce job recovery before job commit, in the application master, the job history written by the framework itself, version 3.3.5 of the page.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, § Resume after you leave the session
  > In a fresh session, Claude has no earlier run to relaunch and starts the workflow over.

  Under Resume after you leave the session the page says that a run stopped with its session keeps its saved results under that session's directory, that the session can be resumed with claude --resume and the workflow relaunched, and that in a fresh session Claude has no earlier run to relaunch and starts the workflow over. It bears on the rule by showing the runtime's record of finished agents tied to its session, while an expected list and markers on disk can be read from any session. Conditions: Claude Code dynamic workflows whose session ended, as the page was served in November 2026. A resumed session relaunches the run from its saved results, and a cloud session keeps them with its conversation history.

### M-09

On resume, sort the expected ids by marker into done, failed, partial, missing (no marker) and invalid (unparseable or without a usable status, never done), and markers outside the expected list into stale; recover each done task's value from its marker and leave it unrun.

- **Apache Software Foundation (Apache Hadoop), project documentation, 3.3.5, last published 2023-03-15** — `https://hadoop.apache.org/docs/stable/hadoop-aws/tools/hadoop-aws/committer_architecture.html`, S3A Committers: Architecture and Implementation, § Hadoop MR Commit algorithm “1”
  > This algorithm is designed to handle a failure and restart of the Job driver, with the restarted job driver only rerunning the incomplete tasks; the output of the completed tasks is recovered for commitment when the restarted job completes.

  The page says the v1 commit algorithm, the default in Hadoop 2.x, is designed to handle a failure and restart of the job driver, with the restarted job driver only rerunning the incomplete tasks and the output of the completed tasks recovered for commitment when the restarted job completes. It bears on the claim by describing a recovery of the kind the claim tests, while it gives no count of reruns with and without it. Conditions: Hadoop FileOutputCommitter v1, a restart of the job driver before job commit, version 3.3.5 of the page, at a commit time the page gives as O(files). The page says that under the v2 algorithm all output must be deleted on a failure.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, § Resume after a pause, Which agents run again
  > **Failed**: runs again, and so does every agent the script starts after it, even ones that completed.

  Under Which agents run again the page says a Failed agent runs again, and so does every agent the script starts after it, even ones that completed, and gives the case of a script that starts A, B, C and D where B failed: relaunching returns A from cache and runs B, C and D again. It bears on the claim by describing the relaunch arm, while it reports no count of runs. Conditions: Claude Code dynamic workflows relaunched from their saved results, as the page was served in November 2026. On v2.1.318 or later an agent failed at a usage limit runs again while completed agents return their saved results, unless the script called another agent after the failure and that agent returned a result: then every agent the script starts after the failed one also runs again. Before v2.1.305 completed agents could also run again when an unedited script's pipeline() items or parallel() tasks ran more than one agent each.

### M-10

Before re-dispatching, report the buckets; under a cap the user set, act by L-15, otherwise ask the user; re-dispatch a task failed on its input only once its input is fixed, and report stale markers without acting on them.

- **Apache Software Foundation (Apache Hadoop), project documentation, 3.3.5, last published 2023-03-15** — `https://hadoop.apache.org/docs/stable/hadoop-aws/tools/hadoop-aws/committer_architecture.html`, S3A Committers: Architecture and Implementation, table of the COMMIT_ marker files
  > The presence of COMMIT_SUCCESS or COMMIT_FAIL are taken as evidence that the previous job completed successfully or unsuccessfully; the AM then completes with a success/failure error code, without attempting to rerun the job.

  The page says that COMMIT_SUCCESS or COMMIT_FAIL is taken as evidence that the previous job completed successfully or unsuccessfully, and that the AM then completes with a success or failure error code without attempting to rerun the job. It bears on the claim by showing a framework that does not rerun a job whose failure is recorded, while it is silent on how often a rerun of such a job would succeed. Conditions: Hadoop MapReduce application master restart during job commit, version 3.3.5 of the page.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents.md`, Create custom subagents, § API errors in subagents
  > Once the underlying API error clears, ask Claude to retry the task or [resume the subagent](#resume-subagents).

  Under API errors in subagents the page says that when a fallback model chain is configured and a subagent meets a failure the chain covers, such as its model being unavailable, Claude Code switches the subagent to the first model in the chain that accepts the request, and the subagent keeps working, and that once the underlying API error clears Claude can be asked to retry the task or resume the subagent. It bears on the claim by advising a retry after a failure the claim's scope leaves out, an API error that clears, while it is silent on errors in a task's own work. Conditions: Claude Code subagents that ended on an API error, as the page was served in November 2026.

### M-11

On resume, continue a partial task by resuming its sub-agent while it is addressable by ID or name, since a resumed one keeps its history; otherwise dispatch the task anew, naming the artifacts its marker lists as not to redo.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents.md`, Create custom subagents, § Resume subagents, first paragraph
  > Each subagent invocation creates a new instance rather than continuing an earlier one. To continue an existing subagent's work, ask Claude to resume it.

  The page says each subagent invocation creates a new instance rather than continuing an earlier one, and that to continue an existing subagent's work Claude is asked to resume it. It bears on the claim by stating that the arm of a new dispatch is a new instance and no continuation of the earlier one, while it is silent on cost. Conditions: Claude Code subagents started with the Agent tool, as the page was served in November 2026.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents.md`, Create custom subagents, § Resume subagents, second paragraph, first and third sentences
  > Resumed subagents retain their full conversation history, including all previous tool calls, results, and reasoning.

  The page says resumed subagents retain their full conversation history, including all previous tool calls, results and reasoning, and that before v2.1.304 a subagent messaged or resumed right after it finished could forget its most recent work. It bears on the claim by stating what the resumed arm carries, while it reports no token count for a resume against a new dispatch. Conditions: Claude Code subagents resumed with SendMessage by ID or name, as the page was served in November 2026, v2.1.304 or later for the most recent work. The page says the built-in Explore and Plan agents can finish without giving Claude an ID.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents.md`, Create custom subagents, § Resume subagents, list of how subagent transcripts persist, item Session persistence
  > subagent transcripts persist within their session. You can [resume a subagent](#resume-subagents) after restarting Claude Code by resuming the same session.

  The page says subagent transcripts persist within their session, that a subagent can be resumed after restarting Claude Code by resuming the same session, and that Claude Code deletes subagent transcripts after the cleanupPeriodDays retention period, 30 days by default. It bears on the claim by bounding the resume to the session that holds the transcript, while it is silent on a resume from another session. Conditions: Claude Code sessions as the page was served in November 2026, transcripts kept for cleanupPeriodDays, 30 days by default.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, § When an agent stalls and restarts
  > The new attempt starts without the stalled attempt's transcript. Files the stalled attempt already changed stay changed, and the tokens it spent stay in the run's total.

  Under When an agent stalls and restarts the page says an agent whose output stops arriving for long enough starts over from the same prompt, that the new attempt starts without the stalled attempt's transcript, that files the stalled attempt already changed stay changed and that the tokens it spent stay in the run's total. It bears on the claim by describing a restart that carries neither the history of a resume nor a list of finished artifacts, while it is silent on how many artifacts the new attempt writes again. Conditions: Claude Code dynamic workflows as the page was served in November 2026, automatic restarts after a stall, at most five per agent.

### M-12

Make every task safe to re-run: a re-dispatch writes to the same output paths as the first run and replaces their content, never appends to it, so each path holds one run's output after any number of re-runs.

- **Apache Software Foundation (Apache Airflow), project documentation, 3.4.0** — `https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html`, Best Practices, § Creating a task
  > Airflow can retry a task if it fails. Thus, the tasks should produce the same outcome on every re-run. Some of the ways you can avoid producing a different result - Do not use INSERT during a task re-run, an INSERT statement might lead to duplicate rows in your database. Replace it with UPSERT. Read and write in a specific partition.

  Under Creating a task the page says Airflow can retry a task if it fails, so tasks should produce the same outcome on every re-run, and names ways to avoid a different result: no INSERT during a re-run, since it might lead to duplicate rows, but UPSERT, reads and writes in a specific partition, never the latest available data, and no now() inside a task. It bears on the rule by prescribing for Airflow tasks the practice the rule asks of a re-dispatch, while its same outcome rests on a fixed input as well, which the rule leaves to the task. Conditions: Airflow 3.4.0 tasks, which Airflow can retry, writing to databases, S3 or HDFS, with input read from a specific partition such as data_interval_start.

- **The Kubernetes Authors, project documentation, as served in November 2026** — `https://kubernetes.io/docs/concepts/workloads/controllers/job/`, Jobs, § Handling Pod and container failures, paragraph on a Pod that fails as a whole
  > This means that your application needs to handle the case when it is restarted in a new pod. In particular, it needs to handle temporary files, locks, incomplete output and the like caused by previous runs.

  The page says that when a Pod fails the Job controller starts a new Pod, so the application needs to handle being restarted in a new pod, in particular temporary files, locks, incomplete output and the like caused by previous runs. It bears on the rule by naming the leftovers a re-run meets, while it leaves to the program how to handle them. Conditions: Kubernetes Jobs whose Pods fail, a Pod kicked off its node or a container failed under restartPolicy Never, as the page was served in November 2026.

- **The Kubernetes Authors, project documentation, as served in November 2026** — `https://kubernetes.io/docs/concepts/workloads/controllers/job/`, Jobs, § Handling Pod and container failures, note on .spec.parallelism = 1 and .spec.completions = 1
  > the same program may sometimes be started twice.

  The page says that even with .spec.parallelism = 1, .spec.completions = 1 and restartPolicy Never the same program may sometimes be started twice, and that with both greater than 1 several pods may run at once and must be tolerant of concurrency. It bears on the rule by showing that the platform itself can duplicate a run, while it is silent on how outputs are written. Conditions: Kubernetes Jobs of any parallelism, as the page was served in November 2026. Above a parallelism of 1 the page adds that pods must tolerate concurrency, which a write by replacement does not settle.

### M-13

When a workflow run stops or its session ends, the agents then running start over at relaunch, so dispatch long-running sub-agents in waves of about three: one interruption loses at most one wave's work in flight, and the saved expected list keeps missing tasks findable.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, § Resume after a pause, Which agents run again
  > **Still running when you stopped**: starts over. Stopping the whole run doesn't count any agent as failed.

  Under Which agents run again the page says an agent still running when you stopped starts over and that stopping the whole run doesn't count any agent as failed. It bears on the claim by stating the loss of one stop as the work of the agents in flight, the number a wave bounds, while it gives no count of tokens. Conditions: Claude Code dynamic workflows stopped and relaunched from their saved results, as the page was served in November 2026. Claude Code refuses the relaunch until the agents of the stopped run have exited.

- **Apache Software Foundation (Apache Hadoop), project documentation, 3.3.5, last published 2023-03-15** — `https://hadoop.apache.org/docs/stable/hadoop-aws/tools/hadoop-aws/committer_architecture.html`, S3A Committers: Architecture and Implementation, § Job Recovery Before commitJob()
  > The only lost work is that of all tasks in progress -those which had generated data but were not yet committed.

  Under Job Recovery Before commitJob() the page says that with v1 task recovery the only lost work is that of all tasks in progress, those which had generated data but were not yet committed, and that the probability of a driver failure is independent of the number of tasks executed in parallel and due simply to the duration of the query. It bears on the claim by bounding the loss of one failure by the work in flight, while by the same page the longer run that waves give faces a higher risk of a failure. Conditions: Hadoop FileOutputCommitter v1, application master failure, tasks committing their output one by one, version 3.3.5 of the page.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, § Resume after you leave the session
  > If you background your session or exit Claude Code while a workflow run is in progress, the run doesn't continue on its own.

  The page says that if you background your session or exit Claude Code while a workflow run is in progress, the run doesn't continue on its own and continues only when Claude relaunches it, replaying it from its saved results, and that in a fresh session Claude starts the workflow over. It bears on the claim by placing the end of a session among the interruptions after which running agents are run again, while it gives no count of tokens. Conditions: Claude Code dynamic workflows whose session was backgrounded or exited, as the page was served in November 2026. A run in a background session can be relaunched there, and a resumed session relaunches it from its saved results.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, § When a run hits your usage limit
  > the run pauses rather than failing that agent. The agents that hit the limit wait for the reset, and no new agents start.

  Under When a run hits your usage limit the page says the run pauses rather than failing the agent that hit the limit, that the agents that hit it wait for the reset while no new agents start, and that shortly after the reset the waiting agents run again and the run continues on its own. It bears on the claim by leaving a usage limit out of the interruptions that end a fan-out, the reason the rule names a stop and the end of a session, while it gives no count of tokens. Conditions: Claude Code dynamic workflows on v2.1.271 or later, or v2.1.319 or later in the Desktop Code tab, as the page was served in November 2026. The run pauses only when the conditions the page lists hold, among them a claude.ai subscription without usage-based billing and an interactive terminal session or a local Code tab session, and otherwise the affected agent fails, as on earlier versions.

### M-14

When a task edits a long-lived shared file in place rather than creating one, record in every marker it writes that file's sha256 as found before its first edit, so resume can tell whether the file changed at all.

- **Anthropic, product documentation, as served in November 2026** — `https://code.claude.com/docs/en/workflows.md`, Orchestrate subagents at scale with dynamic workflows, § When an agent stalls and restarts
  > The new attempt starts without the stalled attempt's transcript. Files the stalled attempt already changed stay changed, and the tokens it spent stay in the run's total.

  Under When an agent stalls and restarts the page says the new attempt starts without the stalled attempt's transcript, that files the stalled attempt already changed stay changed and that the tokens it spent stay in the run's total. It bears on the claim by showing a shared file that can carry part of an edit no running agent remembers, while it names no way to detect that change. Conditions: Claude Code dynamic workflows as the page was served in November 2026, automatic restarts after a stall, at most five per agent.

- **The Kubernetes Authors, project documentation, as served in November 2026** — `https://kubernetes.io/docs/concepts/workloads/controllers/job/`, Jobs, § Handling Pod and container failures, paragraph on a Pod that fails as a whole
  > This means that your application needs to handle the case when it is restarted in a new pod. In particular, it needs to handle temporary files, locks, incomplete output and the like caused by previous runs.

  The page says that when a Pod fails the Job controller starts a new Pod, so the application needs to handle being restarted in a new pod, in particular temporary files, locks, incomplete output and the like caused by previous runs. It bears on the claim by naming the incomplete output of an earlier run as what a restarted program meets, an edit in place cut short being one such output, while it names no way to detect it. Conditions: Kubernetes Jobs whose Pods fail, as the page was served in November 2026.

### M-15

When a sub-agent cannot run the marker script, as when Python is missing or the script's path is unknown, have it write the marker with its file-writing tool to `<id>.json.tmp` in the status directory and rename it to `<id>.json` with one `mv`.

- **IEEE and The Open Group, standard: The Open Group Base Specifications Issue 8, rename(), IEEE Std 1003.1-2024 (POSIX.1-2024)** — `https://pubs.opengroup.org/onlinepubs/9799919799/functions/rename.html`, System Interfaces, rename(), DESCRIPTION
  > a directory entry named new shall remain visible to other threads throughout the renaming operation and refer either to the file referred to by new or old before the operation began.

  The passage prescribes that when the entry named new exists it is removed and old is renamed to new, and that throughout the operation an entry named new stays visible to other threads and refers either to the file new or the file old referred to before it began. It bears on the claim by the atomic replacement M-02 relies on; it speaks of the rename() function, not of the shell's mv, and is silent on a name that did not exist before the rename. Conditions: systems conforming to POSIX.1-2024; the guarantee is stated for the case where new exists and for other threads, while the rule's reader is another process; the shell command the rule uses is not the passage's subject.

- **Anthropic (Claude Code documentation), product documentation: Create custom subagents, as served in November 2026** — `https://code.claude.com/docs/en/sub-agents`, Create custom subagents, § Available tools
  > It also keeps `Read`, `Grep`, `Glob`, `LSP`, `Bash`, `PowerShell`, `Edit`, `Write`, `NotebookEdit`

  The passage says that a subagent running in the background, whose built-in tool set the second filter reduces, keeps among others Bash, Edit and Write. It bears on the claim by keeping in a background subagent the two tools the fallback uses; it is silent on whether Write installs a file at once, on the mv command, and on an agent type whose own definition names fewer tools. Conditions: subagents running in the background in Claude Code as documented in November 2026.

## What Claude Code keeps for a long run

The rows of the table that closes `references/handover.md` of the skill, each with the page and the passage its behaviour is worded by. The pages are quoted as served in November 2026.

- **autoContinueAtUsageLimit** — `https://code.claude.com/docs/en/settings-reference`, All settings § autoContinueAtUsageLimit
  > When none of those sets the key, a project or local settings file that sets it turns the feature off rather than being ignored.

  Claude Code reads the setting, on by default from v2.1.234, from user settings, --settings and managed settings only; when none of those sets the key, a project or local settings file turns the feature off by setting it. Row 2 states the wait the setting turns on.

- **Waiting for a usage limit to reset (session)** — `https://code.claude.com/docs/en/interactive-mode`, Interactive mode § Wait for a usage limit to reset
  > After three automatic continuations, automatic continue stops

  From v2.1.234, in an interactive session signed in with a claude.ai subscription and automatic continue on (row 1), Claude Code waits after a usage limit stops the task and continues it after the reset. Claude Code starts no wait on its own in Remote Control or agent team teammate sessions, for a reset more than 24 hours away, or for an Opus or Sonnet limit while the session runs a model outside that family, and offers none in background sessions, -p runs, or under API keys, cloud providers and usage-based billing; an exit, a prompt the user sends and the other cases the page lists end the wait; after three automatic continuations automatic continue stops until the next prompt or a wait the user picks.

- **A workflow run at a usage limit** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § When a run hits your usage limit
  > The run hasn't already waited twice. When it hits the limit a third time, the agent fails.

  From v2.1.271, v2.1.319 in the Desktop Code tab, a workflow run pauses at a claude.ai usage limit, its agents waiting for the reset, only when all of these hold: a subscription without usage-based billing; an interactive terminal session other than a background, Remote Control or agent team teammate session, or a local Code-tab session other than an SSH, WSL, Dispatch, scheduled-task, Remote Control or corporate-launcher session and without CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC; autoContinueAtUsageLimit on; in the Code tab, its Auto-continue checkbox checked unless managed settings set autoContinueAtUsageLimit to true; a reset within 24 hours; no two earlier waits. Otherwise the agent fails.

- **Warning before a usage window runs out** — `https://code.claude.com/docs/en/errors`, Error reference § Usage limits › You've hit your session limit
  > Before a window runs out, Claude Code can warn you that you've used most of it

  Before a window runs out, Claude Code can warn the user that most of it is used, with a message such as You've used 85% of your session limit, resets 3:45pm; a custom status line shows the remaining allowance once the user adds the rate_limits fields to it, and the Desktop app shows it in its usage ring.

- **Relaunch of a workflow run** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § Resume after a pause › Which agents run again
  > Claude Code replays the run in the order agents start, and each agent either returns its saved result or runs again

  In the session that ran it, Claude Code replays a relaunched run in the order agents start: a completed agent returns its saved result until the first agent whose prompt differs, which runs again with every later agent; a failed agent runs again with every agent started after it, unless it failed at a usage limit on v2.1.318 or later and no later agent returned a result; stopping one agent alone in /workflows counts as its failure; an agent running at a stop of the whole run starts over; before v2.1.305 completed agents in pipeline() items or parallel() tasks of several agents each could also run again.

- **A workflow run after its session ends** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § Resume after a pause › Resume after you leave the session
  > In a fresh session, Claude has no earlier run to relaunch and starts the workflow over.

  A run does not continue on its own when the user backgrounds or exits its session; after Exit and stop tasks, Claude Code keeps its saved results under that session's directory in ~/.claude/projects/; Claude relaunches it in the resumed or background session, and in a fresh session Claude starts the workflow over.

- **Workflow results in a cloud session** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § Resume after a pause › Resume after you leave the session
  > Claude Code also saves the run's results with the session's conversation history, which survives when the session's VM is reclaimed.

  In a cloud session Claude Code also saves a run's results with the session's conversation history, which survives when the session's VM is reclaimed; in the reopened session, a relaunch returns completed agents' saved results.

- **Session transcripts** — `https://code.claude.com/docs/en/sessions`, Manage sessions § Where transcripts are stored
  > The entry format is internal to Claude Code and changes between versions, so scripts that parse these files directly can break on any release.

  Claude Code stores session transcripts as JSONL files under ~/.claude/projects/<project>/, a location CLAUDE_CONFIG_DIR moves, in an entry format internal to Claude Code that changes between versions; the sweep of row 9 deletes them.

- **Retention sweep (cleanupPeriodDays)** — `https://code.claude.com/docs/en/settings-reference`, All settings § cleanupPeriodDays
  > The sweep deletes transcripts without showing a message

  In a background sweep after a session starts, as long as it can safely determine the retention period, Claude Code deletes session transcripts and other application data older than cleanupPeriodDays, 30 days by default, without showing a message; from v2.1.248 it keeps by default the transcripts of sessions started or most recently continued in Claude Desktop or Cowork past this period, with exceptions such as the HIPAA configuration.

- **Sub-agent transcripts** — `https://code.claude.com/docs/en/sub-agents`, Create custom subagents § Resume subagents
  > subagent transcripts persist within their session

  Claude Code stores each sub-agent transcript as agent-{agentId}.jsonl under the session's subagents/ directory; compaction of the main conversation leaves them unaffected; Claude can resume a sub-agent after a restart once the user resumes the same session; the sweep of row 9 deletes them.

- **Resuming a sub-agent by message** — `https://code.claude.com/docs/en/sub-agents`, Create custom subagents § Resume subagents
  > Resumed subagents retain their full conversation history, including all previous tool calls, results, and reasoning.

  Claude resumes a completed sub-agent, or one it stopped with TaskStop once that run has exited, with SendMessage by its ID or name; the resumed sub-agent keeps its full history; before v2.1.304 a sub-agent could forget its most recent work when messaged right after it finished; Claude Code does not auto-resume a sub-agent the user stopped with x in /tasks or an SDK stop_task request, and refuses Claude's message to it.

- **SubagentStop hook** — `https://code.claude.com/docs/en/hooks`, Hooks reference § SubagentStop
  > Runs when a Claude Code subagent has finished responding.

  Claude Code runs SubagentStop hooks when a sub-agent has finished responding, matched on agent type, with agent_id, agent_type, agent_transcript_path and last_assistant_message, which on v2.1.271 or later holds a SubagentHandback sub-agent's closing text, not its report; the event fires for Claude Code's internal agents too, such as prompt suggestions and /btw side questions; for the built-in web-fetch sub-agent Claude Code runs only the SubagentStop hooks from managed settings.

- **TaskCompleted hook** — `https://code.claude.com/docs/en/hooks`, Hooks reference § TaskCompleted
  > when any agent explicitly marks a task as completed through the TaskUpdate tool

  Claude Code runs TaskCompleted hooks when an agent marks a task completed through the TaskUpdate tool or an agent team teammate finishes its turn with tasks in progress, on every occurrence; the event supports no matchers.

- **PreCompact hook** — `https://code.claude.com/docs/en/hooks`, Hooks reference § PreCompact
  > Runs before Claude Code is about to run a compact operation.

  Claude Code runs PreCompact hooks before a manual /compact or an automatic compaction; a hook blocks the compaction by exiting with code 2.

- **SessionEnd hook and its time budget** — `https://code.claude.com/docs/en/hooks`, Hooks reference § SessionEnd
  > Timeouts set on plugin-provided hooks don't raise the budget.

  Claude Code gives SessionEnd hooks at exit, /clear and interactive /resume a shared budget of 1.5 seconds; per-hook timeouts in the user's settings files raise it to the highest of them, up to 60 seconds, a hook without its own timeout keeping 1.5 seconds, while a timeout set on a plugin hook raises nothing; CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS overrides the budget and, from v2.1.268, becomes the timeout of each hook without its own; a SessionEnd hook cannot block the session's end.

- **Plugin hooks** — `https://code.claude.com/docs/en/hooks`, Hooks reference § Reference scripts by path, Plugin scripts tab
  > When a plugin is enabled, its hooks merge with your user and project hooks.

  A plugin defines its hooks in hooks/hooks.json; when the plugin is enabled, its hooks merge with the user's and the project's hooks.

- **Session-scoped scheduled tasks and /loop** — `https://code.claude.com/docs/en/scheduled-tasks`, Run prompts on a schedule § Limitations
  > Tasks only fire while Claude Code is running and idle.

  Tasks fire only while Claude Code runs and is idle, a fire missed while Claude is busy running once when it becomes idle; on claude --resume or --continue Claude Code restores CronCreate tasks except expired recurring ones and one-shots whose time passed, restores none after Exit and stop tasks, and does not restore a self-paced /loop; a recurring task expires 30 days after creation, or 7 days when created with CronCreate before v2.1.330; a new session starts without an earlier session's tasks unless the user asked to keep a task across sessions, which with feature-flag fetching off Claude Code stores in the project's .claude/scheduled_tasks.json and runs only in the project folder where it was created.

- **Run times of a recurring task** — `https://code.claude.com/docs/en/scheduled-tasks`, Run prompts on a schedule § How session-scoped scheduled tasks run
  > Unless it runs every five minutes, a recurring task starts each run late by up to half the gap to the next run, and by at most 30 minutes.

  Except a task written */5 * * * *, a recurring task runs late by up to half the gap to its next run and by at most 30 minutes, by the same minutes every time when its gaps are equal; a task due while Claude is busy waits until the current turn ends.

- **Backgrounding a session** — `https://code.claude.com/docs/en/scheduled-tasks`, Run prompts on a schedule § Limitations, first item
  > carries `/loop` tasks over to a background session, which keeps running without a terminal

  When the user backgrounds a session, Claude Code carries its /loop tasks over to a background session, which keeps running without a terminal.

- **CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS** — `https://code.claude.com/docs/en/env-vars`, Environment variables § CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS
  > By default, a run executes up to 16 agents at once, fewer when Claude Code has fewer CPUs available

  The variable sets how many agents one workflow run executes at once, 1 to 256; by default a run executes up to 16, fewer when Claude Code has fewer CPUs; queued agent() calls wait for a free slot; higher values raise memory use; the variable requires v2.1.269 or later.

- **Prompt cache of workflow agents** — `https://code.claude.com/docs/en/workflows`, Orchestrate subagents at scale with dynamic workflows § Prompt caching in a fan-out
  > its cache holds for five minutes by default, including on a Claude subscription

  A workflow agent's requests fall outside the main conversation's cache TTL bucket, so its cache holds five minutes by default, on a subscription too, unless subagentPromptCacheTtl is 1h.

- **CLAUDE_CODE_RESUME_INTERRUPTED_TURN** — `https://code.claude.com/docs/en/env-vars`, Environment variables § CLAUDE_CODE_RESUME_INTERRUPTED_TURN
  > Set to `1` to automatically resume if the previous session ended mid-turn.

  With the variable at 1, Claude Code continues a session that ended mid-turn automatically on resume, used in SDK mode so the SDK need not re-send the prompt; CLAUDE_CODE_RESUME_INTERRUPTED_TURN_MAX_AGE_MS, from v2.1.211, bounds the age of the last transcript message, and when it is unset or 0 no bound applies, except that some turns, such as one that ended with an API error, resume only within six hours of their last message.

- **CLAUDE_CODE_TASK_LIST_ID** — `https://code.claude.com/docs/en/env-vars`, Environment variables § CLAUDE_CODE_TASK_LIST_ID
  > Share a task list across sessions.

  Claude Code sessions that set the same ID share one task list, where they have the Task tools.

- **CLAUDE_CONFIG_DIR** — `https://code.claude.com/docs/en/env-vars`, Environment variables § CLAUDE_CONFIG_DIR
  > All settings, session history, and plugins are stored under this path.

  The variable overrides the configuration directory, ~/.claude by default, under which Claude Code stores all settings, session history and plugins; Claude Code reads it from the shell, user settings or managed settings and ignores it in project and local settings.

- **claude --resume** — `https://code.claude.com/docs/en/sessions`, Manage sessions § What a resumed session restores
  > the resumed session restores the conversation along with the state saved in it

  A resumed session restores the conversation from the last compaction's summary on, the model and, from a terminal without -p, the permission mode, each with exceptions the page lists; the user passes flags such as --mcp-config, --plugin-dir, --add-dir, --settings and --tools again, except when reopening a running background session or resuming one by full session ID with --bg.

- **/goal** — `https://code.claude.com/docs/en/hooks`, Hooks reference § Stop
  > command is a built-in shortcut for a session-scoped prompt-based Stop hook

  The /goal command is a built-in shortcut for a session-scoped, prompt-based Stop hook that keeps the session working toward a condition.
