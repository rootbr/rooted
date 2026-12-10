# The handover layer of a long run

Each rule stands under its id, and a rule that rests on another names it by that id. In a command, `<skill-dir>` is this skill's directory and `<run-dir>` the run's directory.

## The run directory and who writes it

- **L-01.** Keep a long run's state in one directory inside the repository, under the work it belongs to: `HANDOVER.md`, `queue.json`, `events.jsonl`, `journals/`, `outputs/` and the git-ignored marker directory `_status/` of M-01, whose counts the checkpoint writes into the handover's state block.
- **L-04.** One writer per part of a run's state: `queue.py` sets units' states, run ids and the cap; the checkpoint sets agent counts, journal fields and the state block; both rewrite `queue.json` under one lock; the orchestrator writes the handover's prose; the event log only grows.

```
<run-dir>/
+-- HANDOVER.md     the orchestrator writes the prose; the checkpoint writes the state block
+-- queue.json      scripts/queue.py and the checkpoint write it; the orchestrator reads it
+-- events.jsonl    the checkpoint appends; the orchestrator appends a decision as one line
+-- journals/       the checkpoint's snapshots of the workflow journals of running and cut units
+-- outputs/        one product file per unit, written by the run
+-- _status/        the markers of M-01, outside version control
```

## The handover file

- **L-02.** Write the handover file as the present design in five sections, Commission, State, Next action, Runbook and Open questions for the operator, every sentence true of the run as it stands; put chronology, such as pauses, resumptions and dates, in the event log.
- **L-03.** Enter a decision the user took into the handover file as the rule it produced, such as `the cap is two`, in the section it governs, and append the decision itself to the event log as one line.

## Starting a run and its queue

- **L-05.** Before a run's first launch, create its queue with the cap and the units, run the first checkpoint, which makes the handover file from the template, write the Commission, Next action and Runbook sections, and checkpoint again with a commit.
- **L-06.** Keep each unit in `queue.json` as pending, running, cut, failed or done; launch exactly what `queue.py next` prints, the first pending units whose units waited for are done, as many as the cap leaves free beside the running ones; the user sets the cap, and a cap of 0 pauses the run.
- **L-07.** Mark a unit failed when its input or its product is wrong, otherwise cut when its run ended with agents unfinished, by a limit, a stop or a session end; continue a cut unit, and leave a failed one for the user.
- **L-17.** When a unit consumes the product of another, queue it with `queue.py add <id> --after <id>`, so `queue.json` keeps the dependency as an edge, and read which unit waits for which from the figure the checkpoint draws in the state block. The figure holds one edge per line, `<unit> [state] --> <unit that waits> [state]`; `queue.py` refuses an edge to a unit not yet queued, and a hand-edited queue whose edges name a missing unit or close a cycle gets those defects in place of the figure.

```bash
python3 <skill-dir>/scripts/queue.py <run-dir>/queue.json init --cap 2
python3 <skill-dir>/scripts/queue.py <run-dir>/queue.json add unit-a unit-b unit-c
python3 <skill-dir>/scripts/queue.py <run-dir>/queue.json add unit-d --after unit-a --after unit-b
python3 <skill-dir>/scripts/checkpoint.py --run-dir <run-dir>
# write Commission, Next action and Runbook in <run-dir>/HANDOVER.md
python3 <skill-dir>/scripts/checkpoint.py --run-dir <run-dir> --commit
python3 <skill-dir>/scripts/queue.py <run-dir>/queue.json next
python3 <skill-dir>/scripts/queue.py <run-dir>/queue.json set unit-a running --wf <run id>
python3 <skill-dir>/scripts/queue.py <run-dir>/queue.json cap 0
```

## The checkpoint, the check-in and the hooks

- **L-08.** Checkpoint after every finished unit and at every check-in: one call copies the journal of each running or cut workflow unit it finds, counts its agents, classifies the markers, rewrites the state block, logs any change and commits the run directory alone, pushing nothing.
- **L-09.** At every check-in, checkpoint; for each unit that ended, write its product and set it done, cut or failed; launch the units L-06 names and set each running with its run id; checkpoint again, and rewrite Next action when it changed.
- **L-10.** While long agents run, schedule a check-in every 20 to 30 minutes as a fixed-interval `/loop` whose prompt is the check-in, and name that prompt in Next action, so that a new session arms the loop again.
- **L-11.** The plugin's hooks checkpoint with a commit on `PreCompact` and `SessionEnd`, and on `SubagentStop` and `TaskCompleted` once the run's last commit is 300 seconds old, only where `queue.py` made the queue; `HANDOVER_HOOK_COMMIT=0` stops the commits; set `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS` to give the `SessionEnd` commit time.

| Variable | Effect |
|--|--|
| `HANDOVER_MIN_INTERVAL` | the seconds of L-11 between the commits of the per-agent hook events |
| `AGENT_RUNS_WORKFLOW_DIRS` | further directories the checkpoint searches for workflow journals, written as a path list |

## At the usage limit

- **L-12.** When Claude Code warns that most of a usage limit is used, such as `You've used 85% of your session limit`, the user or the orchestrator sets the queue's cap to 0 and checkpoints, and nothing launches until the cap is restored after the reset.

## Continuing in a new session

- **L-13.** Continue a cut unit in a new session: pull, read Next action and the state block, mark cut every unit the dead session left running, skip the R-01 results on disk, then those `journal_done.py --drop-strings` reads from its snapshot, set it running, checkpoint.
- **L-14.** Within a minute of launching a continuation, compare the first agent labels the new run starts with the labels missing from its skip list; stop a run that starts a finished label again, and check its skip list before relaunching.
- **L-15.** A cap the user set is consent to continue a cut Agent-tool fan-out: after the M-09 scan, dispatch missing tasks and continue partial ones by M-11 within the cap, retry a task failed on a transient error once, list other failures under Open questions, checkpoint.

```bash
git pull
python3 <skill-dir>/scripts/queue.py <run-dir>/queue.json show
python3 <skill-dir>/scripts/queue.py <run-dir>/queue.json set <unit> cut
python3 <skill-dir>/scripts/journal_done.py <run-dir>/journals/<unit>.journal.jsonl.gz --drop-strings --wrap done > <scratch>/<unit>.done.json
python3 <skill-dir>/scripts/queue.py <run-dir>/queue.json set <unit> running --wf <new run id>
python3 <skill-dir>/scripts/checkpoint.py --run-dir <run-dir> --commit
```

## What Claude Code keeps and where it ends

- **L-16.** Read a run's state from its run directory alone: transcripts and a workflow run's saved results lie outside the repository in the configuration directory of Claude Code, which keeps transcripts 30 days by default, and session-scoped scheduled tasks fire only while their session runs.

| Feature | Behaviour, as its documentation states it | What a long run does with it |
|--|--|--|
| autoContinueAtUsageLimit | Claude Code reads the setting, on by default from v2.1.234, from user settings, --settings and managed settings only; when none of those sets the key, a project or local settings file turns the feature off by setting it. Row 2 states the wait the setting turns on. | With the setting on, an interactive orchestrator outlasts a session-limit window under the conditions of row 2, and its first check-in after the reset restores the cap; where the session does not wait, a new session continues the run from the run directory. |
| Waiting for a usage limit to reset (session) | From v2.1.234, in an interactive session signed in with a claude.ai subscription and automatic continue on (row 1), Claude Code waits after a usage limit stops the task and continues it after the reset. Claude Code starts no wait on its own in Remote Control or agent team teammate sessions, for a reset more than 24 hours away, or for an Opus or Sonnet limit while the session runs a model outside that family, and offers none in background sessions, -p runs, or under API keys, cloud providers and usage-based billing; an exit, a prompt the user sends and the other cases the page lists end the wait; after three automatic continuations automatic continue stops until the next prompt or a wait the user picks. | The session gets no automatic wait at a limit that resets more than 24 hours away, in a background or -p orchestrator, or after three automatic continuations; the next session reads the handover file. |
| A workflow run at a usage limit | From v2.1.271, v2.1.319 in the Desktop Code tab, a workflow run pauses at a claude.ai usage limit, its agents waiting for the reset, only when all of these hold: a subscription without usage-based billing; an interactive terminal session other than a background, Remote Control or agent team teammate session, or a local Code-tab session other than an SSH, WSL, Dispatch, scheduled-task, Remote Control or corporate-launcher session and without CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC; autoContinueAtUsageLimit on; in the Code tab, its Auto-continue checkbox checked unless managed settings set autoContinueAtUsageLimit to true; a reset within 24 hours; no two earlier waits. Otherwise the agent fails. | The orchestrator marks cut a unit whose agents failed at the limit and continues it (L-07, L-13). |
| Warning before a usage window runs out | Before a window runs out, Claude Code can warn the user that most of it is used, with a message such as You've used 85% of your session limit · resets 3:45pm; a custom status line shows the remaining allowance once the user adds the rate_limits fields to it, and the Desktop app shows it in its usage ring. | The moment of L-12: the user or the orchestrator sets the cap to 0, and the checkpoint commits the run directory. |
| Relaunch of a workflow run | In the session that ran it, Claude Code replays a relaunched run in the order agents start: a completed agent returns its saved result until the first agent whose prompt differs, which runs again with every later agent; a failed agent runs again with every agent started after it, unless it failed at a usage limit on v2.1.318 or later and no later agent returned a result; stopping one agent alone in /workflows counts as its failure; an agent running at a stop of the whole run starts over; before v2.1.305 completed agents in pipeline() items or parallel() tasks of several agents each could also run again. | Within its session a relaunch keeps finished agents only up to the first changed prompt or failed agent; a continuation by skip list (R-01, L-13) keeps them in any order. |
| A workflow run after its session ends | A run does not continue on its own when the user backgrounds or exits its session; after Exit and stop tasks, Claude Code keeps its saved results under that session's directory in ~/.claude/projects/; Claude relaunches it in the resumed or background session, and in a fresh session Claude starts the workflow over. | A new session continues a cut unit by its skip list (L-13), since a fresh session starts the workflow over. |
| Workflow results in a cloud session | In a cloud session Claude Code also saves a run's results with the session's conversation history, which survives when the session's VM is reclaimed; in the reopened session, a relaunch returns completed agents' saved results. | Claude can relaunch a run driven from a cloud session once that session is reopened; any other session continues the run from the run directory. |
| Session transcripts | Claude Code stores session transcripts as JSONL files under ~/.claude/projects/<project>/, a location CLAUDE_CONFIG_DIR moves, in an entry format internal to Claude Code that changes between versions; the sweep of row 9 deletes them. | The layer reads the run directory and the workflow journals the checkpoint copies there, and marks a journal it cannot read. |
| Retention sweep (cleanupPeriodDays) | In a background sweep after a session starts, as long as it can safely determine the retention period, Claude Code deletes session transcripts and other application data older than cleanupPeriodDays, 30 days by default, without showing a message; from v2.1.248 it keeps by default the transcripts of sessions started or most recently continued in Claude Desktop or Cowork past this period, with exceptions such as the HIPAA configuration. | Past the retention period, the run directory holds what a continuation reads of the run's state, the journal snapshots included (L-16). |
| Sub-agent transcripts | Claude Code stores each sub-agent transcript as agent-{agentId}.jsonl under the session's subagents/ directory; compaction of the main conversation leaves them unaffected; Claude can resume a sub-agent after a restart once the user resumes the same session; the sweep of row 9 deletes them. | The orchestrator resumes a partial sub-agent (M-11) only from its own session and otherwise dispatches its task anew. |
| Resuming a sub-agent by message | Claude resumes a completed sub-agent, or one it stopped with TaskStop once that run has exited, with SendMessage by its ID or name; the resumed sub-agent keeps its full history; before v2.1.304 a sub-agent could forget its most recent work when messaged right after it finished; Claude Code does not auto-resume a sub-agent the user stopped with x in /tasks or an SDK stop_task request, and refuses Claude's message to it. | M-11 continues a partial task this way; the resume message states the files on disk (R-04). |
| SubagentStop hook | Claude Code runs SubagentStop hooks when a sub-agent has finished responding, matched on agent type, with agent_id, agent_type, agent_transcript_path and last_assistant_message, which on v2.1.271 or later holds a SubagentHandback sub-agent's closing text, not its report; the event fires for Claude Code's internal agents too, such as prompt suggestions and /btw side questions; for the built-in web-fetch sub-agent Claude Code runs only the SubagentStop hooks from managed settings. | The plugin's hook checkpoints the run directories on it and commits once their last commit is 300 seconds old (L-11). |
| TaskCompleted hook | Claude Code runs TaskCompleted hooks when an agent marks a task completed through the TaskUpdate tool or an agent team teammate finishes its turn with tasks in progress, on every occurrence; the event supports no matchers. | The plugin's hook checkpoints on it where the orchestrator's agents keep a task list or the orchestrator runs a team (L-11). |
| PreCompact hook | Claude Code runs PreCompact hooks before a manual /compact or an automatic compaction; a hook blocks the compaction by exiting with code 2. | The plugin's hook commits the run directory before Claude Code summarises the context, prints nothing and exits 0, so it does not block compaction. |
| SessionEnd hook and its time budget | Claude Code gives SessionEnd hooks at exit, /clear and interactive /resume a shared budget of 1.5 seconds; per-hook timeouts in the user's settings files raise it to the highest of them, up to 60 seconds, a hook without its own timeout keeping 1.5 seconds, while a timeout set on a plugin hook raises nothing; CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS overrides the budget and, from v2.1.268, becomes the timeout of each hook without its own; a SessionEnd hook cannot block the session's end. | The variable of L-11 gives the plugin's final checkpoint its budget; the plugin's hook carries its own timeout of 20 seconds. |
| Plugin hooks | A plugin defines its hooks in hooks/hooks.json; when the plugin is enabled, its hooks merge with the user's and the project's hooks. | The four checkpoint hooks act in sessions with the plugin enabled unless disableAllHooks is on or managed settings set allowManagedHooksOnly without force-enabling the plugin; the variable of L-11 keeps their commits off. |
| Session-scoped scheduled tasks and /loop | Tasks fire only while Claude Code runs and is idle, a fire missed while Claude is busy running once when it becomes idle; on claude --resume or --continue Claude Code restores CronCreate tasks except expired recurring ones and one-shots whose time passed, restores none after Exit and stop tasks, and does not restore a self-paced /loop; a recurring task expires 30 days after creation, or 7 days when created with CronCreate before v2.1.330; a new session starts without an earlier session's tasks unless the user asked to keep a task across sessions, which with feature-flag fetching off Claude Code stores in the project's .claude/scheduled_tasks.json and runs only in the project folder where it was created. | L-10 runs its heartbeat as such a task and names its prompt in Next action, so that a new session arms the loop again. |
| Run times of a recurring task | Except a task written */5 * * * *, a recurring task runs late by up to half the gap to its next run and by at most 30 minutes, by the same minutes every time when its gaps are equal; a task due while Claude is busy waits until the current turn ends. | A 30-minute heartbeat is due 0 to 15 minutes after its nominal time, late by the same minutes each run, and fires between turns, after the current turn when Claude is busy. |
| Backgrounding a session | When the user backgrounds a session, Claude Code carries its /loop tasks over to a background session, which keeps running without a terminal. | To outlive its terminal, an orchestrator runs as a background session; there a workflow agent fails at a usage limit (row 3), and the orchestrator continues its cut units from the run directory. |
| CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS | The variable sets how many agents one workflow run executes at once, 1 to 256; by default a run executes up to 16, fewer when Claude Code has fewer CPUs; queued agent() calls wait for a free slot; higher values raise memory use; the variable requires v2.1.269 or later. | It sets the agent concurrency inside a unit, and the queue's cap bounds the units. |
| Prompt cache of workflow agents | A workflow agent's requests fall outside the main conversation's cache TTL bucket, so its cache holds five minutes by default, on a subscription too, unless subagentPromptCacheTtl is 1h. | The orchestrator keeps the agents of one fan-out alike so that they share the cached prefix (S-04, S-05). |
| CLAUDE_CODE_RESUME_INTERRUPTED_TURN | With the variable at 1, Claude Code continues a session that ended mid-turn automatically on resume, used in SDK mode so the SDK need not re-send the prompt; CLAUDE_CODE_RESUME_INTERRUPTED_TURN_MAX_AGE_MS, from v2.1.211, bounds the age of the last transcript message, and when it is unset or 0 no bound applies, except that some turns, such as one that ended with an API error, resume only within six hours of their last message. | Driven through the SDK with the variable at 1, an orchestrator continues its interrupted turn on resume within the age bound, and the skill has that turn start with the check-in, which reads the queue. |
| CLAUDE_CODE_TASK_LIST_ID | Claude Code sessions that set the same ID share one task list, where they have the Task tools. | It gives the user a view of the plan across sessions; the run's queue stays in queue.json. |
| CLAUDE_CONFIG_DIR | The variable overrides the configuration directory, ~/.claude by default, under which Claude Code stores all settings, session history and plugins; Claude Code reads it from the shell, user settings or managed settings and ignores it in project and local settings. | scripts/checkpoint.py looks for workflow journals under it, and the user names journals under another configuration directory with --workflows-dir or AGENT_RUNS_WORKFLOW_DIRS. |
| claude --resume | A resumed session restores the conversation from the last compaction's summary on, the model and, from a terminal without -p, the permission mode, each with exceptions the page lists; the user passes flags such as --mcp-config, --plugin-dir, --add-dir, --settings and --tools again, except when reopening a running background session or resuming one by full session ID with --bg. | After a resume, an orchestrator keeps its history and reads queue.json and the state block before it acts. |
| /goal | The /goal command is a built-in shortcut for a session-scoped, prompt-based Stop hook that keeps the session working toward a condition. | It keeps one session working toward a condition; the goal belongs to that session, so the run's state stays in the run directory. |
