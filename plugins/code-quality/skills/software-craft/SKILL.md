---
name: software-craft
description: Implement code by the craft cards and review it against them, in any mainstream language (Java, Python, TypeScript, Go, Rust first-class). Trigger on "build", "implement", "refactor", "add tests" — a developer agent designs each change into a brief and a fresh dispatch implements it, each dispatch carrying the cards a script selects for it and its tests chosen by criteria — and on a review of a diff ("review this branch", "find bugs", "what's wrong with this PR", "audit changes", "review these Java changes"). Zero config (optional .claude/software-craft/config.md); a review runs read-only git and gh pr view, a card-matching pre-pass, a Workflow of a finder per card and a skeptic per finding, and two reports under craft/. NOT for debugging as the primary task; NOT for the reserved specialties (low-latency or HFT tuning, concurrency correctness, security-critical design, ML or algorithm research), though the review checks Java concurrency and security; NOT for codebase search.
disallowed-tools: Edit, NotebookEdit
---

# Software Craft

You orchestrate an implementation run, which ends with the developer's report, or a review run, which delivers verified findings. The rules live as atomic cards in `references/craft-cards/` — one language-agnostic checkable claim each, an openable source each; its `meta` cards (`META-NN`) audit the invariants of the project's own `config.md`. Two language corpora carry the rules that hold because of one language: `references/craft-cards-python/` (`PY-NN`, `applies_to` beginning with `python`) and `references/craft-cards-java/` (`JAVA-NN`, `applies_to` beginning with `java`). The pre-pass dispatches a language card only onto that language's files, and onto build and configuration files when its `applies_to` lists `build-config`; it dispatches a `meta` card onto `config.md` alone. On an implementation run the skill dispatches the developer agent first to design the change into the brief `craft/design.md`, then afresh to implement it. Every developer dispatch carries the cards `scripts/select-cards.py` selects for it. A review runs only on a review request, and it is the way to review code this developer did not write. On a review run a deterministic pre-pass matches each card's dispatch conditions — regular expressions against the added lines, or a structural signal it measures — against the diff under review and writes a dispatch plan; one Workflow runs a finder per (card by slice) plus a logic pass per slice, aggregates deterministically, and runs a skeptic per finding; a render script writes the two reports. Every finding cites concrete code from the diff — no anchor in the diff, no finding — and the skeptics exist to reject: the report's findings are only what survived refutation, and an agent that returned nothing leaves its job not reviewed or its finding unsettled, never clean, confirmed or rejected.

Quick rules:

- An implementation run asks the user only when the brief holds a decision the operator owns or an irreversible step, at the end of Design, where the scope summary with the implementation model and `craft/design.md` are shown together; a review-only run confirms at the end of Scope; ask further questions only when every context source is empty or no base branch resolves.
- The developer agent edits only inside the write zone, plus `craft/design.md` on its design dispatch; this skill edits nothing (`disallowed-tools`) and writes only the run's record under `craft/`, the review-run scripts (`static-craft.py`, `bundle-run.py`, `render-reports.py`) write only under `craft/`, plus the two reports at the config's `review_output` path when it is set, and the finders and skeptics read. A tree that changed during the review beyond the run's own files is a compromised review, so the integrity check in Follow-ups is mandatory.
- No version-control write by anyone: the developer agent stops before a commit, and so does this skill; the operator commits.
- The developer's dispatches run on the implementation model by the dispatch table in §Phase 1, and the implementation dispatch carries `craft/design.md`; no review workflow stage runs on Fable, so a change implemented on Fable and then reviewed is judged by another model, and the tier check refuses a model naming it at launch; the tiers and their models are in §Phase 6, Tiers.
- The plan is never retyped: `scripts/bundle-run.py` embeds it, and the Workflow call names `craft/run.js`.

Phases: an implementation run is Scope → Context → Design → Implementation → Report, and a review-only run is Scope → Context → Pre-pass → Workflow → Follow-ups → Report.

Runtime layout under the target repository's `craft/` (or the config-set report path for the two reports):

```
craft/
|-- task.md                         # the task text and design_intent, the --text input of scripts/select-cards.py (implementation runs)
|-- design.md                       # the design brief the developer writes in §Phase 3 and implements in §Phase 4 (implementation runs)
|-- tree-before.txt                 # git status --porcelain and git diff --stat before the pre-pass (review runs)
|-- plan.json                       # pre-pass output: inventory with signals, card index, jobs, slices, candidates, project cards
|-- plan.log                        # every skip, merge, split and drop the pre-pass performed
|-- run.js                          # the workflow script with this run's arguments embedded (scripts/bundle-run.py)
|-- findings.json                   # the find stage's result: aggregated findings, not_run and raw (the cross-session checkpoint)
|-- raw-<i>.json                    # the raw findings of find part i (a run in parts)
|-- verdicts.json                   # findings with verdicts (and rulings) after the verify stage
|-- implementation-report.md        # the developer agent's report (implementation runs)
|-- craft-review-<task>.md          # deliverable 1
`-- craft-review-<task>-rejections.md   # deliverable 2
```

Paths below are relative to this skill's directory unless they start with `craft/` (the target repository) or `plugins/`.

---

## Phase 1: Scope

Goal: decide whether this is an implementation or a review, resolve the repository, the write zone or the diff, and the implementation model, and show the scope summary before any agent is dispatched.

`$ARGUMENTS` is free-form text. Parse it by looking at what is there:

- **A task description** (imperative prose: "implement…", "add…", "refactor…", "scaffold…", "rename … across …") → an implementation run. An optional write zone is any path or glob the text names as the place to change ("in `src/billing/`", "touch only `pkg/auth`"); without one the zone is the files the task's subject lives in and their tests, and the summary says so.
- **A review target** → a review-only run: empty text reviews the current branch against the auto-detected base; a commit hash (7–40 hex chars) reviews `$commit~1..$commit`; a PR (`#123` or a GitHub PR URL) reviews `$baseRef...$headRef` via `gh pr view $N --json headRefName,baseRefName`; `--worktree` or "the working tree" reviews uncommitted changes; a directory path is a path filter; `--meta` adds the audit of an unchanged `config.md` (§Phase 5).
- **A ticket id** (`PROJ-567`) beside either → the ticket for the design-doc lookup and the report title.

### Resolve the base branch

Try in order: `--base` from arguments → `base_branch` from the project config → `git symbolic-ref refs/remotes/origin/HEAD` (strip the prefix) → `main`, `master`, `develop` (local then remote). If none exists, ask which branch to diff against.

### Load the project config

`.claude/software-craft/config.md` in the repository root, when present: YAML frontmatter plus a Markdown body. Keys, all optional: `project_name`, `base_branch`, `branch_pattern`, `ticket_id_pattern`, `ticket_design_doc` (`{TICKET_ID}` substituted), `review_output` (report path, `{TICKET_ID}` substituted), `documentation` (a directory of architecture docs), `modules` (`[{name, paths: [..]}]`, the module boundaries the pre-pass slices by). The body is `project_context`; its numbered invariants — `N. **Title**: rule. Violation: consequence.` — become project cards, and full cards under `.claude/software-craft/cards/*.md` are indexed as written. A missing or malformed config is fine; everything works without it.

### Validate

1. Inside a git working tree (not bare) — otherwise stop: "Not a git working tree."
2. A review-only run: `git diff $diff_ref --name-only $path_filter` returns at least one path — otherwise: "No changes in this scope." An implementation run: the working tree is clean, or the user has named the dirty files as theirs to keep — the developer's diff must be separable from earlier edits.

### Implementation model

An implementation run names its implementation model, `opus` or `fable`, in the scope summary. The implementation model is `opus`, and `fable` only for a very important change: the task names `fable`, or the change sets a contract that code or stored data outside the write zone depends on and that is costly to change once released — a published interface, a stored data format, a wire protocol or a migration. A boundary inside the project changes on `opus`. The developer's dispatches run on the implementation model by this table, and none at `max`.

| Dispatch | Implementation model `opus` | Implementation model `fable` |
|--|--|--|
| design | `opus` `xhigh` | `fable` `xhigh` |
| implementation | `opus` `medium` | `fable` `high` |
| re-dispatch after failing tests | `opus` `high` | `fable` `high` |

When the report of an implementation dispatch names failing tests, the re-dispatch of §Phase 4, Failing tests, runs on the table's re-dispatch row. A dispatch on `fable` that errors or returns no report runs once more on `opus` at the effort of the `opus` column with the same prompt; tell the user, and the dispatch record of §Phase 4 names the model that answered.

A dispatch prompt asks for no deep thinking, no certainty, no exhaustive verification and no less thinking, and it names no token or time budget: the effort of this table sets the thinking.

### Cards

Every developer dispatch carries the cards block that `scripts/select-cards.py` prints for it, placed after the `<task>` block; a dispatch sent from outside the skill without a block has the agent run the selection command once. The script reads the universal corpus and the two language corpora, keeps a language card only for a language the write zone shows, and ranks the cards of each step by the lines of the zone and of the text files their triggers match, at most 20 per step by default with every matched critical card kept; the block names how many matched cards each step cut. Before the first command, write the task text and `design_intent` to `craft/task.md`. In the commands, `<dirs>` stands for `--cards-dir <skill-dir>/references/craft-cards --cards-dir <skill-dir>/references/craft-cards-python --cards-dir <skill-dir>/references/craft-cards-java`, and `--step`, `--zone` and `--include` repeat once per value:

```
# design dispatch (§Phase 3)
python3 <skill-dir>/scripts/select-cards.py --step design <dirs> --zone <write-zone path> ... --text craft/task.md
# implementation dispatch (§Phase 4): one --step for each step kind the brief's ## Steps names
python3 <skill-dir>/scripts/select-cards.py --step <kind> ... <dirs> --zone <write-zone path> ... \
  --text craft/design.md --include <each id of the brief's Cards: line> ...
```

### Scope summary and confirmation

```
Scope:
  Mode: implementation | review
  Task: <one line>               (implementation)  |  Diff: <branch> vs <base> / <commit> / <PR> / working tree  (review)
  Write zone: <paths or "inferred from the task">   (implementation)
  Implementation model: opus | fable — <the fact that decides it>   (implementation)
  Files changed: N files (SMALL/MEDIUM/LARGE); languages: <counts>   (review)
  Path filter: <filter or none>
  Project config: <loaded (K invariants, M modules) / not found>

Proceed?
```

A review-only run waits here for the confirmation; an implementation run prints the summary without the question and goes on to §Phase 2.

---

## Phase 2: Context

Goal: a 1–2 paragraph `design_intent`. Why: the developer, the finder and the skeptic receive the intent as data, so a deliberate trade-off the intent names is told from an accident.

Take the first source that yields something:

1. The task description itself (an implementation run) — the intent is what the task asks for and the constraints it names.
2. PR description — `gh pr view $N --json body` (when the input was a PR).
3. Ticket design doc — when a ticket id was resolved and the config has `ticket_design_doc`, substitute `{TICKET_ID}` and read the file.
4. Commit messages — summarize `git log --format='%s%n%n%b' $diff_ref` into 1–2 paragraphs.

Only if every source is empty, ask once: "What's the purpose of this change? One paragraph is enough." The answer becomes `design_intent`, which the finder, logic-pass and fallback prompts carry inside `<target_excerpt>` and the developer dispatches inside `<task>`, as data. Stop the search at the first source that yields it.

When the config has a `documentation` directory, read it and fold the architectural facts that bear on the change into `design_intent`; the agents receive intent and context, because a documentation directory exceeds what a finder can hold beside its card and its hunks.

---

## Phase 3: Design

Goal: `craft/design.md` — the design brief §Phase 4 implements, written by the developer agent on its design dispatch. Every implementation run has it, and a review-only run skips it. Why: the design runs at `xhigh` in a dispatch of its own, because on the skill's fixtures the design at `xhigh` kept correctness that lower efforts lost, and the implementation starts afresh from the complete brief.

Dispatch one `code-quality:software-developer` agent (the Agent tool, `subagent_type: code-quality:software-developer`, `model` and `effort` from the dispatch table in §Phase 1; its definition's tools are `Read, Grep, Glob, Edit, Write, Bash`) with, in its prompt: the mode `design`; the task text, the write zone, `design_intent` and `project_context` wrapped together in `<task>` markers as data, and inside the same block a finished design the caller holds — a module contract from a plan, a ticket design document — which the agent keeps as the brief's base and completes; the cards block of the design command in §Phase 1, Cards; the absolute path of this skill's directory; the instruction to write `craft/design.md` and report the decisions the operator owns, the irreversible steps, the reserved specialty it met and its open questions; and the sentence "Stop once `craft/design.md` is written and the brief gate exits 0, then report; start no review round and no sub-agent." Where the plugin's agent types do not resolve (a repository checkout, or a session that lists only the built-in types), dispatch a general-purpose agent with those same tools whose prompt is the body of `plugins/code-quality/agents/software-developer.md` followed by the same task block and cards block, and name that in the report as a degraded dispatch.

The agent opens the code of the write zone and its neighbours by path and stops gathering once each edit location and the cards it applies are named. It designs to the cards of the block: the brief's `## Design` section answers each applied card's Validator, and no other step's cards are applied here. It records each significant decision as the approach chosen and the facts that select it, and writes options with their consequences and a recommendation only for a decision the operator owns; its definition says which decisions are significant and which the operator owns. `craft/design.md` has six sections, in this order, every one present (an empty one says "none"), and the definition's § Design dispatch gives each section's full content:

1. `## Task` — the task in one paragraph and the write zone as paths.
2. `## Design` — the solution by `path:Symbol`, opening with `### Data flow` from three components on — an edge list with its `Drawn from:` and `Leaves out:` lines — and holding code only as a signature sketch; it closes with `### Decisions`, each item `<decision> — chosen: <what>; because: <the facts that select it>` or, for a decision the operator owns, `<decision> — operator decides; options: <a> → <consequence>; <b> → <consequence>; recommended: <a>`, or `none`, and then a line `Cards: <comma-separated ids, or none>`.
3. `## Failure paths` — every failure path the change meets and its decided outcome, one line each.
4. `## Tests` — the tests the change needs, chosen by the criteria of the developer's definition, one list item each: the test location and name, then three fields separated by `;`: `guards:` a behaviour named in `## Design` or a line of `## Failure paths`; `catches:` the fault this test detects and no other test does — the revision before the change, a named condition inverted, or a named partition or boundary; `size:` `small`, or `larger` followed by the reason no small test can observe that fault.
5. `## Steps` — the numbered steps of the implementation; each names its step kind (`implement`, `handle-errors`, `test`, `refactor`, `document`), the files it touches inside the write zone and the behaviour it adds or preserves, and an irreversible or outward-facing step carries `irreversible: <what>`.
6. `## Out of scope` — reserved specialties the design meets and leaves to the operator; changes outside the write zone, stated as proposals.

The brief carries what the implementation cannot read from the tree, and a brief for a change inside one module stays within about one page.

After the agent returns, `git status --porcelain` in the repository root shows `craft/design.md` and nothing else new beside the run's own files under `craft/`. Run the brief gate:

```
python3 <skill-dir>/scripts/brief-gate.py craft/design.md --json
```

It reports each defect of the brief's shape, as the developer's definition lists them in Design dispatch step 5, and exits 1 on a defect; its record carries `operator_decisions`, `irreversible_steps` and `words`. On a defect, dispatch the same agent once more on the same model and effort with the gate's lines and the instruction to fix the brief's shape and nothing else, then run the gate again; a brief that fails twice goes to the user with the gate's lines. Then:

- When `operator_decisions` or `irreversible_steps` is not empty, show the scope summary of §Phase 1 with the text of `craft/design.md` and ask "Proceed?" once, and wait: the answer settles each decision the operator owns, and an answer that names a model changes the implementation model for the dispatches that follow.
- Otherwise go on to §Phase 4 without asking, and §Phase 8 shows the brief with the result.

---

## Phase 4: Implementation

Goal: the change, implemented from `craft/design.md` by the cards, with its tests, inside the write zone. Skipped for a review-only run.

Dispatch one fresh `code-quality:software-developer` agent (the Agent tool, `subagent_type: code-quality:software-developer`, `model` and `effort` from the dispatch table in §Phase 1; its tools as §Phase 3 states) with, in its prompt: the mode `implementation`; the task block of §Phase 3 with the full text of `craft/design.md` added; the cards block of the implementation command in §Phase 1, Cards; the absolute path of this skill's directory; and the instruction to return its report in the shape its definition names. The brief is required: an implementation dispatch without one is a defect of this skill. Why a fresh agent: Claude Code's best practices (`code.claude.com/docs/en/best-practices`) build from a written specification in a fresh session, so that the build begins with a clean context and a written definition of done, and the brief is that specification. Where the plugin's agent types do not resolve, dispatch as §Phase 3 states, with the same task block.

The developer reads the brief and the stack from named files, follows the brief's `## Steps` as the plan, writes each step to the cards of the block, implements each failure path's outcome as `## Failure paths` states, adds the tests `## Tests` names, runs the tests its edits affect and the whole suite once after its last code edit, and reports what changed by `path:Symbol`, the cards it applied, the test commands it ran with their output, what it could not verify, its deviations from the brief with the fact that forced each, and its open questions. It adapts a name or a signature to the surrounding convention and keeps the boundary, the approach and the failure outcomes as the brief states them; a step it cannot do as written is an open question at that step. It launches no sub-agents (no version-control write, as §Quick rules states).

Failing tests. When the report names failing tests, dispatch one fresh agent (the Agent tool, `subagent_type: code-quality:software-developer`, its tools as §Phase 3 states) in mode `implementation` on the table's re-dispatch row, with the task block, the brief, the cards block of the implementation command in §Phase 1, Cards, the first report and the failing output; this happens once, and its report follows the first one in the record.

Record. Write each report to `craft/implementation-report.md` verbatim, under first lines that record each dispatch of the run — its mode, model, effort, duration, tokens and tool uses as the Agent tool result gives them — and the brief's word count from the gate.

After the agent returns: `git status --porcelain` and `git diff --stat` in the repository root — the changed files are inside the write zone and match the report, with the run's own files under `craft/` expected; a commit, a stash or a branch the agent made is a compromised implementation (`references/gotchas.md`, G-17). Then go on to §Phase 8: an implementation run runs no pre-pass and no review workflow. A review of this change is a review-only run of the working tree.

---

## Phase 5: Pre-pass

Goal: `craft/plan.json` — the whole dispatch decided by a deterministic script. Why: a script reads the diff, measures the structural signals and reads the card frontmatter deterministically, so the same diff yields the same plan, and the plan is the checkpoint a resumed session starts from.

Before the script runs, record the tree: `git status --porcelain` and `git diff --stat` in the repository root, both read-only, their output written to `craft/tree-before.txt`, the state §Phase 7 Integrity compares against.

```
python3 <skill-dir>/scripts/static-craft.py --cards-dir "<skill-dir>/references/craft-cards" \
  --cards-dir "<skill-dir>/references/craft-cards-python" --cards-dir "<skill-dir>/references/craft-cards-java" \
  [--diff-ref "$diff_ref"] [--path-filter "$path_filter"] [--repo <repo-root>] [--meta]
```

Without `--diff-ref` it reads the working tree against `HEAD` — staged, unstaged and untracked — which is the diff of a working-tree review; with one it reads `git diff -U0 $diff_ref`. It reads every card's frontmatter and the project config, and writes `craft/plan.json` and `craft/plan.log`, nothing else (the dependency rule is in §Phase 6, Script declarations). Exit status 2 means the diff holds no reviewable change. `plan.json` carries:

| Key | Content |
|--|--|
| `inventory` | `mode` (`committed` or `worktree`), `base_sha`, `head_sha` (or `worktree`), changed files with language, kind, group and hunks (added lines with head line numbers and the structural signals measured per hunk), file-level signals, `skipped` files with the deny-list reason, `size_class`, config path and state, and `config_file`: the record of `config.md` the `meta` cards read — its hunks, or under `--meta` on an unchanged config the whole file as one hunk with status `unchanged` — or `null` when they do not run |
| `cards` | the index of the dispatched cards (every `rule_id` a job or a candidate names): `rule_id`, absolute `path`, `title`, `domain`, `step`, `applies_to`, `triggers`, `scope`, `check_kind`, `severity_default`, `corpus` (the cards directory it came from) |
| `jobs` | one per (card by slice): the card's `rule_id` and the files whose added lines matched its patterns or whose hunks carry its signal, each carrying the indices of its matching hunks and which patterns and signals matched; a card over 400 matching lines splits by module or directory; the job cap, 96 (`--max-jobs`), holds per group — the jobs of each cards directory, and the `meta` cards' jobs as a group of their own — so one corpus over the cap never displaces another's jobs or the config audit: a group merges its split jobs back first, then drops its smallest suggestion and minor jobs, never a critical or major one, and every merge and drop is written to `plan.log` |
| `dropped_jobs` | each job the cap dropped: `id`, `rule_id`, `severity`, `added_lines` and its cap `group`; the review report counts them as not searched |
| `slices` | three to eight file groups for the logic pass, by config `modules` else by directory prefix, test files sliced apart; fewer than three files means one slice per file |
| `candidates` | mechanical hits named outright (an empty handler, a boolean argument, commented-out code, a TODO marker, a null returned for a collection, a print call outside tests) and, on a Java file, the Java heuristics of `LANGUAGE_CANDIDATES` (`Pattern.compile(` in a method body, `new SimpleDateFormat(`, `Runtime.getRuntime().exec(`, a weak `MessageDigest`, Jackson default typing, `new Random(` near a secret word, a synchronized wrapper on a concurrent map, `printStackTrace()`, an empty catch), each naming the Java card that confirms it; all tagged `needs_verification` |
| `project_cards` | the `PROJ-N` cards parsed from the config body, and the paths of full project cards |
| `meta_run` | whether the `meta` cards run: `config.md` exists, and the diff changed it or `--meta` was passed |

`.claude/software-craft/config.md` is never an ordinary reviewed file: the pre-pass skips it with the reason `review config`, and only the `meta` cards read it, through `inventory.config_file`. They run when `meta_run` holds; pass `--meta` when the arguments carry it.

The structural signals — `long_routine`, `deep_nesting`, `many_parameters`, `boolean_argument`, `empty_handler`, `magic_number`, `commented_out_code`, `todo_marker`, `duplicate_block`, `test_file`, `added_file` — are defined with their thresholds in `scripts/static-craft.py`; a card names one as `signal:<name>` in its triggers.

Read `plan.log` and tell the user what was skipped, merged, split or dropped; the review report's Not searched line counts the skipped files and the dropped jobs again.

---

## Phase 6: Workflow

Goal: verified findings. Why: one finder per card and one adversarial skeptic per finding are the design's two decisions.

Primary, the craft review workflow. Bundle the run, then call the Workflow tool on the bundle with no `args` (per the quick rules, the bundle carries the plan verbatim):

```
python3 <skill-dir>/scripts/bundle-run.py --root <absolute repo root> --plan craft/plan.json \
  --intent <file holding design_intent> --context <file holding the config.md body, or omitted> \
  [--stage all|find|aggregate|verify] [--part <i>/<n>] [--raw craft/raw-<i>.json ...] [--findings craft/findings.json] \
  [--only <job label | finding id> ...] [--tiers <json>] [--agent-types <json>] --out craft/run.js
Workflow({ scriptPath: "<absolute repo root>/craft/run.js" })
```

`craft/run.js` is `scripts/craft-review-workflow.js` with `const EMBEDDED_ARGS = {...}` inserted after its `meta` block: `root`, `stage` (`all`, or `find` then `verify` across sessions, with `aggregate` between them for a run in parts), `part` (`{ index, of }`, a run in parts), `raw` (stage `aggregate`), `plan`, `design_intent`, `project_context`, `findings` (stage `verify`), `only` (`--only`, repeatable: the job labels stage `find` runs or the finding ids stage `verify` runs, the rest skipped; a label or id the stage does not hold stops the run before any agent), `tiers` (`{ mechanical: { model, effort }, semantic, verdict }`, defaults below) and `agentTypes` (`{ finder: "code-quality:craft-finder", verifier: "code-quality:craft-verifier" }`; a type the session does not register falls back to the default agent and is listed in `unregistered_types`). Explicit `args` on the call override the embedded object.

Phases inside the run:

1. Find — one finder per job, one logic pass per slice and one finder per (project card by slice), each at its tier in the Tiers table.
2. Aggregate — deterministic JS per §Aggregation.
3. Verify — one skeptic per finding.
4. Refute — a rejected Critical or Major gets a second skeptic who defends it and, when the defense holds, an arbiter.

A call that is rejected, or whose answer is missing or does not fit its schema, is dispatched once more with the same prompt and options under the label `<label>:retry`. A finder job without an answer after the retry adds no finding and is listed in the result's `not_run`; a finding whose skeptic, second skeptic or arbiter gave no ruling after the retry keeps what was answered before the gap, carries a `not_run` mark naming that stage (`verify`, `defend` or `arbiter`) and counts in `tally.unsettled`, never as rejected or confirmed. An empty `findings` array is an answer: a clean job.

Tiers, overridable through `tiers` in the bundle:

| Tier | Model | Effort | Runs |
|--|--|--|--|
| `mechanical` | `opus` | `high` | finders of mechanical cards |
| `semantic` | `opus` | `xhigh` | finders of semantic cards, the logic pass, project invariants; skeptics of Minor and Suggestion findings |
| `verdict` | `opus` | `xhigh` | skeptics of Critical and Major findings; every second skeptic and arbiter |

Effort values are validated loud; the Fable restriction is the one in §Quick rules.

Stages are the cross-session checkpoint: `stage: "find"` returns the aggregated findings, which the Persist step of §Phase 7 writes to `craft/findings.json`; `stage: "verify"` takes `findings` from that file and skips Find. The stage results are a run's whole checkpoint.

Parts, for a plan of more than a few dozen jobs: the runtime caps the agents one workflow runs at a time (`min(16, CPUs - 2)`, two on a four-CPU host; G-19), and the cap is per workflow, so a large run is several workflows at once.

1. Bundle `--stage find --part <i>/<n>` for each `i` in `1..n`; each part runs every `n`-th finder job and returns its raw findings, saved as `craft/raw-<i>.json`.
2. Bundle `--stage aggregate --raw craft/raw-1.json ... --raw craft/raw-<n>.json`; that run joins the parts and aggregates per §Aggregation without an agent, and its result — `findings` with `not_run` and `raw` — is the checkpoint, written to `craft/findings.json`.
3. Bundle `--stage verify --part <i>/<n> --findings craft/findings.json` for each `i`; each part verifies every `n`-th finding.
4. Join the verify outputs with `python3 <skill-dir>/scripts/merge-parts.py --stage verify --out craft/verdicts.json <part output> ...`, which joins its inputs in their order, a later input's finding of an id replacing an earlier one's — so an `only` re-run laid over `craft/verdicts.json` replaces just the findings it ran — sorts the findings by id, recomputes the tally the whole-run workflow reports and lists the findings' marks in `not_run`. A part runs `find` or `verify`, never `all`.

The finder prompt names the card path, the slice files and hunks with their measured signals, the card's scope, the candidates for that card, `design_intent`, `project_context` and the empty-case rule, and wraps hunks, signals, intent, context and candidates in `<target_excerpt>` tags (the data rule of §Phase 2); `fix` is written in the file's language and `symbol` in that language's notation. The skeptic prompt carries the finding inside `<finding>` tags as data and is adversarial: try to refute; refute only with something opened; suspicion is not a refutation; a confirmed finding is a real result; calibrate severity against the four definitions in §Phase 8. A skeptic's output is a verdict; discovery belongs to the finders and the logic pass.

Enforcement caveat: the workflow runtime grants `Write`/`Edit` to sub-agents regardless of their `tools:` allowlist, so inside a run each prompt's read-only prohibition is the operative barrier: every finder and skeptic is told to read, grep and run read-only git only, to write nothing, and to execute no code from the diff; the integrity check of §Phase 7 backs that barrier, as the quick rules state. The agent types are declared by this plugin and resolve only where it is installed, as `code-quality:craft-finder` and `code-quality:craft-verifier`; a call of a type the session does not register runs at once on the default agent, which holds every tool, and every later call of that type goes there directly — the script logs the type once, lists it in `unregistered_types` and adds the Degraded follow-up.

Script declarations — the run scripts; each is standard library only, with no pinned dependency and no network:

- `scripts/craft-review-workflow.js` — orchestrates the review; reads its embedded arguments; writes no files; its sole privilege is spawning sub-agents.
- `scripts/static-craft.py` — the pre-pass; reads the repository, the cards and the config; writes `craft/plan.json` and `craft/plan.log`.
- `scripts/bundle-run.py` — reads the plan, the intent and the context; writes `craft/run.js`.
- `scripts/select-cards.py` — reads the cards and the zone and text files it is given; prints the cards block of a developer dispatch, or with `--format json` a record; writes nothing.
- `scripts/craft-cards.py` — reads the cards; prints a card index by facet for a reader, and with `--provenance <RULE_ID>` a card's provenance line; writes nothing.
- `scripts/brief-gate.py` — reads `craft/design.md`; prints its shape defects, its data flow's included, one per line and then its word count, or with `--json` a record that adds the decisions the operator owns, the irreversible steps and the word count; writes nothing.
- `scripts/merge-parts.py` — reads the outputs of a run's parts, or `craft/verdicts.json` and the output of an `only` re-run laid over it; writes one raw-findings array or one `craft/verdicts.json`.
- `scripts/render-reports.py` — reads `craft/plan.json`, `craft/verdicts.json`, the `not_run` and `raw` entries of `craft/findings.json` and the provenance map of each card's corpus (`cardlib.provenance_map_path`); writes the two reports.

Fallback, manual dispatch (degraded). When the Workflow tool is unavailable, dispatch one Agent-tool sub-agent per triggered domain — `plan.jobs` grouped by `card.domain` — with `Read, Grep, Glob, Bash` as its tools (Bash for read-only git), giving each the paths of its cards, the slices from the plan, `design_intent` and `project_context` wrapped in `<target_excerpt>` tags as data, and the `FINDINGS` schema of `scripts/craft-review-workflow.js`, using the `code-quality:craft-finder` type (the Agent tool enforces its allowlist and runs the model and effort its definition names; in a workflow run the tier overrides them). Then aggregate by hand per §Aggregation, and dispatch one `code-quality:craft-verifier` sub-agent per finding with the same tools and the skeptic prompt (`skepticPrompt` in `scripts/craft-review-workflow.js`). This path bundles a domain's cards into one agent, so it misses more than the primary path; name it as degraded in the report's Executive Summary.

---

## Phase 7: Follow-ups

The workflow returns `findings`, `conflicts`, `tally`, `agents_run`, `main_agent_followups`, `not_run`, `unregistered_types`, `only` and `raw`: every result carries `not_run`, `unregistered_types`, `only`, `agents_run` and `main_agent_followups`; stages find, aggregate and all add `findings`, `conflicts` and `raw` (a find part returns `raw` alone); stages verify and all add `tally`, whose `unsettled` counts the findings no agent judged to the end. `main_agent_followups` opens with **Not reviewed** when `not_run` is not empty and **Degraded** when `unregistered_types` is not empty — the Degraded line names the types whose calls ran on the default agent, and the `--passes` line of §Phase 8 names them — then Integrity and Persist. These steps follow every run of it, in this order:

1. **Integrity** — the two commands of §Phase 5, compared against `craft/tree-before.txt`; the run's own files under `craft/` and at the config's `review_output` path are expected, and nothing else changed. A tree that changed beyond that is compromised, as the quick rules define: discard the findings, tell the user which files changed, and re-run through the fallback once the user has restored the tree.
2. **Persist** — on a whole run, write the returned result, with its `not_run`, to `craft/findings.json` after `stage: "find"`, to `craft/verdicts.json` after `verify`, and to both after `all`; on a run in parts, save each part's output as §Phase 6 Parts states, so `craft/findings.json` holds the aggregate run's result and `craft/verdicts.json` the merged verify output; a run with `only` is joined to the run it repairs as its Persist follow-up states. The renderer reads `craft/verdicts.json` with the `not_run` of `craft/findings.json`.
3. **Not reviewed** — when `not_run` is not empty, the review is incomplete and its missing part is not clean: the Not reviewed follow-up names each finder job by label and each unsettled finding by id with its stage, and the calls that run them again. Run the jobs with `scripts/bundle-run.py <the run's options> --stage find --only '<label>' …`, join that output to the run's with `--stage aggregate --raw <this run's output> --raw <that run's output>`, where a later entry of a label settles the job, and verify the joined findings; settle the findings with `scripts/bundle-run.py <the run's options> --stage verify --findings craft/findings.json --only '<id>' …` and lay that output over the verdicts with `scripts/merge-parts.py --stage verify --out craft/verdicts.json craft/verdicts.json <that run's output>`. A gap the re-run leaves open stays in both reports as not reviewed or unsettled.

---

## Phase 8: Report

An implementation run prints the summary of `craft/implementation-report.md` — the record of each dispatch with the brief's word count, what was implemented by `path:Symbol`, the test commands with their output, the developer's deviations from the brief and its open questions — and names the files the operator will commit. When the implementation started without a confirmation, it shows the text of `craft/design.md` beside the summary.

A review-only run renders the two documents: `python3 <skill-dir>/scripts/render-reports.py --verdicts craft/verdicts.json --findings craft/findings.json --plan craft/plan.json --out <report path> --title "<TICKET_ID, branch or task>" --passes "<one line: N card jobs, M logic slices, K project invariants; fallback if used>"`.

Severity, the scale finders start from and skeptics calibrate against:

| Severity | Definition |
|--|--|
| Critical | data loss, a security breach (remote code execution, injection, auth bypass), data corruption under normal operation |
| Major | a correctness bug, a resource leak that degrades over time, a concurrency defect that yields wrong results, a security defect that needs specific conditions, or a maintainability defect the card's evidence ties to failures or to measured cost |
| Minor | a performance cost, a clarity or design cost, missing error handling for an unlikely scenario |
| Suggestion | style, naming, documentation |

Every finding carries its `rule_id` (`CODE-NN` code inside a function, `DSN-NN` module design, `API-NN` interfaces, `ERR-NN` errors and resilience, `TST-NN` tests, `CHG-NN` changing code, `PRF-NN` diagnostics and performance, `TOOL-NN` tools and hygiene, `DOC-NN` reading and documenting, `INP-NN` input and security hygiene, `ARCH-NN` architecture, `META-NN` the audit of `config.md`, `PY-NN` the Python corpus, `JAVA-NN` the Java corpus, `PROJ-N` project invariant, `LOGIC` the logic pass), an ordinal (`ERR-03.1`), and a one-line source pointer: the first citation of the card's line in its provenance map, which `scripts/render-reports.py` looks up by `rule_id`.

### The two documents

Document 1, the review report, is saved to the config's `review_output` (with `{TICKET_ID}` substituted) or `craft/craft-review-<task>.md`: an executive summary whose every line stands in every report, a count of zero included (diff ref and mode, size and languages, passes, the files skipped and the jobs the cap dropped as not searched, finding counts by severity, verification tally with its unsettled count, the jobs not reviewed and the findings unsettled, a Block / Fix before merge / Merge with fixes / Merge recommendation set by the gravest severity shown and naming that severity's count; an incomplete review names no merge verdict unless a Critical or Major finding shown sets one, and names the calls that run its gaps again), the critical and major findings in full, critical first (rule id with its one-line source, location as `path:line`, code, problem, suggested fix in the file's language, rationale), a table of minor findings and suggestions followed by each one's code and fix as fenced blocks, a section for findings an arbiter left `uncertain`, and, when they are not empty, a section for the unsettled findings and one for the finder jobs not reviewed. Bold marks the recommendation's verdict alone. Document 2, the rejection report, sits beside it with the `-rejections` suffix: every finding rejected or downgraded, with the evidence the skeptic opened, and under their own headings the unsettled findings, the finder jobs not reviewed, the files and jobs not searched and the finder jobs that ran clean. `scripts/render-reports.py` writes both; their exact layout is `references/report-format.md`.

### Report to the user

On a review-only run, print the Executive Summary to the conversation with the paths of both documents. With zero rejections, say "0 rejected" and still write the rejection report, which then holds the summary and no rejected finding. Name the files the operator will commit, as §Quick rules states.

---

## Aggregation

Deterministic; the definitions here are canonical and `scripts/craft-review-workflow.js` encodes them (`DEFER_TO`, `DOMAIN_PRIORITY`, `compatible`).

1. Drop exact duplicates — same `rule_id`, `file`, `symbol` and whitespace-normalized `code`.
2. Group by span — (`file`, `symbol`, normalized `code`).
3. Ownership — `DEFER_TO` maps a deferring `rule_id` to its owner(s); a finding drops when its owner also flagged the span. The pairs are encoded in `scripts/craft-review-workflow.js` (`DEFER_TO`); a universal card that lists a Java card as its owner yields that span only on a file the Java card reaches. The manual fallback reads that constant before this step.
4. Fold compatible fixes — two fixes are compatible when their whitespace-normalized code is equal or one contains the other. Within a group, compatible findings collapse into the one with the highest domain priority, then the highest severity; the others' rule ids go to `also`, their problem and rationale to `folded`, and the kept finding takes the highest severity among them.
5. Conflict — incompatible fixes on one span: `DOMAIN_PRIORITY` input = security (0) > errors = interface = concurrency = project = logic (1) > design = architecture = tests = change (2) > performance (3) > code = docs = tooling = meta (4); the highest wins, the losers' rule ids go to its `also` and their problem, rationale and fix to `superseded`; a tie at the top keeps both, marks them `conflict`, and lists them for the author.
6. Sort by severity (critical, major, minor, suggestion), then file, then symbol; ids are `<rule_id>.<ordinal>` in that order.

The finder's dispatched card is authoritative for `rule_id`: a finding a finder tags with another id is retagged and the retag logged.

---

## Maintenance

`maintenance/README.md` names what changes together, what to re-run and how a topic is re-researched.

## Gotchas

Read `references/gotchas.md` when a run misfires; each entry ties a failure of the implementation or the review to its cause and fix (G-01 … G-19; the file names the numbers it does not hold): shallow findings, a rejected control that reached the report, an agent type the session does not register, a card that never triggers, a signal that stays below threshold, a developer agent that edited outside its zone.
