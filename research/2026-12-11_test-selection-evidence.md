# Which tests a change needs, how fast they run, and when they run

A change needs one test for each behaviour it adds or alters and one for each failure path it introduces. Each such test earns its place by failing on a fault that no other test catches. It runs in milliseconds because it reads no real clock and starts no browser, server or process. It runs again only when its inputs have changed. Covering new lines is not what earns a test its place: tests are judged by the faults they detect, and the number of tests predicts neither their value nor their cost.

This report synthesises five research notes written in parallel on 2026-12-11. Each note quotes its sources with locators, and each finding below names the note and the finding id that carry it. The criteria at the end are candidates. None is admitted to a skill yet: each one goes through `/scientific-method` before it becomes a card or a line of the developer agent's prompt.

| Note | Question |
|--|--|
| `test-selection/q1-fault-detecting-properties.md` | Which properties of a test predict that it detects real faults |
| `test-selection/q2-selection-criteria.md` | Which criteria established sources give for choosing tests, and what not to test |
| `test-selection/q3-fast-parallel-tests.md` | What makes tests slow, and how tests stay fast and parallel |
| `test-selection/q4-when-to-run.md` | Which tests run when during development, and how safe selection is |
| `test-selection/q5-llm-written-tests.md` | What is known about tests written by LLMs and coding agents |

The study replaces a numeric cap on test count. A cap is blind to the task: one change needs thirty cases and another needs one. The owner rejected the cap and asked for criteria instead.

## What the evidence shows

### Faults detected predict a test's value; size and coverage do not

The strongest single result is fault-based. Mutants are small artificial faults. Detecting them predicted detecting 357 real faults independently of statement coverage, and mutants were coupled with 73% of those faults (Just et al., FSE 2014; q1 F6, q2 F24). At Google, 70% of 1,502 high-priority bugs had a live mutant on the change that introduced them, on code the existing tests already covered (Petrović et al., 2021; q1 F8, q2 F25). A test therefore earns its place by killing a fault that the suite without it lets pass, not by executing a line.

Coverage measures what ran, not what was checked. With suite size controlled, its correlation with fault detection falls to low or moderate, and to about zero in some projects (Inozemtseva and Holmes, ICSE 2014; q1 F1). One cross-project study disagrees (q1 F2). Covered methods whose bodies can be emptied without any test failing make up 9% of methods across 21 projects (q1 F13). Among the tests at Meta that killed a mutant no earlier test killed, 49% (277 of 571) added no line coverage (ACH, FSE 2025; q5 F4). A filter that demands new coverage would have discarded half of the tests that detect something new.

Test count predicts neither value nor cost (q1 F3). For 101,123 LLM-generated tests from 11 models, suite size barely predicted mutant detection (q1 F15). An earlier claim that assertion count correlates strongly with effectiveness comes from a random-subset method, which inflates such correlations by 0.21–0.39 Kendall τb (q1 F11).

Not every surviving mutant deserves a test. Google's developers first judged 85% of reported mutants unproductive, for example a collection's capacity, a log text or a timeout (q1 F9, q2 F15). A test written to kill one of these pins the implementation and fails on harmless changes.

### Agents gain nothing from writing more tests, and lose time

On SWE-bench Verified, four models were told to write more test files or fewer. No model's resolution total changed significantly: totals moved by 0–13 of 500 tasks. Input tokens fell by up to 49% when test writing was discouraged (Chen et al., arXiv 2602.07900 v3; q5 F14). The 95% intervals still allow drops of a few points, so the result shows no gain from volume, not proven equivalence. The agents' test files held far more print statements than assertions.

Running the *right* tests does help. Give an agent about ten existing tests relevant to the issue instead of the full suite of about 9,000–11,800 tests, and test time falls from 23 min 49 s to 52 s. Resolution also rises by 8–12.9% relative (TestPrune, FSE 2026; q5 F19). Keeping only the patches whose generated tests fail before the fix and pass after it doubled SWE-agent's precision to 47.8% (q5 F18). The useful signal is a test that fails before the change and passes after it.

LLM-written oracles tend to assert what the code does, not what it should do. Tests generated from buggy code assert the bug (q1 F15, q5 F6). Repair loops rewrite expected values to match observed output (q5 F8).

Vendor guidance for the models this repository runs points the same way:

- **Claude Opus 5.** Anthropic's guide says the model verifies its own work unprompted. It says explicit verification instructions "cause over-verification on Claude Opus 5, and removing them reduces wasted tokens with no loss in quality", and that this applies to "legacy harness scaffolding that adds separate verification steps" (q5 F25; § "Task scope and over-verification").
- **Claude Fable 5.2.** Its guide says `xhigh` "raised scores slightly on Anthropic's internal coding evaluations and used many more tokens". It asks for an effort sweep rather than a setting carried over from an earlier model (§ "Calibrate effort").
- **Claude Code.** Anthropic's guidance warns that fixing every review finding produces "tests for cases that can't happen" (q5 F24).

None of these claims comes with published measurements.

### Slowness and flakiness share their mechanisms: real time and heavy start-up

Asynchronous waiting is the leading root cause of fixed flaky tests: 74 of 161, or 45% (Luo et al., FSE 2014; q3 F14). About a third of those enforce order with a time delay. Developers overestimate such delays, so the tests are slow and still fail now and then. Under CPU contention the same timing assumptions break: 283 of 608 flaky tests in 52 projects changed failure rate with the resources available (q3 F16).

At Google, 14% of large tests were flaky against 0.5% of small ones. Binary size and memory predicted flakiness better than the tool did, WebDriver included (q1 F22). Unit and integration tests in 17 Java projects showed no significant difference in which of five defect types they caught (q1 F26). A larger test buys more flakiness, not different detection.

Start-up dominates fast tests. Running each test in its own JVM added 618% to suite time on average across 20 projects, and 4,153% where tests took about 0.15 s each (Bell and Kaiser, ICSE 2014; q3 F18). Vitest documents 200–500 ms per jsdom import (q3 F19). jsdom implements neither `HTMLMediaElement.play`/`pause`, nor layout, nor navigation (q3 F25). Media logic must therefore move into plain functions that a synchronous test calls, with real playback left to one thin end-to-end check.

The sources' speed figures are practitioner and tool figures, not measurements:

| Figure | Whose |
|--|--|
| 0.1 s is a slow unit test | Feathers, *Working Effectively with Legacy Code*, relayed through a publisher extract (q3) |
| under 100 ms for a small test | *How Google Tests Software*, relayed through a review (q3) |
| a TDD suite under 10 s | Seemann (q3) |
| "slow" flagged at 75 ms / 300 ms / 5 s | Mocha / Vitest / Jest defaults (q3) |
| 60 / 300 / 900 / 3600 s | Bazel timeouts: kill limits, not goals (q3 F5) |
| median test run 0.42–0.47 s | IDE field data of 2,443 developers (Beller et al., TSE 2019; q3) |

The owner's norm is a decision, not a finding: a test runs in milliseconds, and a whole suite runs in parallel in a few seconds even for a large project. Tens of seconds are an exception that needs a stated reason. The norm sits at the strict end of the sources' figures and contradicts none of them.

On whether feedback time changes behaviour, the evidence points both ways. In a controlled experiment, continuous background testing tripled on-time completion (Saff and Ernst, ISSTA 2004, 22 and 17 participants; q3). A blind Google experiment reportedly found that builds a few seconds faster changed behaviour within three months, with no threshold below which speed stopped mattering; that paper was relayed, not opened (q3). Against this, IDE field data show that test duration did not predict how often developers ran tests, though nearly all observed runs were under 5 s (q3).

### Rerunning a green suite checks almost nothing; selection is close to safe

A repeated passing run is a weak stability check. Across 876,186 Python tests, each run 400 times, ten reruns find at most 33% of non-order-dependent flaky tests and 54% of order-dependent ones. A 95% confidence that a passing test is not flaky takes about 170 reruns (Gruber et al., ICST 2021; q4 F26). A rerun pays off after a failure: one to five reruns of the failing test settle flakiness in 82–95% of cases, and a fresh process matters more than the count (q4 F27, F29, F30). Meta retries failing executions and states that it does not retry passing ones (q4 F30). Tests added or modified in a change are where 75–85% of flaky tests originate, so deliberate repetition belongs there (q4 F31).

Dependency-based selection is close to safe when the tool sees every dependency. In 935 replayed CI jobs, 38 of the 39 failures that selection skipped were flaky, and no genuine failure was missed (Shi, Zhao, Marinov, ISSRE 2019; q4 F3). That sample is small. Selection is unsafe where a dependency is invisible: data files, configuration, reflection and dynamic imports (q4 F4, F15, F20, F21). Three Java selection tools held 27 bugs between them (q4 F4). Selection by judgement is the least safe form: developers who picked tests by hand missed an affected test in 74% of 450 sessions (q4 F6). On suites that run in a few seconds, selection tools took longer than running everything (q4 F1, F2).

### What established sources say not to test

The sources share a list of exclusions (q2 F8–F15, F29–F31):

- code without decision logic: accessors, constructors that only assign, one-line delegates, logging;
- private methods, and implementation-detail classes reachable through the public API;
- the order of calls between the system's own classes;
- the framework's own behaviour, as distinct from the project's use of it;
- at a higher test level, edge cases that a lower-level test already checks.

This rests on Khorikov's classification of code, Software Engineering at Google, and Vocke and Fowler's test pyramid. These are formulations; the measured part is Google's mutant data above. A survey of 261 practitioners contests the trivial-code exclusion: most agree with "test even the simplest things", average 3.89 of 5 (Kochhar et al., ICSE-SEIP 2019; q2 F18). The survey measures belief, not effect on defects.

Deleting tests needs the same discipline as adding them. On 1,478 real failed CI builds, suites reduced to keep coverage missed 21.3–26.1% of the builds under the most favourable failure-to-fault mapping, and up to 52.2% under the least favourable one. Mutant-based reduction missed 10.5–13.1% (Shi et al., ISSTA 2018; q1 F17, q2 F33).

## Candidate criteria

Each criterion can be checked on a design brief, a diff, a test run or the agent's transcript, and none caps a count. Kind follows the method of this repository:

- **claim**: rests on the findings named;
- **norm**: rests on a published formulation;
- **decision**: rests on the owner's choice;
- **synthesis**: joins two findings in a way no source states.

### A. Which tests a change needs

- **A1.** Every behaviour the change adds or alters, and every failure path it introduces (an error return, an exception, a timeout, a rejected input), has a test that fails when that behaviour breaks. A bug fix carries the test that reproduces the bug and failed before the fix. *Claim; q2 R1, R9; q5 R1; q5 F18.*
- **A2.** Each test the design brief lists names the behaviour or failure path it guards. A test that names neither is not written. *Norm; q2 R2; q5 R13.*
- **A3.** A new test earns its place by detecting a fault no other test detects. Such a fault can be the revision before the change, an inverted condition or a shifted boundary, or a productive mutant of the changed code. A test that only raises coverage, or only repeats what another test already detects, is not added. *Claim; q1 R2; q5 R2; q1 F8; q5 F4, F14.*
- **A4.** The number of cases for an input follows its equivalence partitions, invalid ones included, and their boundaries. A further example from a partition that is already covered is not added. Testing deeper than that needs a risk the brief names. *Norm; q2 R7, R10. The empirical comparison of boundary values with random testing is relayed only (q2 F19–F22).*
- **A5.** Every expected value comes from the specification, the issue or the caller's contract, never from running the changed code. *Claim; q1 R4; q5 R5; q1 F15; q5 F6, F8.*

### B. When the tests are enough

- **B1.** A diff is sufficiently tested when, for each changed condition, a named test fails if that condition is inverted or its boundary shifted. Where the project has a mutation tool, running it on the diff's lines is the alternative check. A coverage percentage alone establishes nothing. *Claim; q2 R8; q1 R1, R5, R6. Naming the test in place of running mutants by hand is a synthesis: q1 F9 shows that most raw mutants are unproductive, so the agent's own mutation runs cost more than they reveal.*

### C. What is not tested

- **C1.** No dedicated test is written for code without decision logic, a private method, an implementation-detail class reachable through the public API, the order of calls between the system's own classes, or framework or library behaviour. *Norm; q2 R3–R6; q5 R8. Contested by q2 F18.*
- **C2.** No test is written to kill an unproductive mutant: a value the specification leaves open, such as a capacity, a log text or a timeout constant. *Claim; q1 R3; q1 F9.*
- **C3.** A higher-level test covers only what lower-level tests cannot reach. An edge case already asserted lower down is not repeated higher up. *Norm; q2 R11.*
- **C4.** A refactoring adds no test and edits no assertion. The one exception is a changed line that no test executes, which gets a test pinning the present behaviour before the change. *Norm; q2 R9; q5 R3.*
- **C5.** An existing test is removed as redundant only when the remover names the tests whose results imply its result. Unchanged coverage does not show redundancy. *Claim; q2 R13; q1 R12; q1 F17.*

### D. How a test stays fast and parallel

- **D1.** A test reads no real clock. It advances a fake or virtual clock that the code under test receives as a dependency. A `sleep` or any other fixed-duration wait added to a test is a finding. *Claim; q3 R1, R2; q1 R10; q3 F14, F16.*
- **D2.** Logic inside browser, media, thread or framework code lives in plain functions that a synchronous test calls (the humble object pattern). A real browser, real media or real elapsed time appears at most once per user-visible path, as a thin end-to-end check. That check carries the slow marker and stays out of the run after each change. *Claim; q3 R4, R5; q1 R8; q2 R12; q5 R14; q1 F22, F26; q3 F25.*
- **D3.** A small test opens no network connection, database, file, subprocess, server or browser. A test that opens one carries the size marker the runner filters on. *Norm; q3 R6.*
- **D4.** Every test can run at the same time as any other. It creates its own temporary files, ports and data, and changes no process-global state unless it declares the runner's lock. The suite passes in the runner's parallel mode. *Norm; q3 R11.*
- **D5.** Expensive set-up, such as a process, a server or a DOM environment, starts once per worker, not once per test. *Claim; q3 R12; q3 F18, F19.*
- **D6.** A small test runs in milliseconds, and the run after each change finishes in parallel within seconds. A test over the threshold is reported with the mechanism that makes it slow (start-up, I/O, a real wait, a large fixture), and it is fixed at that cause or moved to the slow tier. *Decision of the owner for the figures; norm for reporting the mechanism (q3 R7–R9).*

### E. When tests run

- **E1.** After a code edit, the agent runs the tests that depend on the edited files. It finds them through a dependency-aware runner or, where none is configured, through the test files that import the edited module. A suite that finishes within seconds may run whole. *Claim; q4 R1, R11; q5 R11; q4 F1–F3; q5 F19.*
- **E2.** The whole suite runs once, after the last code edit and before the report. It runs again only after a further code edit. *Claim; q4 R2.*
- **E3.** No test command is repeated on unchanged inputs after it passed. *Claim; q4 R3; q5 R12; q4 F26, F28.*
- **E4.** An edit to comments, docstrings or documentation alone runs no tests, unless the project collects doctests or a test reads the edited file. *Claim; q4 R4.*
- **E5.** An edit to configuration, data files, build files, lockfiles or modules reached dynamically runs the whole suite, because selection cannot see those dependencies. *Claim; q4 R5; q4 F4, F20, F21.*
- **E6.** After a failure, the agent reruns only the failing tests, one to three times in a fresh process, before it edits code. A failure that then passes is reported as flaky, with the test's id. *Claim; q4 R6; q4 F27, F29, F30.*
- **E7.** Deliberate repetition to expose flakiness applies only to tests the change added or modified that wait on asynchronous work or touch processes or I/O. A test that meets D1–D4 is deterministic by construction and is not repeated. *Synthesis of q4 R9 and q1 R9 with D1–D4; q4 F31.*

### F. Agent-specific

- **F1.** The agent loosens, skips, deletes or rewrites an existing test only where the task says the old behaviour is wrong. It reports a test it believes incorrect rather than working around it. *Claim; q5 R6, R7.*
- **F2.** A kept test asserts on an output or a state. A scratch script that prints values for inspection stays outside the suite. *Claim; q5 R4, R13; q5 F14.*
- **F3.** A completion claim cites the commands run and their output, and those commands run the tests that execute the change. *Norm; q5 R15.*
- **F4.** The agent's prompt names the concrete pass/fail check for the task. It carries no generic instruction to verify, re-verify or double-check, and no separate verification step for the model to perform on its own work. The effort level is set by a sweep on the target model, not carried over. *Norm, vendor documentation without published measurements; q5 R16; q5 F24, F25; the Fable 5.2 guide.*

## What the developer agent's definition leaves open

The `code-quality:software-developer` agent has no rule for A, B, C or E. Its design dispatch lists tests in the brief's `## Tests` section without stating which criterion each test meets, and the brief gate checks only the section's shape. Step 5 of its build dispatch says to add the brief's tests and "run them together with the project's existing checks … keep the build green". That sentence leaves it open which tests run after which edit, and how often. The 106 cards of the `test` step in `software-craft` govern how a test is written: a real dependency, exact values, properties, fuzzing. None states when a test is needed, how fast it must run, or when it runs.

The definition also adds a verification step of its own. Step 6 of the build dispatch opens every card the pre-pass names and applies its validator to the agent's own diff, before an independent review runs the same cards. This is the scaffolding the Opus 5 guide advises removing. The design dispatch runs at `xhigh`, a setting the Fable 5.2 guide reserves for work "where you've measured a gain".

## Where the sources disagree

- **Trivial code.** Khorikov and Google exclude it from testing, while surveyed practitioners lean towards testing it (q2 F18). C1 follows the exclusion because only the exclusion has measured support (q1 F9).
- **Coverage and effectiveness.** Most studies find a weak link once size is controlled (q1 F1). One cross-project study finds a stronger one (q1 F2).
- **Writing tests in agent runs.** Volume does not help (q5 F14). A targeted fail-before, pass-after test does (q5 F18, F19), and one vendor reports that end-to-end browser testing greatly improved a long-running agent on Claude Opus 4.5 (q5 F26). F26 concerns verifying whole features in a long run, not the test volume of one change.
- **Repeating new tests.** q1 R9 asks for repeated runs of every new test, while q4 R3 forbids repeated green runs. E7 reconciles them by limiting repetition to tests that can flake.

## Open questions

- No source measures the effect of the owner's millisecond norm on defects found. Its support is the shared mechanism of slowness and flakiness (q3 F14, q1 F22), not a speed experiment.
- For risk-based test selection only definitions and qualitative case studies were found (q2 F16, F27, F28).
- The Google build-latency experiment, Herzig et al. (Microsoft, ICSE 2015), and Rothermel and Wong on suite reduction were not opened. Each note's "Not opened" section names what was tried.
- Whether criteria A–F shorten the developer agent's runs without letting more defects through is untested. It is the hypothesis to register before any of them enters the prompt. The test: build from the same design briefs with and without the criteria, then compare wall-clock time, tests added, and findings the review confirms.
