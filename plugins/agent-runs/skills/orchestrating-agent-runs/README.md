# orchestrating-agent-runs

Skill for Claude Code that designs a run of several agents before it starts and continues it after an interruption; paths in this file are relative to this directory. A run is a Workflow script or a fan-out of sub-agents through the Agent tool. The skill's rules say which steps a script takes, what an agent gets in its brief, which executor, model and effort a step runs on, how many agents the work needs and how many run at once, which checks guard the result, and what lies on disk when the run is interrupted. For a run longer than one session or usage window they say how its state is kept in a committed run directory, with a queue, checkpoints and a handover file.

## The rules and their ids

Every rule has an id of a section letter and a number, and stands once in a reference file under that id.

| Letter | Section | File |
|--|--|--|
| S | what a run spends and how the spend is read | `references/design.md` |
| C | code or agent | `references/design.md` |
| B | the brief | `references/design.md` |
| X | executor, model and effort | `references/design.md` |
| F | fewer agents for the same work | `references/design.md` |
| P | concurrency | `references/design.md` |
| G | quality guards | `references/design.md` |
| R | restart without redoing work | `references/restart.md` |
| L | the handover layer of a long run | `references/handover.md` |
| M | the completion-marker protocol | `references/markers.md` |

## The marker scripts

```
python3 scripts/write_marker.py --dir <status directory> --id <task id> --status done|failed|partial [--outputs PATH ...] [--progress PATH ...] [--error TEXT] < summary.json
python3 scripts/scan_markers.py --dir <status directory> --expected <file of ids> [--prefix PREFIX] [--json]
```

`write_marker.py` writes one marker file through a temporary file and a rename and exits 0 when the marker is in place. `scan_markers.py` prints each expected task as done, failed, partial or missing and exits non-zero while a task is unfinished. Both use the Python standard library alone and open no network connection.

## Why a marker written last is enough

Two facts carry the protocol, given that the tool which writes an output reports success only for a complete write. A sub-agent writes its marker only after the write of every output returned success (M-01), and it installs the marker by a rename inside one directory (M-02), which a reader sees either done or not done. From the first it follows that a marker saying done never stands beside a missing or part-written output. From the second it follows that a crash during the marker's write leaves the earlier marker or none, never half of one. What remains is a task killed after its outputs and before its marker: it reads as missing and runs again over complete outputs (M-12). The protocol can therefore count a finished task as unfinished, at the price of its tokens, and never an unfinished one as finished.

| What happened | Marker | Read as | On resume |
|--|--|--|--|
| the task finished | done | done | skipped; its value is read from the marker |
| killed before its first checkpoint | none | missing | dispatched again |
| killed mid-work, after a checkpoint | partial | partial | its agent resumed, else the rest dispatched; the listed artifacts stay |
| killed after an artifact, before its checkpoint | partial without that artifact, or none | partial or missing | the re-run writes the complete artifact again |
| killed after every output, before the done marker | partial or none | partial or missing | dispatched again over complete outputs |
| killed while writing the marker | the temporary file alone; the earlier marker stands | as the earlier marker | as the earlier marker says |
| an error the task cannot recover from | failed | failed | reported to the user; dispatched again once its input is fixed |
| the input changed and an old marker remains | a marker outside the expected list | stale | reported; the user decides |
| a marker that does not parse | unreadable | invalid | treated as not done |

## The handover scripts

```
python3 scripts/queue.py <run directory>/queue.json init --cap N | add ID ... [--after ID ...] | set ID STATE [--wf RUN] [--task TASK] [--note TEXT] | cap N | next | show [--json]
python3 scripts/checkpoint.py --run-dir <run directory> [--commit] [--min-interval SECONDS] [--workflows-dir DIR ...]
python3 scripts/journal_done.py JOURNAL ... [--drop-strings] [--drop LABEL] [--phase PHASE] [--wrap KEY]
```

`queue.py` keeps the units of a long run, their states, the units each waits for and the cap in `queue.json`, and `next` prints the units to launch, none before the units it waits for are done. `checkpoint.py` copies the workflow journals of the running and cut units into the run directory, counts their agents, rewrites the state block of `HANDOVER.md` with the run's dependency figure, appends to `events.jsonl` and with `--commit` commits the run directory alone; it pushes nothing. `journal_done.py` prints the results of a journal's finished agents as the arguments a continuation skips. The layout of a workflow journal is internal to Claude Code, so both scripts report a journal they cannot read: `journal_done.py` by exit status 2, `checkpoint.py` by the words `journal unreadable` in the state block.

The plugin's `hooks/hooks.json` registers `scripts/hook_checkpoint.py` for the events `SubagentStop`, `TaskCompleted`, `PreCompact` and `SessionEnd`. The entry acts only in a directory that holds `HANDOVER.md` beside a `queue.json` of the format `queue.py` writes. All four scripts use the Python standard library alone and open no network connection.

## What the rules rest on

The rules are conventions their owner's own runs of agents settled on, and those runs are not published. A rule therefore enters as its owner's decision, with the claim behind it recorded as a hypothesis that names the outcome which would refute it; a rule that a document states whole is recorded as a norm. The published sources found for each rule, with the passage of each, stand in the repository's `research/2026-11-28_agent-runs-evidence.md`; `maintenance/skill-provenance.md` holds the record of each rule and `maintenance/pending-evidence.md` the hypotheses.

## Layout

- `SKILL.md` — when the skill applies, the table of situations, the order of a design, the plugin's two executors and the scripts; enters the conversation when the skill is invoked.
- `references/design.md` — the rules of the sections S, C, B, X, F, P and G; read when a run is designed or tuned.
- `references/restart.md` — the rules of the section R; read when a run is continued, will outlast a session or is stopped by plan.
- `references/markers.md` — the completion-marker protocol, the rules of the section M, with the block a dispatched prompt ends with; read before two or more sub-agents are dispatched.
- `references/handover.md` — the rules of the section L, the commands of the handover scripts and the table of what Claude Code keeps; read when a run will outlast one session or usage window, at a check-in and when a cut unit is continued.
- `references/patterns.md` — the code shapes of a workflow script, each under the ids of the rules it is the code of; read when a script is written.
- `scripts/write_marker.py`, `scripts/scan_markers.py` — the two sides of the protocol; run by a sub-agent and by the orchestrator.
- `assets/marker.schema.json` — the JSON Schema of a marker; read by whoever validates one.
- `scripts/queue.py`, `scripts/checkpoint.py`, `scripts/journal_done.py` — the queue, the checkpoint and the journal reader of a long run; run by the orchestrator.
- `scripts/hook_checkpoint.py` — the entry of the plugin's hooks; run by Claude Code.
- `assets/HANDOVER.template.md` — the handover file the first checkpoint creates.
- `maintenance/` — read by a maintainer: `README.md` says what changes together, `skill-provenance.md` and `pending-evidence.md` hold the records, `tests/` the tests of the scripts.
