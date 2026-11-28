# agent-runs

A skill for the design of a run of several agents, and two agent types for a step of such a run whose every input fits in its brief.

The version is a pre-release: the hypotheses behind the skill's rules wait for their tests in this repository, and `skills/orchestrating-agent-runs/maintenance/pending-evidence.md` lists them.

| Skill | Does |
|--|--|
| `/orchestrating-agent-runs` | Designs, launches and continues a run of several agents, a Workflow script or a fan-out of sub-agents: which steps a script takes and which need an agent, what a brief holds, the executor with its model and effort, how many agents the work needs and how many run at once, the guards on quality, and what lies on disk when the run is interrupted. Its rules stand in four reference files, each rule under an id, with a fifth of code shapes; bundled scripts write and scan the completion markers of a fan-out and keep the queue and the checkpoints of a long run. [Details](skills/orchestrating-agent-runs/README.md) |

Each agent type starts without the user, project and local CLAUDE.md files, so its context opens with the brief and the agent's own rules; a subdirectory's CLAUDE.md still loads once the agent works with files there.

| Agent | Takes | Model and effort |
|--|--|--|
| `agent-runs:brief-judge` | a step whose result depends on the thinking: a verdict on a stated claim, a synthesis of given items, a reconciliation of given points with a given design, an extraction where the kind of an item has to be recognised | `opus`, `xhigh` |
| `agent-runs:brief-worker` | a step that executes a finished brief: a batch of units parsed by a given schema, a record written by a given format, a comparison of two given results | `opus`, `high` |

## Installation

```
/plugin marketplace add rootbr/rooted
/plugin install agent-runs@rooted
```

## Hooks

The plugin registers one command, `skills/orchestrating-agent-runs/scripts/hook_checkpoint.py`, for four events of Claude Code: `SubagentStop`, `TaskCompleted`, `PreCompact` and `SessionEnd`. The command looks under the session's working directory for the run directories the skill's `queue.py` made, each a directory that holds `HANDOVER.md` beside a `queue.json` of the plugin's format. In each one it refreshes the state block and commits the run directory alone with git. It pushes nothing, prints nothing and exits 0 whatever happens. In a repository without such a directory it lists the repository's `queue.json` files once and ends.

| Variable | Effect |
|--|--|
| `HANDOVER_HOOK_COMMIT=0` | the hooks refresh a run directory and commit nothing |
| `HANDOVER_MIN_INTERVAL` | seconds between the commits on `SubagentStop` and `TaskCompleted`, 300 by default |
| `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS` | the time, in milliseconds, Claude Code gives the hooks at a session's end, 1.5 seconds by default; a session whose last commit matters sets it, for example to `20000` |

A project that makes its commits by a procedure of its own sets `HANDOVER_HOOK_COMMIT=0` in the `env` of its settings file.

## The brief

The agent reads what its brief names and nothing else, so the brief carries the whole step: the inputs by path, the rules and the conventions to judge against, the write zone, the commands the agent may run, the lookup command for a large file, the checks to run before reporting and the shape of the result. Where the brief leaves open a choice that changes the meaning of the result, the agent finishes the rest and returns the question.

## Without the plugin

A script of this repository that names one of the types catches the error of a type that is not registered, sends the same prompt to the default agent and logs one line. The default agent loads the CLAUDE.md files, so its step reads more than the brief.

`omitClaudeMd` takes effect from Claude Code v2.1.271.

## Layout

- **Run set** — `agents/brief-judge.md` and `agents/brief-worker.md`; `hooks/hooks.json`, the registration of the checkpoint hooks; `skills/orchestrating-agent-runs/`, whose own `README.md` maps its files.
- **Maintainer set** — `maintenance/`: `agents-provenance.md`, the record of every rule of the two definitions; `pending-evidence.md`, the hypotheses that wait for a test; `tests/`, the test of the two definitions; `README.md`, the maintainer guide.
