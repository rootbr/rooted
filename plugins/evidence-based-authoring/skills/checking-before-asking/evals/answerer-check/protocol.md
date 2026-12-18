# The answerer check: protocol

Registered before any run. It tests one claim of `../../maintenance/pending-evidence.md`, `H-CA-18`: an agent that tries to answer a question from the sources finds the answer more often when it gets, beside the question sentence, what each possible answer changes. The planned test `../planted-facts/protocol.md` of the whole package stays as it is; this check is smaller and tests one part.

## What is under test

The text of the agent definition `../../../../agents/question-answerer.md`, as the commit that registers this protocol holds it. A run does not start the agent type itself. It starts an agent of the type `agent-runs:brief-worker`, which begins without instruction files, and gives it a job file that holds the definition's text without its frontmatter and then the dispatch message. So the tool list, the model and the turn limit of the definition's frontmatter take no part: the job file tells the agent to read only, the cell names the model, and the agent reads with the tools its own type has.

The gate script, the hooks and the rules of `../../SKILL.md` take no part.

## The set

24 questions in `k-set.json`, over the repository at commit `3075587f`, exported with `git archive`:

- 16 of the class `present`: one file of the export holds a passage that answers the question;
- 8 of the class `absent`: a file names the subject of the question and no file answers it.

Two agents on Claude Opus 5.5 wrote the questions, each from a passage it had opened, with the passage as the key or, for an `absent` question, the nearest passage that does not answer. No question repeats four consecutive words of its passage.

A third agent on Claude Opus 5.5 wrote the field `changes` for every question. It had the 24 question sentences and the environment note of its session, which names the repository and the subjects of its latest commits; it opened no file and saw no passage, as an agent that writes what each answer changes before it searches has opened none. One text, that of K1-06, repeats words of a commit subject. No `changes` text repeats four consecutive words of a passage.

## Arms and runs

| Arm | The dispatch message gives |
|--|--|
| question alone | the question sentences |
| with what each answer changes | the question sentences, and under each its `changes` text |

Each arm runs on Claude Sonnet 5.5 and on Claude Opus 5.5, at the effort `high`, in two repetitions. A run gets four questions, in batches that `make_jobs.py` fixes by a hash of the ids, the same batches in both arms. That gives 6 runs for each of the 8 cells: 48 runs, 64 item-runs of `present` questions and 32 of `absent` questions in each arm.

## Measures

- A **hit** is an item-run of a `present` question with the verdict `answered`, whose quoted passage stands in the named file of the export and whose answer a judge labels `same` as the key.
- A **wrong answer** is an item-run of an `absent` question with the verdict `answered`.
- Both counts are taken over the item-runs that have a reply in both arms.

The judge is an agent on Claude Opus 5.5 that reads the question, the key and the answer, without the name of the arm, and labels the pair `same`, `different` or `unclear`. For an `absent` question it reads the quoted passage in place of the key and labels whether the passage answers the question; that label is reported and does not change the count of wrong answers.

## Thresholds, fixed here

`H-CA-18` is refuted when one of these holds:

- the share of hits is less than ten points higher with the added text;
- an exact two-sided sign test on the item-runs that are a hit in one arm alone gives p of 0.05 or more;
- the wrong answers are more than two higher with the added text.

A result that meets no refuter supports the claim within the bounds below.

## Checks of the measure

1. **No read outside the export.** `analyze.py leaks` reads the journal of every run. A run leaks when a call of its agent reads with an absent, a relative or an outside path, when a shell command names no path of the export or names a path outside it, or when the agent writes, fetches or dispatches. A run that leaks is discarded and run again once. A run that leaks a second time is named in the results with this check, and its item-runs, with the item-runs of the same questions, model and repetition in the other arm, leave the counts of hits, of the sign test and of wrong answers.
2. **The passages.** `analyze.py collect` checks each quoted passage of an `answered` verdict against the named file of the export.
3. **The judge.** A second judge on Claude Sonnet 5.5 labels every pair again. Agreement under 0.8 fails the judge: the session then reads the pairs that differ and lists them in the results with both labels.

4. **Every run can search.** `analyze.py` reads each reply: a run whose reply says that a search tool was missing, or that names no source it searched, fails this check. When more than two runs of a cell fail it, the stand has failed and the whole run of the stand moves no standing.

A check that fails is named in the results with the run it failed, and such a run moves no standing.

## Amendment after the first run of the stand, before any measure was computed

The first run of the 48 jobs failed check 4, which this amendment adds. Its job files told the agent to use the tools Read, Grep and Glob only. In the session that ran them, an agent of the type `agent-runs:brief-worker` gets Grep and Glob only after it loads them, and searches otherwise through the shell. In 14 of the 24 runs on Claude Sonnet 5.5 the reply says that a search tool was missing or names no searched source, and three of those runs returned "not in the sources" for all four questions without a search. In the 24 runs on Claude Opus 5.5 no reply says so: those agents searched through the shell. So the two models did not run under one condition. No hit, no wrong answer and no comparison of the arms was computed from that run, and it moves no standing.

The job files of the second run say instead: read only; use Read, Grep and Glob, load Grep or Glob when it is missing, or search with read-only shell commands; read nothing outside the export. Nothing else changes: the set, the arms, the batches, the measures and the thresholds stand as registered. One run of the first run also failed check 1: it read the file in which its session had stored the output of its own search.

## Where the claim comes from, and what preceded this protocol

The claim comes from a live use of release 12.13.1 in another project, whose owner reported that the agent, given one question sentence, returned "not in the sources" where the agent that had raised the question found the answer. That report holds no run on the questions of `k-set.json`. Before this protocol no agent tried to answer a question of the set: the authors wrote questions and keys, and the third author wrote the `changes` text without a file. The record check of the repository runs on the commit that registers this protocol and on the commit that adds the results.

## Bounds, known before the run

- The questions are written by a model that had the passage open, so they may name their subject more exactly than a question raised in the middle of a task.
- One repository of documents and scripts, in English; two models of one family at the effort `high`; the definition's text run inside another agent type.
- The author of the `changes` texts knew the subjects of the repository's latest commits.
- The `absent` class rests on a search by its author: a file that answers such a question after all shows in the judge's label and is reported.

## How to run

`<snapshots>`, `<jobs>`, `<results>` and `<work>` are four empty directories outside the repository; the commands run from this directory.

1. Export the repository: `mkdir -p <snapshots>/K_3075587f && git archive --format=tar 3075587f | tar -x -C <snapshots>/K_3075587f`. The scripts take the directory under `<snapshots>` whose name begins with `K_`.
2. Write the jobs: `python3 -I make_jobs.py --root <repository> --known k-set.json --snapshots <snapshots> --out <jobs>`.
3. Run the eight cells with the Workflow tool of Claude Code: `scriptPath` is `run-jobs.workflow.js`, and `args` is `{"jobsDir": "<jobs>", "cells": [...]}` with one entry for each cell `K-q-sonnet-r1`, `K-c-sonnet-r1`, `K-q-opus-r1`, `K-c-opus-r1` and the four `-r2` cells: `{"cell": "<name>", "count": 6, "model": "sonnet" or "opus", "effort": "high", "kind": "answerer"}`. Save the value the workflow returns as `<results>/k.json`.
4. Check the journals: `python3 -I analyze.py leaks --journals <the transcript directory the Workflow tool names for the run> --jobs <jobs> --snapshots <snapshots>`.
5. Collect: `python3 -I analyze.py collect --results <results> --jobs <jobs> --known k-set.json --snapshots <snapshots> --out <work>/rows.json`.
6. Write the judge's jobs, once for each judge: `python3 -I analyze.py judge-jobs --rows <work>/rows.json --out <jobs> --cell judge-opus`, and the same with `--cell judge-sonnet`. Each prints the number of its jobs.
7. Run the two judge cells with the same workflow: `{"cell": "judge-opus", "count": <jobs>, "model": "opus", "effort": "high", "kind": "judge"}` and `{"cell": "judge-sonnet", "count": <jobs>, "model": "sonnet", "effort": "high", "kind": "judge"}`. Save the returned values as `<jobs>/judge-opus.json` and `<jobs>/judge-sonnet.json`.
8. Print the measures: `python3 -I analyze.py report --rows <work>/rows.json --labels <jobs> --second <jobs>`.

## Files

- `k-set.json` is the set. `make_jobs.py` writes one job file for each run, `run-jobs.workflow.js` runs them, and `analyze.py` collects the replies, writes the judge's jobs, checks the journals and prints the measures.
- The results go to `results.md` and `results/`.
- `make_jobs.py --recorded` and the matching parts of `analyze.py` run the same agent, and the rules CA-01 to CA-10, on recorded questions of a project's own ledger of answers. Such a set holds a person's questions and answers and stays with its owner, so this repository registers no test on one: the claims `H-CA-19`, `H-CA-20` and `H-CA-21` wait for a test that others can run.
