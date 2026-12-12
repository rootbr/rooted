# Designing a run of several agents

Each rule stands under its id, and a rule that rests on another names it by that id.

## What a run spends and how the spend is read

- **S-01.** Give an agent its inputs and lookups in the brief, so that it has nothing to explore for: each round of tool use sends its whole context again, and the context grows by every result.
- **S-02.** State the expected tool calls in the brief (four to seven for an extraction batch, about thirty for a pack of six claims) and set the type's turn cap well above them: an agent stopped at the cap returns a partial result.
- **S-03.** Give an agent that takes everything from its brief a type that starts without the user, project and local instruction files, and disable the MCP servers, skills and plugins no run uses: what they load rides in every agent's prefix.
- **S-04.** Give the agents of one fan-out the same model, effort, agent type, tools, output schema and working directory; inside an agent, keep model, tools and prompt fixed and free of timestamps, and pass new state as an appended message.
- **S-05.** Keep the five-minute prompt cache, written at 1.25 times base input price, for agents whose requests come under five minutes apart, as it refreshes at no additional charge; the one-hour cache writes at 2 times and suits reuse five to sixty minutes apart.
- **S-06.** Plan a run against the usage limits it shares with the session that launched it, every other run and every sub-agent of the account, and read a saving weighted by API price as an estimate of the saving on those limits.
- **S-07.** Read a run's output tokens from the OpenTelemetry API request events, which carry each request's final count and its workflow run id; on Claude Code versions before 2.1.307 a sub-agent transcript can carry the output count taken at the start of the stream.
- **S-08.** Before choosing a lever to cut a run's spend, break its spend down by step, and compare each step's tool calls per agent with the call budget its brief states.

## Code or agent

- **C-10.** Give code every step whose input and output can be stated formally and an agent only the judgement; a step that is mostly prose, or costs under about 1 % of the run on the path to publication, stays with its agent.
- **C-01.** Keep a stored mark for each input source, such as the last message, commit or item read, and advance it only after the run completes, so the next run reads only the units newer than the mark.
- **C-02.** Parse and prepare an agent's input records with a command that writes them as ready files; the agent works only from those files. For example, a command exports each tracker issue as one file with its title, description and comments in fixed fields, and the brief names the folder.
- **C-03.** Before any agent sees a window of inputs, drop by script every unit that carries no signal, such as duplicates, items already recorded and text that only repeats a template. For example, a window of support threads loses the threads the run's own bot opened and the notices generated from one fixed form.
- **C-04.** Cap each raw input an agent receives, such as a diff at 40,000 characters, and when it runs over, cut the largest files first.
- **C-05.** Let a script settle every item it can decide (a link by literal id or best word match, a class by a rule, a measurable limit on generated text) and give agents only the rest, with an index narrowed to those items. For example, a linker script links every item that quotes a ticket key, and an agent gets only the items without one, with the index entries that share words with them.
- **C-06.** Once tests or other finished artefacts exist, run them by script, spread over the available environments into one log, and wait on outside jobs such as CI or a deploy with a background command that notifies on completion.
- **C-07.** Keep a run's state in the script: record each finished step as a compact summary with the path of its result file, and give an agent that needs a step's result that file's path.
- **C-08.** Do the bookkeeping between a run's rounds by script: record each result, apply the answers the operator has already given, perform the outward writes already consented to and print the arguments that resume the run.
- **C-09.** Have a script classify the diff of each fix, and let a fix that changes only comments, documentation or other text no build or test reads land without a re-run of the test environments; every other fix runs them.

## The brief

- **B-01.** Give any step that takes more than a tenth of a run's cost its own brief and call budget.
- **B-02.** A step's brief holds the rules that step applies and no others, its data inline, the result schema, lookup commands that read anything too large to inline by record, the write zone and the call budget.
- **B-09.** Have a script write each agent's brief to a file, and give the agent a prompt that names the command which writes it and prints its path, so the brief's text stands in one place.
- **B-03.** When an agent starts without the project's CLAUDE.md files or below the top effort, its brief states the conventions it is judged against, where things lie, facts a script can precompute, known findings to check against and what a deeper pass finds unasked.
- **B-04.** For a step that edits named places in code, have a script build one file holding the code at those places and the tests the plan lists, line-numbered and stamped with the commit, read in one call.
- **B-05.** Have an agent that reads code fetch several places in each turn of tool use, through one command that prints several named bodies under headers or several reads issued together, since in Claude Code each turn sends a request carrying the whole conversation. For example, a reader command takes a list of `path:Symbol` names and prints each body under its name in one call.
- **B-06.** Have an agent record its result through one command that checks it against the schema and reports every error at once; on a rewrite the agent fixes only what the command reported and sends only the changed fields of a large result. For example, the command takes the result file, prints each schema error with the path of its field, and stores nothing until no error remains.
- **B-07.** Pass a workflow's arguments as real structured objects, or a file path for a large list; a script that shortens them cuts only free text, keeps every key its logic reads whole, and validates them before launch.
- **B-08.** Put an executor's standing rules in its agent type's definition: write only where the task names, git read-only, no sub-agents, the report's shape, the completion marker; a task then states what to do, in which files, what to read first and how to verify.

## Executor, model and effort

- **X-14.** Choose each step's executor by its work: a script for a step C-10 gives to code; `agent-runs:brief-worker` to execute a finished brief; `agent-runs:brief-judge` for one judgement whose inputs the brief holds; an agent loading the project's instruction files for work that navigates the project.
- **X-13.** Do the discovery of what a task needs, the verdict that a defect is real and a design decision in the main session; agents may gather, triage and check the evidence for each, and the session decides from their results.
- **X-01.** The orchestrator records the tree's state before launch and, after the checks of G-07 pass, makes the commit itself.
- **X-02.** Name the model and the effort in every agent call of a workflow: when nothing else assigns a workflow agent a model, it runs on the session's model.
- **X-11.** Set a subagent's effort through the Agent tool's `effort` parameter, else its definition's `effort` field; the documentation names three places where typed `ultrathink` raises a turn to `xhigh`, the terminal prompt, VS Code's chat box and a local desktop Code-tab session, and no task prompt.
- **X-03.** Before a role runs ten times or more, run it on three to five items of its real input against a reference result, and record the quality and the token cost before choosing its model and effort for the series.
- **X-10.** Run the pilot of X-03 at two neighbouring settings of model and effort, such as the planned one and the next cheaper, on the same units, scoring both against one reference.
- **X-16.** Record a measured comparison of two arms, a pilot of X-03 or X-10 or a verdict of F-06, with each arm's tokens and seconds beside any percentage, the number of runs with the smallest and largest result of each arm, and the verdict in one sentence with its interval and its n. For example: "merged, 41,200 against 58,900 tokens (−30 %) and 212 against 260 s, 5 runs each, 39,800–43,100 against 55,400–61,700 tokens; the merge costs fewer tokens, interval of the difference −19,900 to −15,500, n = 5".
- **X-04.** Start a role's effort from its model's documented guidance, lower for a well-specified task and higher for a harder or longer one, and step it down only where a pilot on the role's own kind of input shows quality holds.
- **X-15.** Where no pilot has set a role's effort, the owner's working start is `xhigh` for a judging role, such as a skeptic, and `high` for a role that executes a finished brief; X-04 names the documented start and the pilot that moves either.
- **X-05.** Move a role to a cheaper model only when its spend lies on the price lines where that model is cheaper, as for a brief-fed role making few calls, and the pilot of X-03 holds quality.
- **X-12.** When a role moves to a cheaper model under X-05, name in its call the effort level it ran at on the dearer model and pilot it there; lowering that level is a further change with a pilot of its own under X-04.
- **X-06.** For important work, run the one independent check that closes it, the verifier before publishing or the arbiter over a refutation, in a fresh context on a model other than the one that did the work and its earlier checks.
- **X-07.** When a role runs on a model with a usage limit of its own, retry it once in the same role on a model outside that limit when its agent fails or returns nothing.
- **X-08.** When a workflow calls a custom agent type the session may lack, catch the type-not-found error, run the step on the default agent, log it once and send that type's later calls straight to the default.
- **X-09.** Launch a workflow whose script was edited during the session by its script path, or reload the workflow directories before calling it by name: a call by name runs the version the session last read.

## Fewer agents for the same work

- **F-01.** Split work across several agents only where it divides into independent parts; keep a task whose steps run in sequence over a shared context in one agent.
- **F-06.** When tuning a workflow, check each pair of neighbouring steps: keep apart a pair that divides, merge into one agent a pair that runs in sequence over one context, and record each verdict with its measured difference in tokens and time.
- **F-02.** Give one agent several items of one kind, such as a pack of six claims to check, all remarks of one review or a dozen failing tests to triage, rather than one agent per item.
- **F-07.** Split a bounded research question, one whose themes can be listed before launch, among a few researchers, one per theme, and send all their proposals to one skeptic.
- **F-03.** When more is wanted from each source, add fields to the per-source result schema and keep the number of agents as it is.
- **F-04.** Brief an agent that checks a pack of claims to mark a verdict partial whenever its reason names a limit of its coverage, and to check each rejection against the current branches and running environments, not only the text given.
- **F-05.** Let each skeptic judge a verdict on its own, and call an arbiter only on a refutation; give a low-stakes verdict one skeptic holding every lens, and spend none where a later step checks the verdict anyway. For example, a verdict that a test is flaky needs no skeptic when the next stage re-runs every flaky test.

## Concurrency

- **P-01.** Run at most as many agents at once as the scarcest shared resource holds, such as a test environment or the account's limit; queue the rest visibly, run timing-sensitive work on a quiet machine, and re-run each failure on a free environment before judging it.
- **P-03.** Before a parallel launch, check that every shared service, setting and credential the briefs rely on is up and as the briefs state, and close each gap first. For example, a brief that names a test database and an access token gets a pre-flight script that connects with that token and reads one row before any agent starts.
- **P-04.** Scope a lock to the resource it protects: a service that runs once per environment takes a per-environment lock, so work on one environment never holds the others; a machine-wide lock only for a resource the whole machine shares. For example, environments that each run their own database take one lock each, and a package cache the whole machine shares takes one lock for all.
- **P-02.** With more units than slots, start the next unit the moment a slot frees, up to the documented default caps: 16 concurrent agents in a workflow run, fewer on fewer CPUs, and 20 running Agent-tool subagents per session.
- **P-07.** While one wave of agents runs, prepare the next wave's inputs that do not depend on the running wave's results, in separate runs that only write them, so the next wave starts the moment slots free.
- **P-12.** Assign test files to the test environments so that each environment gets a near-equal number of files and a near-equal sum of expected durations; the run lasts as long as its most loaded environment.
- **P-13.** Chain the waves of each test environment with a shell script that waits for the end marker of a wave in its log and starts the next, with no model turn between; one script, parameterized by group, runs once per group on its environment.
- **P-06.** Pass each item to the next stage as soon as it is ready unless that stage needs all results at once; give writes that may touch one file to different waves; and allocate the identifiers parallel agents create at execution, in the orchestrator.
- **P-14.** Let the orchestrator alone write a fan-out's shared state file, folding the sub-agents' markers into it after the fan-out returns; each sub-agent writes its outputs and its own marker, never the state file.
- **P-11.** Choose the executor of a decided change by whether a script locates every edit: where it does, brief-driven steps per zone of files in waves and one verifier; otherwise one agent carrying the change, with an independent verifier when a leftover would matter.
- **P-05.** When agents run the functional tests of a product that calls a model, run them against a scripted provider double with a time budget on every wait, and keep the live model for the tests that need its real answers.
- **P-08.** When agents land a change in several steps, run the full regression once, on the final branch: a script separates new failures from those already known, and an agent triages only the new failures, checking each against the base branch.
- **P-09.** Let a run take each reversible decision by default and record it where the operator can overturn it; stop the run only for an irreversible decision or a write outside the local workspace, such as a push or a message. For example, the name of a new local file is a reversible decision, and dropping a local table that has no backup is an irreversible one.
- **P-10.** When little of the usage limit is left, finish the nearly done, cheap work first, start nothing new while a large run nears the limit, and schedule large runs for hours when nothing else draws on the account.
- **P-15.** When two sessions share one machine or checkout, agree before either writes which files each may write and when, name one session the only owner of the test environments, and let each commit only its own hunks.

## Quality guards

- **G-02.** Before a new or cheaper scheme takes over a series, pilot it on three to five finished batches; a blind judge compares each unit with the old output; each kind of loss becomes a brief demand, and the pilot repeats until none is unexplained. For example, when a new scheme misses the due date in every unit that carries one, its brief gains a line that asks for due dates.
- **G-11.** While the pilot of G-02 runs beside a live series on the old scheme, pause the live run once the pilot's cost shows a saving above the threshold set before the pilot, and resume the series on the scheme the pilot's comparison accepts.
- **G-09.** Log each quality step's hit rate, the share of outputs it changed or sent back, beside its cost; before cutting a step, count its hits on past outputs, which needs no pilot, and keep the step while its hits justify its cost.
- **G-10.** Give a confirming result that no later step checks, such as a claim upheld, a record found consistent or a check found clean, a skeptic of its own.
- **G-01.** Before a fan-out, run one item through every step that has never run, and launch the parallel items only after it passes. For example, a first item that reaches the publishing step shows whether the target accepts the write, before every parallel item fails on it at once.
- **G-03.** Run worker agents' tests in a harness that refuses connections beyond the loopback interface and reads of credentials, so a test an agent writes or runs can reach only what listens on its own machine.
- **G-04.** Reject an outcome that carries no reason: a failing test names its mechanism and anchors it in a line of code, and a skip names what the environment lacked and does not count as coverage. For example, "the parser drops the last field, `parse.
- **G-05.** Give an independent verifier the task and the result and withhold the author's claims; it anchors each finding in a quoted line. One fix round follows, then a recheck of the closures only; before it the author sweeps whole any group the verifier found incomplete.
- **G-12.** Brief G-05's independent verifier to hunt by three lenses: completeness, everything the task asks for is done; meaning kept, no change alters what the original meant; rules, the result keeps each rule the task names.
- **G-14.** Return a verdict to the agent that gave it only together with a fact that agent did not have, such as a quoted line, a command's output or a passage of a source, and send no bare request to reconsider. For example, "are you sure the two records are duplicates?" is not sent; "the second record names another module in its line 41: does the verdict stand?" is.
- **G-06.** After parts are built in parallel, each builder in its own write zone under one naming contract, run one critic over the assembled whole and one verifier of the contracts between parts before the next step, besides any per-part checks.
- **G-07.** After the agents finish, the orchestrator runs the deterministic checks itself, such as the write-zone check, the schema check and the tests, accepts the run on their exit codes, and in its account of the run names each check with its command and exit status and each check that did not run as not run.
- **G-08.** Check each factual claim in an agent's report against its source, such as the file, log or page it names, before relaying the claim to a reader. For example, before relaying that a function has no callers, search the tree for its name.
- **G-13.** Right before the fix step, check each long-lived working copy against the current base branch: fast-forward a copy with no commits of its own, and bring a copy with its own commits up to the base before the fix starts.
