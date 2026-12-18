# checking-before-asking

Takes a question that an agent is about to put to a person and ends it in one of three ways: a quoted passage of a source settles it, the agent decides it and records what would reverse the decision, or it goes to the person with a record of the search. The skill sorts the question by its kind, searches the sources that can hold its answer, dispatches the plugin agent `question-answerer` to try the sources afresh, and passes a question about the person's intent, consent or own action without a guess. Invoke it as `/checking-before-asking <question>`. The wording and the form of a question that goes through belong to `/handing-over-to-readers`, a whole problem to `/solving-problems`.

The gate script checks the search record of each question against the files it quotes, the reading calls in the transcripts of the session and of the agents it started, and the reply of the independent agent. The plugin's hooks in `../../hooks/hooks.json` run it on every `AskUserQuestion` card and, when the environment variable `CHECKING_BEFORE_ASKING_STOP` is `1`, at the end of a session's or a sub-agent's turn. With the environment variable `CHECKING_BEFORE_ASKING_GATE` set to `0`, both hooks let everything pass. A card whose search record is missing or does not hold goes back to the agent with the problems, and a failure of the gate itself lets the card through. Another plugin or a pipeline runs the command `check` on the same record format and acts on its exit status.

The skill keeps its project files under `.claude/checking-before-asking/` of the project: `records/` with one search record per question, the optional source map `sources.json`, and `gate-log.jsonl` with one line for each question of a card. The sources of each rule stand on its line in `maintenance/skill-provenance.md`.

## Layout

| Path | Who reads or runs it | When |
|--|--|--|
| `SKILL.md` | the session | at invocation |
| `scripts/question_gate.py` | the plugin hooks, with `--hook` on `AskUserQuestion` and `--hook-stop` on `Stop` and `SubagentStop`; the session, another plugin or a pipeline from the command line | on every question card; at the end of a turn when `CHECKING_BEFORE_ASKING_STOP` is `1`; `check` on a search record and `sample` at the end of a task |
| `../../agents/question-answerer.md` | the session, as a dispatched agent | before a question of the kind `fact` goes to a person: tries to answer the questions of one task from the sources alone |
| `maintenance/README.md` | a maintainer | when a rule, the gate or the agent is added, changed or re-verified; never in a run |
| `maintenance/skill-provenance.md` | a maintainer | to see what a rule of `SKILL.md` or a part of the agent rests on, or to record it for a new rule; never in a run |
| `maintenance/pending-evidence.md` | a maintainer | to see which claims behind the rules wait for a test and which published sources stand beside them; never in a run |
| `maintenance/tests/` | a maintainer | after any change to the gate script; never in a run |
| `evals/planted-facts/protocol.md` | a maintainer | the planned test of the hypothesis `H-CA-11`: its tasks, arms, measures, thresholds and runs; never in a run |
| `evals/answerer-check/` | a maintainer | the answerer check of the hypothesis `H-CA-18`: its protocol, the known-answer set `k-set.json`, the scripts that write the jobs, run them and count the measures, and its results in `results.md`: the check refuted the claim on its set; never in a run |
