# Restart a run without redoing work

Each rule stands under its id, and a rule that rests on another names it by that id.

## Results on disk and what a restart skips

- **R-01.** Have each item's agent write its result to a file before reporting, and continue a cut run by passing the items complete on disk as arguments the script skips: relaunch replay reruns finished agents after a failed one, a changed start order or prompt.
- **R-02.** When the loader of a restart finds a run's saved steps on disk but loads no content from them, it raises an error: an empty result would start the run over. For example, a loader that expects a field the result files spell differently finds every file and loads nothing.
- **R-04.** In an Agent-tool fan-out, which an interruption restarts, have each agent write a completion marker and a checkpoint after each finished file; resume an agent the orchestrator stopped by a message that states its files' state on disk and asks it to re-read them.

## A result of nothing

- **R-03.** Treat a `null` from agent() (a stop, an unrecoverable API error or a stall on every attempt) and a subagent result marked ended early or partial as an item not done: retry it or stop the run, never record it as the item's result.
- **R-07.** During a long run, keep a script-driven watch that reports agents ended without a result or restarted after a stall, and start it again whenever it reaches its deadline; Claude Code restarts a workflow agent silent past its stall window up to five times.

## A run longer than one session or usage window

- **R-05.** Before a long parallel run, commit the work and launch it from a versioned script file in an interactive foreground session: only there does a run wait out a usage limit, and only one resetting within 24 hours.
- **R-06.** Keep the state of a run longer than one usage window or one session in the repository — a queue of the units left with its cap, a handover note, snapshots of the run's saved results — and commit it after every finished unit.

## A planned stop and a usage limit

- **R-09.** Before a planned reboot, stop each run at a step boundary, write its arguments to a resume file, and mark the steps whose output already lies on disk to be skipped: an agent that is running at the stop starts over.
- **R-13.** Word a message that stops an agent for both cases, running or already finished, since a message can resume a finished agent: leave what is written in place, report each change made, and neither revert nor continue.
- **R-08.** After a usage-limit message, start one agent with a one-word task on the fleet's model before relaunching the fleet: session and weekly limits bind every model, a model-family limit only its family, and a short server throttle is not your limit.

## Outward writes and consent

- **R-10.** Relaunch a workflow right after a message of yours that states its task: in auto mode the classifier judges the agents' actions against your request and reads a script's prompt as computed text. Let agents whose saved result is a refusal run again. For example, write "continue the summary run over the remaining chapters" and relaunch right after it.
- **R-11.** Where auto mode may refuse a run agent's outward write, have the agents prepare each write with its dry run and end the stage; make the writes from the session once the user consents, then run the next stage as its own workflow.

## A pipeline that changes mid-run

- **R-12.** When a pipeline improves mid-run, apply the new filters to the unprocessed remainder before resuming, check each finished batch against the rule version it was made under, and run one form of each step throughout a run.
