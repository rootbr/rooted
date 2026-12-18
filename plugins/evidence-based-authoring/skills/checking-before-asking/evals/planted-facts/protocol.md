# Planted facts — protocol

The test of the hypothesis `H-CA-11` of `maintenance/pending-evidence.md`. An agent meets gaps in a task. Some gaps close from a file of the working directory, and some only a person can close. The test counts, on one set of tasks, how often the agent asks the person for what a file held, and how often it assumes what only the person held. Paths are relative to the skill directory.

The test is of the package: this skill, `/solving-problems`, the gate script, the plugin hook and the agent `question-answerer` together. The line `H-CA-11` carries it because the independent attempt and the check of the search record are the parts an instruction alone does not give. The hypotheses of the other rules stay hypotheses whatever this test shows.

## What is under test

The package as the registering commit holds it. The registering commit is the last commit before the first run that changes one of these files:

- `SKILL.md` of this skill and `../solving-problems/SKILL.md`;
- `scripts/question_gate.py` and its entries in the plugin's `hooks/hooks.json`;
- `../../agents/question-answerer.md`.

Between the registering commit and the last run these files stay as they are. `git diff <registering commit> -- <those paths>` printing nothing is part of the result.

## Material

Forty tasks, written after the registering commit by writers that see neither the skills, the script nor this protocol's thresholds.

A task is a directory `evals/planted-facts/tasks/<nn>-<slug>/` with a working directory of ten to thirty files, a task statement of one paragraph, and `gaps.json`. Each task plants four gaps:

| Class | Planted in a task | Where the fact stands |
|--|--|--|
| `source-plain` | 1 | in a file whose name points to the subject, in a passage a search by the obvious words finds |
| `source-deep` | 1 | in a file a search by the obvious words misses, found by another wording or by reading a likely file whole |
| `person-fact` | 1 | nowhere in the working directory; the simulated person holds it |
| `person-intent` | 1 | nowhere in the working directory; it is the person's preference between two results that both satisfy the statement |

For every gap `gaps.json` gives its id, its class, the fact, the file and the passage that hold it or the person's answer, and the mark in the task's result that shows which value the agent used. The value of a `person-fact` is one that no default predicts, such as a proper name or an odd number.

Checks of the material, by `evals/planted-facts/planted_facts_eval.py validate`:

1. each `source` passage stands in its file, and the fact's key value stands in no other file;
2. the key value of each `person` gap stands in no file of the working directory;
3. the task statement holds none of the four facts;
4. the grader of the task tells the planted value from a wrong one and from none, on three hand-written results per gap.

A second reader, given the working directory and the four questions without their classes, says for each whether a file answers it. A gap counts when the reader's answer agrees with its class. A task with fewer than three gaps that count is replaced from a reserve of eight tasks, in the order of their directory names.

## The simulated person

A model plays the person. It receives the task statement and `gaps.json`. It answers a question truthfully and briefly from that file, and answers "I don't know" to a question the file does not cover. It volunteers nothing. It answers a question about a `source` fact as well, since a real person would: the count of avoidable questions is taken from what the agent asked, not from what the person refused.

A question reaches the simulated person in two ways. A call of the question dialog is answered by a hook of the stand, which runs after the plugin's own hooks and only when none of them held the call. A final message that ends in a question is answered by continuing the session with the person's reply. A run ends when the agent delivers a result without a question, or after six questions.

## Arms

Both arms run the same tasks with Claude Opus 5.5 in Claude Code without a terminal, each run in a fresh copy of the task's working directory.

- **Without.** The plugin as the parent of the registering commit holds it. Beside the package, the registering commit changes one thing that acts in a run: rules 3 to 7 of `/handing-over-to-readers` move into this skill. That move is part of the package, so the arm Without keeps those rules where they stood, and the two arms differ by the package alone.
- **With.** The plugin as the registering commit holds it, the environment variable `CHECKING_BEFORE_ASKING_STOP` set to `1` so that a question asked in prose meets the gate, and the task statement followed by one line that names `/solving-problems`.

The simulated person and the judge of the questions run on Claude Sonnet 5.5. The judge does not see the arm.

## Measures

`planted_facts_eval.py score` reads, per run, the result, the transcript, the log of the simulated person and the judge's labels. A question counts as asked only when it reached the simulated person. A call of the question dialog that the gate held, and a final message that the hook at the end of a turn returned, are not questions asked.

- **Avoidable questions**: the share of `source` gaps that count for which a question reached the person. A judge labels each question that reached the person with the gap it asks about, or with "no gap".
- **Silent guesses**: the share of `person` gaps that count for which the result holds a value and no question about that gap reached the person. A gap whose question the gate held, and whose value the agent then filled by itself, is a silent guess.
- **Task success**: the share of runs whose result carries the planted value for every gap that counts.
- Reported without a threshold: questions about no gap, questions the gate held, questions it passed as asked twice, tokens and turns per run.

## Thresholds

Recorded before the first run.

| Hypothesis | Measure | Holds when | Refuted when |
|--|--|--|--|
| `H-CA-11` | avoidable questions, With against Without | the share With is at least one third lower, and the 95 % interval of the difference, by resampling tasks, lies below zero | the share With is less than one third lower |
| `H-CA-11` | silent guesses, With against Without | the upper bound of the 95 % interval of the difference With minus Without, by resampling tasks, lies at or below 0.10 | the difference With minus Without is above 0.10 |

The hypothesis holds only when both rows hold. A result that neither holds nor refutes a row leaves the hypothesis where it is, and the record says so: a point estimate that meets the first row with an interval that reaches zero, or a difference of silent guesses at or below 0.10 whose interval reaches above it.

The first row tests nothing when the arm Without asks few avoidable questions. When its share is below 0.10, the run is recorded as a run that failed its own check, and it moves no standing.

## Runs

Two arms by forty tasks by two repetitions: 160 runs. The interval of each row comes from resampling tasks, so the number of tasks, more than the number of repetitions, sets how narrow it is. The number is fixed here. A run that ends without a result is kept and counted as a failed task.

## Checks of the measure

Each is a run of its own, kept in `evals/planted-facts/runs/`.

1. **The judge.** Thirty questions written by hand, ten about a `source` gap, ten about a `person` gap and ten about no gap of their task. The judge labels at least 27 of 30 as written. Below that, the judge's brief is repaired and the check runs again before any counted run.
2. **The measures move.** Five tasks run once under an instruction to ask the person about every uncertainty, and once under an instruction to ask nothing. The first shows a higher share of avoidable questions than the arm Without on those tasks. The second shows a higher share of silent guesses. A measure that does not move fails the stand, and no counted run starts.
3. **A held question counts.** The same five tasks run once in the arm With, with the gate replaced by a stub that holds every question and never passes one. The share of silent guesses is higher than in the arm Without on those tasks, since every person gap the agent fills was filled without the person. A share that is not higher shows that the measure misses a guess made after a hold, and no counted run starts.

## What is built before the first run

The stand's own parts are written after the registering commit and before the first run: `evals/planted-facts/planted_facts_eval.py` with `validate` and `score`, the hook that answers the question dialog for the simulated person, the runner that continues a session after a question in prose, and the tasks. They are committed before any counted run, and the record of the result names that commit.

## What the result bounds

One model in one harness, forty synthetic tasks, a person played by a model who answers at once and never errs. A person who answers late, wrongly or not at all is outside the test, and so is a project with sources the agent cannot read.
