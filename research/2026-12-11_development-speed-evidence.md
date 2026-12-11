# How the developer agent finishes a change sooner

A coding agent whose tools run fast spends its time generating tokens, so the developer agent gets faster by producing fewer output tokens and fewer serial requests, not by faster tools. The evidence points to six levers that keep quality:

- design only a change that exceeds what the implementer handles alone;
- keep a brief to decisions, constraints and checks;
- hand the agent a small, script-selected set of cards instead of a library to browse;
- set effort by measurement and leave thinking to the effort setting rather than to prompt wording;
- batch independent tool calls;
- keep one change in one agent context.

Hard caps, token budgets and instructions to hurry cost quality in every controlled test found.

This report synthesises five research notes written in parallel on 2026-12-11. Each note quotes its sources with locators, and each finding below names the note and the finding id that carry it. The criteria at the end are candidates. None is admitted to a skill yet: each one goes through `/scientific-method` before it becomes a card or a line of the developer agent's prompt or of the `software-craft` skill.

| Note | Question |
|--|--|
| `development-speed/q1-where-time-goes.md` | Where a coding agent's time and tokens go, and which reductions keep its success |
| `development-speed/q2-planning-before-code.md` | When a separate plan pays off, what it must contain and how long it is |
| `development-speed/q3-context-supply.md` | How much context an agent is given, in what form, and what excess context costs |
| `development-speed/q4-reasoning-effort.md` | How reasoning effort and thinking length affect quality, tokens and time |
| `development-speed/q5-agent-loop-latency.md` | Which mechanics of the agent loop set its latency, and which techniques cut it |

The study follows the test-selection study (`2026-12-11_test-selection-evidence.md`), which addressed the time the agent spent running tests. On the smoke task of `software-craft`, recorded in `plugins/code-quality/skills/software-craft/evals/evals.json`, the design dispatch took 410 s at `xhigh` and the implementation 119 s at `medium`.

## What the evidence shows

### The time is the output tokens, and spending more does not buy success

On SWE-bench Pro and Terminal-Bench, tools took under a fifth of agent time and decode took 91–98.6% of the model's time (Yuan et al., IISWC 2026; q1 F1). Wall time therefore follows output tokens, thinking included. Tool execution dominates only where tools are slow: human-driven sessions, or suites that run long (q1 F2, F11). The test-selection study addressed the second case.

Longer runs are not better runs. Across eight models on 500 SWE-bench Verified tasks, accuracy saturated above intermediate cost. Tasks every model failed consumed more tokens than tasks every model solved, and about half of the actions in costly runs repeated work on the same file (q1 F4). Failed runs used about four times the tokens and time of resolved ones (q1 F11), and identical repeated actions cluster in failed trajectories (q1 F12).

Single runs cannot measure a saving. Four runs of the same task differ about twofold in tokens on average, and up to thirtyfold (q1 F5). A speed rule therefore needs repeated runs on several tasks before its effect can be told from noise.

### A separate design pays off only where the task exceeds the implementer

The strongest controlled evidence is a planning ablation with four models on SWE-bench Verified (q2 F1):

- the weakest model gained 11.6 points from a persistent plan;
- the two strongest moved by −2.0 and −0.4 points;
- for those two, the plan's effect was a 30–32% cost cut through less redundant verification.

A plan's quality outweighs its presence. Across 21,120 SWE-agent trajectories, a subpar plan did worse than no plan, and phases that did not match the model's own workflow lowered success (q2 F2).

Anthropic's guidance draws the same line:

- An earlier version of the Claude Code best-practices page listed direct implementation for a change whose diff fits in one sentence (q2 F25, from a 2026-02 snapshot).
- The current page sets `medium` effort as "plenty for everyday feature work with a clear scope". It recommends writing a specification first and then building from it "in a fresh session" (q2 F26). I checked both statements against the live page on 2026-12-11.

What helps the implementer is what it cannot reconstruct: the chosen approach and its decisions, the constraints the result must meet, and the acceptance checks (q2 F15, F16, F20, F31). Repository overviews left success unchanged and added about a fifth to cost (q3 F1). On function-level tasks a numbered plan of 85–110 output tokens did as well as narrative or more detailed plans (q2 F4). No source varies plan length on repository-level tasks.

The human gate after the plan is weaker than it looks:

- At Atlassian, engineers approved 82% of agent plans, while 41% of surveyed engineers judged the plans aligned with the issue (q2 F19).
- In a user study, developers skimmed plans and read at most one page (q2 F20).
- In the same study, a structured review raised review time from 8.2 to 18.0 minutes (q2 F20).

A gate pays where the request is ambiguous or the human holds knowledge the agent lacks (q2 F22, F24).

### Supplied context helps only when it is small and correctly selected

Selection decides whether supplied context helps. On 99 tasks, a correctly selected 217-token summary raised Claude Sonnet 4.5's resolution from 26.3% to 34.3%. Summaries the agent retrieved itself lowered it to 22.2%, below no context at all (SWE-ContextBench; q3 F5).

Fewer, focused rules beat many:

- Curated skills raised pass rates by 18–19 points when one to three were given and by 10.1 points with four or more. Comprehensive documentation raised them by 0.7 points, on five tasks (SkillsBench; q3 F4). The size buckets compare different tasks, not a randomised split.
- Claude Opus 4 and Sonnet 4 satisfied about 94% of 100 simultaneous simple instructions and 68–77% of 250 (IFScale; q3 F18).
- Six coding-style instructions cut Claude 3.5 Sonnet's all-instructions success from 0.96 to 0.80 (q3 F19).

Taking context away is not free either:

- Stripping 38.4% of tool-output tokens raised Claude Code's billed cost by 6.8%, because the agent re-fetched what it had lost (q3 F12).
- Masking old observations under prompt caching raised cost by 38–116% through extra steps (q1 F22).

Context given once in the dispatch therefore costs less than context fetched over several turns. The developer agent's card listings are large by these measures. The design listing prints 269 card titles, about 18k tokens, and the implementation listing 594 titles, about 39k tokens, as estimated at four bytes per token (q3 F40).

### Effort buys accuracy up to `high`, little above it, at a steep price in time

Anthropic's own sweep of Claude Opus 5.5 on a 478-problem SWE-bench Pro subset gives these results (q4 F1; I checked the table on the live page on 2026-12-11):

| Effort | Solved | Cost per task |
|--|--|--|
| `low` | 87.4% | $0.11 |
| `medium` | 92.8% | $0.21 |
| `high` | 95.3% | $0.29 |
| `xhigh` | 96.7%, one run | $0.74 |

`xhigh` bought 1.4 points for 2.5 times the cost of `high`. The same page computes a cheaper policy: run at `low` and re-run only the failures at `high`. It solved about 97% for about $0.17 per task, against 95.3% for $0.29 with everything at `high`. The policy needs a failure signal and pays two runs of wall time on each failure (q4 F2).

Other sources bound the gain above `high`:

- In a preregistered paired experiment on 25 hard SWE-bench Verified tasks in Claude Code, Claude Opus 5 resolved 17, 18 and 16 tasks at `low`, `high` and `xhigh`. Every timeout and empty patch occurred at `high` or `xhigh` (q4 F6).
- Above `high` the sign of the gain depends on the benchmark. Claude Fable 5.2 peaks at `xhigh` on FrontierCode 2.0, with 3.8 points over `high` for 2.1 times the cost (q4 F4, F5).
- Opus 5.5 scores best at `medium` on FrontierCode 1.1, because at higher effort it makes out-of-scope changes the grader penalises (q4 F4, F5).
- Across models, raising effort cost 2.5–5.3 times more on tasks every level solved and lost some tasks a lower level had solved (q1 F7).

One practitioner relay puts Opus 5.5's median wait before an answer starts at 31.8 s at `high` and 132 s at `xhigh` (q4 F13). That is weak evidence.

No source measured effort per phase, design against implementation. The nearest evidence is mixed:

- Architect/editor splits helped some model pairs on Aider's benchmarks and lost to the strong model alone in others (q4 F27).
- Anthropic's own example plans at `medium` and raises effort for the long unattended part (q4 F29).

### Prompt wording moves thinking more than its authors intend

Asking a coding agent to develop several approaches, compare them and implement the best one multiplied reasoning tokens 2.4–7.4 times, with no success gain: 96.5% against 95.2% (q4 F7). Wording that asked it to "think deeply" added 1.6–2.2 times, and wording that asked for certainty added 1.3–1.9 times (q4 F7).

Instructions in the opposite direction do not work either. Anthropic reports that instructions to think less do not reliably reduce thinking on current models, and names the effort level as the calibrated control (q4 F23).

At `xhigh` and `max`, current Claude models start self-review rounds and reviewer subagents on their own, and Anthropic reports that one stop-and-report sentence cut session cost by about a third at unchanged quality (q4 F25, vendor figure without n).

Speed cannot be forced either:

- An enforced token cap cut resolution by 20.0 points, and announcing a budget did no better than a placebo sentence (q1 F13).
- Telling a reasoning model to hurry cost up to 30% accuracy on hard tasks (q1 F14).

### The loop: serial requests, cold starts and output length

The largest trace study covers about 12,000 production sessions across 13 harnesses, Claude Code among them (q5 F1):

- 84.5% of requests carried a single tool call;
- batched calls finished in nearly flat time, while serial calls grew linearly.

Parallel calls cut time at equal accuracy:

- parallel code localization cut end-to-end SWE-bench Verified time from 312 s to 223 s at a pass rate within 0.3 points (q5 F5);
- the share of time the parallel phase occupies bounds the gain: a search phase over four times faster cut end-to-end latency by 9.3% (q5 F6).

Anthropic documents what independent operations are allowed to do in parallel. "Independent, read-only operations are usually safe to run in parallel for lower latency." Claude Fable 5.1 "may issue fewer parallel tool calls than earlier models, most noticeably in long agent loops where the next reads are only implied", and the vendor publishes a one-sentence instruction that restores batching (q5 F2, F3; I checked both quotes on the live page).

A sub-agent starts cold. In Claude Code, a non-fork subagent "starts with a fresh, isolated context window". A subagent resumed through `SendMessage` "retain[s] their full conversation history" and can keep reading the prompt cache the original run warmed. The documentation keeps work in the main conversation when "Multiple phases share significant context, such as planning, implementation, and testing" and when "Latency matters" (q5 F16, F17; checked on the live page). Multi-agent architectures scored 2–15% below a single agent on SWE-bench Verified (q5 F19).

Output length is the second lever after the request count. Effort does not reliably shorten replies, and both vendors direct limits in sentences or paragraphs (q5 F8–F10).

Other options trade cost or need control of the inference stack:

- Fast mode raises Opus 5.5's output rate up to 2.5 times at a premium price, with time to first token unchanged (q5 F14).
- Speculative and asynchronous tool execution cut latency by 18–43%, but only with control of the inference stack. The analogue an agent can reach is a long command run in the background while it does independent work (q5 F24, F27–F30).

## Candidate criteria

Each criterion can be checked on a dispatch, a brief, a dispatch prompt or the agent's transcript. The kinds follow the test-selection report:

- **claim**: rests on the findings named;
- **norm**: rests on a published formulation;
- **decision**: rests on the owner's choice;
- **synthesis**: joins two findings in a way no source states;
- **hypothesis**: a claim no test has checked yet, which waits in its skill's list of hypotheses.

The groups continue the letters of the test-selection report, A–F, so an id names one criterion across both reports.

### G. Whether a change is designed first

- **G1.** A change goes straight to the implementation dispatch, with no design dispatch, when all four conditions hold, and the dispatch record names each as met:
  - the request states the goal and the done condition;
  - the change stays inside one module;
  - it alters no interface that other components consume;
  - the operator has no design choice to make.

  *Claim; q2 R1; q2 F1, F25, F26.*
- **G2.** A design dispatch runs only when the dispatch record names a trigger: dependent edits across several files, code the agent has not read in this repository, a contract outside the write zone, or two approaches whose consequences the operator must choose between. *Claim; q2 R2; q2 F7, F22, F24, F25.*
- **G3.** The implementation waits for the operator only when the brief lists a decision the operator owns, or an irreversible or outward-facing step. Otherwise it starts on the brief's recommended options, and the brief reaches the operator together with the result. *Claim with a synthesis; q2 R7; q2 F19, F20, F22. The trade between the operator's control and the wait is the owner's to set.*

### H. What a brief holds

- **H1.** The brief carries only what the implementer cannot reconstruct:
  - the goal and what is out of scope;
  - each open decision with its options and consequences;
  - the constraints the result must meet;
  - the acceptance checks, each naming the command or test that decides it.

  It carries no repository overview, no code beyond a signature sketch, and no prescribed order of the implementer's own working phases. *Claim; q2 R4, R6; q2 F2, F4, F15, F16, F20; q3 F1.*
- **H2.** A brief records the chosen design and the facts that select it. It compares alternatives only for a decision the operator must make. *Claim; q1 R3, q4 R4; q4 F7.*
- **H3.** A brief for a change inside one module stays within about one page, and a longer brief names the decision that needed the room. *Hypothesis: no source measures the optimal length; q2 R5; q2 F4, F20.*

### I. What context a dispatch carries

- **I1.** The skill selects the cards for a dispatch with a script over the task, the brief and the write zone's paths and languages. Each selected card enters the dispatch prompt as its id, title, Thesis and Limits, and the agent runs no card listing of its own. *Claim; q3 R1, R3, R5; q3 F4, F5, F12, F40.*
- **I2.** The selecting script is adopted only after a labelled set of past tasks records its recall of the applicable cards. *Claim; q3 R6; q3 F5, F27.*
- **I3.** A dispatch prompt carries at most a fixed number of cards per step and states how many matched cards it cut. *Hypothesis: no source fixes the number for programming rules, and 20 is the starting value; q3 R2; q3 F18, F19.*
- **I4.** The implementation dispatch receives the cards the confirmed brief names and does not re-list or re-select cards. *Claim; q3 R7; q3 F5, F11.*
- **I5.** The dispatch prompt names the write-zone files and their neighbours by path and carries no repository overview. The agent stops gathering context once each edit location and the cards it applies are named. *Claim; q3 R8, R11; q3 F1, F31.*

### J. Effort and prompt wording

- **J1.** The implementation of a confirmed brief runs at the model's default effort. *Norm, already in the skill; q4 R1; q4 F1; q2 F26.*
- **J2.** No dispatch runs at `max`. *Claim; q4 R2; q4 F4, F5, F13.*
- **J3.** When an implementation fails the project's tests, it is re-dispatched once at `high` instead of raising the first run's effort. The report records both runs' effort, test outcome and output tokens. *Claim; q4 R3; q4 F2; q1 F7.*
- **J4.** A dispatch prompt carries no wording that asks the agent to think deeply, to be certain, to verify exhaustively or to compare several approaches beyond H2. It carries no wording that asks it to think less either: the effort parameter sets thinking. *Claim; q4 R4, R5; q4 F7, F23.*
- **J5.** A dispatch shows the agent no token or time budget and no instruction to hurry, and carries no hard cap below the observed spend. *Claim; q1 R7, q4 R6, q5 R15; q1 F13, F14.*
- **J6.** A dispatch at `xhigh` carries a stop-and-report sentence: the agent stops once its brief or change is written and its checks pass, and starts no review round or reviewer subagent the skill did not request. *Norm, vendor guidance with one unreplicated figure; q4 R7; q4 F25.*

### K. The agent loop

- **K1.** Reads, searches and listings the agent knows it needs go out as parallel tool calls in one message. A batch holds only independent calls, and the agent's prompt carries the vendor's batching instruction. *Norm with a claim; q5 R1–R3; q5 F1–F5.*
- **K2.** The design and the implementation of one change run in one agent context: the implementation resumes the design agent through `SendMessage` instead of starting a second cold agent. *Claim; q5 R7; q5 F16, F17, F19. It meets the vendor's advice to build from a specification in a fresh session (q2 F26), and whether a resumed agent can run at another effort is open; see § Where the sources disagree.*
- **K3.** The whole-suite run, and any other long command whose result the next step does not need, starts in the background while the agent drafts the parts of its report that do not depend on it. *Claim; q5 R6; q5 F24, F27–F30.*
- **K4.** The report and the design dispatch's answer follow a fixed shape with a length stated in sentences or rows per section, and point to `path:line` instead of reproducing code. *Norm; q5 R9; q5 F8–F11.*
- **K5.** The agent repeats no identical tool call and re-reads no file it has not edited since its last read. *Claim; q1 R4, q3 R9, q5 R4; q1 F4, F12.*
- **K6.** After two failed attempts at the same check, the agent writes a new hypothesis about the cause before its next edit, and a short plan for that failing part alone. *Claim; q1 R5, q2 R10; q1 F6, F12; q2 F2.*

### L. How a speed rule is admitted

- **L1.** Each dispatch's report records its model, effort, output tokens, requests, tool calls per request and wall time. A speed rule is admitted only after at least three runs on each of several tasks, scored by the same quality check, show equal quality. *Claim; q1 R2, q4 R10; q1 F5.*
- **L2.** A measure that removes context — a smaller card form, a card cap, output trimming — is judged by billed cost, wall time and success over paired runs, not by token count. *Claim; q1 R10, q3 R12; q1 F22; q3 F12.*

## What the developer agent's definition leaves open

The definition referred to here is the `code-quality:software-developer` agent and the `software-craft` skill.

**Design and confirmation.** Every implementation run has a design dispatch and one confirmation with the user at its end (`SKILL.md`, § Quick rules and § Phase 3). G1–G3 question both.

**Card lists.** The design dispatch lists the design cards itself through `scripts/craft-cards.py --step design`, reads the titles and opens the cards whose titles apply. The implementation dispatch lists each step's cards again (`agents/software-developer.md`, design step 2 and implementation step 4). I1–I4 replace both listings with a selected set in the prompt.

**Two approaches per decision.** The agent designs each significant decision twice: it sketches two approaches that differ in structure, compares them and records the comparison in `### Decisions`. The brief gate rejects a decision without `chosen:` and `alternative:`. The step rests on research with human designers. In coding agents the same instruction multiplied reasoning tokens 2.4–7.4 times without a success gain (q4 F7). H2 and J4 narrow it to the decisions the operator must make.

**Cold dispatches.** Design and implementation are two cold dispatches, so the implementation re-reads the agent prompt, the brief and the cards. K2 addresses this.

**Prompt gaps.** The prompt carries no batching instruction (K1), no stop criterion for gathering context (I5), no length for the report (K4) and no stop-and-report sentence for the `xhigh` design (J6).

## Where the evidence meets the owner's decisions

- **Design at `xhigh`.** The owner keeps `xhigh` for the design dispatch. The evidence prices that choice:
  - on Opus 5.5, `xhigh` bought 1.4 points over `high` for 2.5 times the cost (q4 F1);
  - on Opus 5, `xhigh` gained nothing over `low` on hard tasks (q4 F6);
  - the relayed latency rises about fourfold from `high` to `xhigh` (q4 F13, weak);
  - Claude Code's own default for clear-scope feature work is `medium` (q2 F26).

  No source measured effort per phase, so neither the owner's allocation nor the reverse is tested. A sweep of the design dispatch's effort on the skill's fixtures would measure what `xhigh` buys there.
- **Opus by default, Fable for very important work.** This decision is consistent with the evidence. Fable 5.2 gains above `high` on one benchmark and not on another (q4 F4, F5). The evidence gives no reason to change it.

## Where the sources disagree

- **A fresh agent or a resumed one.** Claude Code's best-practices page builds from a specification in a fresh session for a clean context (q2 F26). Its subagents page keeps phases that share context in one conversation, for latency (q5 F16). Before K2 is adopted, a test has to show which one serves a brief that is complete by H1. The test also has to show whether a resumed agent can change effort between design and implementation. Per-message effort steering exists in the API (q4 F29); I have not checked whether `SendMessage` in Claude Code exposes it.
- **Removing context.** Trimming stale observations saved tokens at equal success in two studies (q1 F20, F21). Under prompt caching it raised billed cost (q1 F22; q3 F12). L2 settles it by billed cost and wall time on the project's own runs.
- **Context files.** In one study, AGENTS.md-style files left success unchanged and added 20–23% to cost (q3 F1). In another, a paired study of Codex, AGENTS.md cut median wall time by 28.6%, with quality unmeasured (q3 F2).
- **Effort above `high`.** It gains on Anthropic's SWE-bench Pro subset (q4 F1) and on FrontierCode 2.0 for Fable (q4 F4). It does not gain on hard SWE-bench Verified tasks for Opus 5 (q4 F6) or on FrontierCode 1.1 for Opus 5.5 (q4 F5).
- **Fable's starting effort.** The Fable 5.2 prompting guide says to start at `high`, which the skill follows. Claude Code's best-practices page states that Fable 5.2 defaults to `medium` in Claude Code (q2 F26).
- **Time budgets.** Anthropic reports that a time budget made Opus 5.5 agent teams finish sooner (q5 F25). A placebo-controlled study found that telling coding agents their budget never helped (q1 F13; q5 F26). J5 follows the controlled study.

## What the fixture measurement showed

Criterion L1 ran on three tasks of the skill's fixture tree, three runs per variant, with blind judge panels scoring correctness, tests and scope; the figures are in `plugins/code-quality/skills/software-craft/evals/evals.json` under `developer_speed`.

- **G1 and the design at `high` lost quality.** The one-dispatch route on the ratelimit task, which met all four G1 conditions, scored a mean correctness of 2.0 of 5 against 4.33 for the agent before the rollout. After a design at `high` the statements task scored 2.33 against 4.33. Both cut wall time three- to sixfold.
- **The design at `xhigh` kept most of the quality.** It scored 4.0 on ratelimit and 3.67 on statements, at 27–43 % less wall time than the agent before the rollout. This is the measured gain the vendor guides ask for before `xhigh`, so the developer keeps a design dispatch at `xhigh` for every change, and G1 and the design at `high` stay out.
- **K1 moved little.** Tool calls per request stayed between 1.00 and 1.30 with the vendor's batching sentence in the prompt.

## Open questions

- No study tests the developer agent's own structure: a design dispatch against none on the same tasks, brief length against implementation quality, a preselected card set against browsing, or effort per phase. Each of G1, H3, I1 and the design-effort question needs its own test on the skill's fixtures.
- No published source gives Opus 5.5's time to first token or per-request overhead (q5).
- Nine sources in q1 and several in q2–q5 were read as abstract only, and some long pages were read only up to the fetch limit. Each note's "Not opened" section and its strength lines name them.
- The hypothesis to register before any criterion enters a prompt: dispatches built with criteria G–L finish the skill's fixtures with fewer output tokens and fewer requests at equal quality. The test runs each fixture at least three times with and without the criteria, then compares wall time, output tokens, requests, tool calls per request, test outcome and the findings an independent review confirms (L1; q1 F5).
