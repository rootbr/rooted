# Completion markers for a fan-out

Each rule stands under its id, and a rule that rests on another names it by that id.

## What a marker is and when it is written

- **M-01.** Each sub-agent of a fan-out writes one completion marker for its task, into a status directory kept out of version control, as its last action after every output is fully written; the orchestrator counts a task done by its marker alone.

## How a marker is written and named

- **M-02.** Install every marker atomically: write it whole under a temporary name in the marker's own directory, a name no reader takes for a marker, then rename it over the final name; a reader sees the previous marker or the new one, never part.
- **M-15.** When a sub-agent cannot run the marker script, as when Python is missing or the script's path is unknown, have it write the marker with its file-writing tool to `<id>.json.tmp` in the status directory and rename it to `<id>.json` with one `mv`.
- **M-03.** Derive each task's id from what defines its unit of work (a record's slug, a chapter's index, a file's path) behind a phase prefix, so that a re-dispatch lands on the same id.

## What a marker carries and its statuses

- **M-04.** Make the marker a JSON object that carries the task's result: its task id equal to its file name, its status, the task's output paths, the error when it failed, and the value the sub-agent also returns as usual, from which resume rebuilds the aggregation.
- **M-06.** A finished task's marker says done, every output complete. On an error it cannot recover from, a task writes a marker that says failed, with the error. Both statuses are final.
- **M-07.** While a task spans several artifacts, rewrite its marker after each one is complete with status partial and the artifacts finished so far, in order, each write atomic; the final done marker replaces it, and partial never counts as done.
- **M-05.** Treat a marker's times as the agent's own account: before folding them into a state file, check them against facts held apart (the parent stage's completion, the outputs' modification times) and, on a contradiction, keep the consistent value and record the discrepancy. For example, a start time earlier than the time the parent stage completed contradicts the parent's record.

## The orchestrator before a dispatch and after an interruption

- **M-08.** Before the fan-out, derive the expected task ids from the artifact that defines the work and save them, one per line, beside the markers; then give each sub-agent its id, the marker directory and the marker instructions as its prompt's last section.
- **M-09.** On resume, sort the expected ids by marker into done, failed, partial, missing (no marker) and invalid (unparseable or without a usable status, never done), and markers outside the expected list into stale; recover each done task's value from its marker and leave it unrun.
- **M-10.** Before re-dispatching, report the buckets; under a cap the user set, act by L-15, otherwise ask the user; re-dispatch a task failed on its input only once its input is fixed, and report stale markers without acting on them.
- **M-11.** On resume, continue a partial task by resuming its sub-agent while it is addressable by ID or name, since a resumed one keeps its history; otherwise dispatch the task anew, naming the artifacts its marker lists as not to redo.

## A re-dispatch, waves and shared files

- **M-12.** Make every task safe to re-run: a re-dispatch writes to the same output paths as the first run and replaces their content, never appends to it, so each path holds one run's output after any number of re-runs. For example, a task that appends its rows to a results file adds them a second time on its first re-run.
- **M-13.** When a workflow run stops or its session ends, the agents then running start over at relaunch, so dispatch long-running sub-agents in waves of about three: one interruption loses at most one wave's work in flight, and the saved expected list keeps missing tasks findable.
- **M-14.** When a task edits a long-lived shared file in place rather than creating one, record in every marker it writes that file's sha256 as found before its first edit, so resume can tell whether the file changed at all.

## The block a dispatched prompt ends with

The orchestrator appends this block to every sub-agent's prompt as its last section. Before the dispatch it replaces `{status_dir}` with the status directory, `{task_id}` with the task's id under M-03 and `<skill-dir>` with this skill's directory.

```markdown
## Final action — write your completion marker

Your task counts as finished only when its marker exists: the orchestrator counts it done by the marker alone. Write the marker as your last action, after every output file is completely written. If an output file exists when you start, overwrite it: you may be a re-dispatch of an interrupted task.

The marker carries your result. Pipe the same JSON object you return to the orchestrator as standard input to the marker writer, and list the paths of your outputs:

    python3 <skill-dir>/scripts/write_marker.py \
      --dir {status_dir} --id {task_id} --status done \
      --outputs <your output paths> <<'JSON'
    { your return value as one JSON object }
    JSON

Return your result to the orchestrator as usual as well; the marker is its copy on disk.

If an error stops you and you cannot recover from it, write a failed marker that names the error. A task without a marker reads as one that never ran.

    python3 <skill-dir>/scripts/write_marker.py \
      --dir {status_dir} --id {task_id} --status failed --error "<what went wrong>" <<'JSON'
    {}
    JSON

If your task writes several files, checkpoint at each point where a file is completely written: rewrite the marker with every file finished so far, in order. Your final done marker replaces the checkpoint.

    python3 <skill-dir>/scripts/write_marker.py \
      --dir {status_dir} --id {task_id} --status partial \
      --progress <the files finished so far, in order> <<'JSON'
    {}
    JSON

If you edit a shared file in place, take its sha256 before your first edit and add `--input-sha <path>=<sha256>` to every call above.
```

On resume, the orchestrator sorts the tasks of one phase against the expected list it saved under M-08, here `{status_dir}/review.expected`:

```bash
python3 <skill-dir>/scripts/scan_markers.py \
  --dir {status_dir} --expected {status_dir}/review.expected --json
```

The option `--json` prints the buckets of M-09 as one JSON object, and `--prefix review--` limits the scan to the markers of one phase.
