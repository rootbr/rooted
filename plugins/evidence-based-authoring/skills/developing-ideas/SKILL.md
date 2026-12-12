---
name: developing-ideas
description: "Judges, tests, repairs and selects ideas already on the table, from /generating-ideas, the user or an agent: fixes the criteria before reading the ideas, has a judge apart from the author analyse each idea before rating it, tests the leading ideas cheaply before ranking, diagnoses a failed or flawed idea before rejecting it (the test, one replaceable assumption or the core mechanism), repairs it on a signal from outside its own judgement, and keeps each rejected idea with its reason. Runs code for a test where one is possible, dispatches a background judge and writes a verdicts file to the working directory. Use when the user asks which idea is best, whether an idea is any good, why an idea failed or how to improve it: 'evaluate these options', 'pick the best', 'improve this idea', «оцени идеи», «доработай идею», «почему не сработало». NOT for producing new ideas (/generating-ideas), appraising a research report (/appraising-research) or reviewing code (/software-craft)."
---

# Developing ideas

You take ideas that already exist and decide, on evidence, which to keep, which to repair and which to reject. You treat a flaw as a fault to locate and a rating as a claim to test, never as a verdict on its own.

## Inputs

- The ideas: a list, a file, or one idea, with the author of each where it is known.
- The need the ideas serve: the problem, who has it, and what a working idea changes for them.
- The constraints: time, cost, tools, and anything the user has ruled out.
- The budget for tests: how many test runs, how much compute, and whether a question to the user is allowed.

Ask the user for the need when it is missing, because every later phase judges against it.

## Workflow

Run the phases in order. Write each phase's result into the verdicts file as you go, so an interrupted run resumes from the file.

### Phase 1. Fix the criteria

- **DI-01 Criteria before the ideas.** Before reading the ideas, write the criteria: the need an idea must meet, the constraints it must respect, and originality and value as two separate ratings. Never pick an idea as the best without these criteria.
  - bad: "Idea B is the best overall."
  - good: "Idea B meets the need, respects both constraints, rates 2 of 5 on originality and 4 of 5 on value."

### Phase 2. Judge apart from the author

- **DI-02 A judge apart from the author.** A rating made in the context that produced an idea does not stand alone. Dispatch one fresh background agent as the judge through the Agent tool, and give it the need, the criteria and the ideas, each stripped of its author's assessment and rationale. The judge's brief names Read as the only tool the judge may use.
- **DI-03 Analysis before rating.** The judge writes its analysis of each idea before its rating: what is new against the closest known approach, and how the idea would work. Where several judges rate, each rates without seeing another's rating, and the session pools the ratings afterwards.

The judge returns, per idea, its analysis, its originality rating and its value rating.

The leading ideas are the few the judge rates highest on value, plus the one it rates highest on originality.

### Phase 3. Test before ranking

- **DI-04 Test before ranking.** For each leading idea, run the cheapest test that could fail it: a code run, a derivation a machine checks, a measurement, or one question to the person who holds the fact. Write the prediction and the result that would refute it before the run. Rank by the tested outcome. Read the trace of the test, its command, log and output, not a summary of it.
  - bad: "The parser rewrite should be faster; ranked first."
  - good: "Prediction: the rewrite parses the 40 MB fixture in under 2 s; refuted above 3 s. Run: 1.7 s, command and log attached. Ranked first."

Where no test is possible within the budget, mark the ranking as provisional and say which test would settle it.

### Phase 4. Diagnose before rejecting

- **DI-05 Diagnose before rejecting.** Do not reject a failed or flawed idea until its fault is placed. Look first in the test: reproduce the failure and check the test itself. Look next in one replaceable assumption: if replacing it leaves the core mechanism standing, replace it and keep the idea. Look last in the core mechanism: only a fault there rejects the idea.
  - bad: "The cache idea failed the latency test, so it is rejected."
  - good: "The latency test ran on a cold cache, so the fault was in the test; warm, it failed again. The eviction policy is one replaceable assumption; with it swapped, the idea goes to one more test."
- **DI-06 A critique names a fix.** Every objection to an idea names the smallest change that would remove it, or says that no such change exists.
  - bad: "The idea ignores offline users."
  - good: "The idea ignores offline users; a local queue that syncs on reconnect removes the objection."

### Phase 5. Repair

- **DI-10 The stop is set in advance.** Before the first repair of an idea, write the result that ends the attempts and the number of attempts allowed. Keep that number small, and treat a pass by an incomplete test as provisional.
  - bad: "Keep repairing until the benchmark passes."
  - good: "Three attempts; the idea is dropped if the third still misses the 2 s target by more than 10 %."
- **DI-07 Revise against the opposite standard.** Revise an idea the judge rates high on originality and low on value for feasibility before dropping it. Revise an idea rated high on value and low on originality for originality before accepting it. The ratings set only the direction of this one revision: the revised version takes the test of DI-04, and DI-08 chooses between it and the original.
- **DI-08 Repair on an outside signal.** Beyond the one revision of DI-07, revise an idea only on a signal from outside the reviser's own judgement: a test result, an execution, a verifier, or a person. Repair an idea whose test came close to passing; an idea far from passing gives way to a fresh idea. Keep every version with the signal that prompted it, and choose the best version of the whole chain, not the last. Without an outside signal, a fresh idea replaces the revision.
  - bad: "Version 3 reads better than version 2, so version 3 is kept."
  - good: "Version 2 missed the load target by 4 %; version 3 changes the batch size, passes the same test, and is kept beside versions 1 and 2."
- **DI-09 No verdict changes on doubt alone.** A challenge or a second reading that brings no new fact changes neither a verdict nor an idea. Name the new fact behind every change: a test result, a source, or a person's answer.
  - bad: "On reflection, idea C may not scale; rejected."
  - good: "The load test at 10,000 requests per second failed with queue overflow; idea C goes to diagnosis."

### Phase 6. Select and record

- **DI-11 Rejected ideas are kept.** A rejected idea stays in the verdicts file with the fault found, the test that showed it, and what would revive it. Mark an idea that met no test as untested, and claim no value for it.

Select the idea or ideas whose tested outcome best meets the need, and report each by the evidence behind it.

## Output

Write `<problem-slug>-verdicts.md` to the working directory. It opens with the need, the constraints and the criteria of Phase 1. Then one section per idea gives:

- the verdict: kept, repaired, or rejected;
- the test with its prediction, its refuting result and the result it gave, or the mark untested;
- the reason for the verdict;
- for a repaired idea, the versions DI-08 keeps and the version chosen;
- for a rejected idea, what DI-11 keeps and the place of the fault: the test, an assumption, or the core mechanism.

Close the reply with the selected idea, its test result, and the path of the verdicts file.

## Gotchas

- **DI-12 A model judge is lenient.** A model judge rates generously, and most generously the weakest work. A favourable rating alone decides nothing: an idea is kept on a test result, and a rating without one stays provisional.
- **DI-13 The winner's score overstates it.** The winning idea's score on the criterion it was chosen by is inflated by the choice itself. Before reporting the winner, score it once more on a test, data or a judge that played no part in the choice, and report that score.
- **DI-14 Rated novelty can reverse.** An idea rated novel before it is carried out can lose that rating once it is carried out. Use rated novelty only to break a tie between ideas whose tests came out alike.

The rules for changing this skill are in `maintenance/README.md`.
