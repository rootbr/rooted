---
title: Expensive set-up such as a process, a server or a DOM environment starts once per worker and is reset between tests rather than started for each test
rule_id: TST-65
domain: tests
step: [design, test]
applies_to: [tests, build-config]
triggers: ['\b(beforeEach|setUp|setup_method)\b|@(BeforeEach|Before)\b|@pytest[.]fixture\b', '\b(subprocess[.](Popen|run)|ProcessBuilder|exec[.]Command|Command::new|chromium[.]launch|launch_server)\(|\bnew\s+JSDOM\(', '(?i)@(vitest|jest)-environment\s+(jsdom|happy-dom)|\b(isolate|forkCount|reuseForks|forkEvery)\b']
scope: file
check_kind: semantic
severity_default: minor
---

# Expensive set-up such as a process, a server or a DOM environment starts once per worker and is reset between tests rather than started for each test

## Thesis
Set-up that is expensive to start, such as a process, a server, a browser or a DOM environment, starts once per test worker and is reset or kept unchanged between the tests that share it, rather than started again for each test or each test file.

## Rationale
In test suites that have very fast tests, the testing time can be easily dominated by the set-up and tear-down time of creating new processes. Running each test in its own process added 618% to suite time on average across 20 projects, 4,153% for a suite whose tests took about 0.15 s each and 3% for one whose tests took about 20 s each. A DOM environment is expensive to create: roughly 200–500 ms per import for one emulator and 90–200 ms for another, plus the time to construct the window, and with an isolating pool, the default, that cost is paid for every test file. Parallel runners start one worker per core, and set-up scoped to the session runs once in each worker, not once per test.

## Example
```python
bad:  @pytest.fixture
      def server():
          proc = start_server(port=0); yield proc; proc.stop()
good: @pytest.fixture(scope="session")
      def server():
          proc = start_server(port=0); yield proc; proc.stop()
      @pytest.fixture(autouse=True)
      def clean_server(server):
          server.reset(); yield
```

## Limits
Sharing a started resource has a cost of its own: tests sharing one environment must not depend on a clean window or module state, and a shared fixture taken as the cure for slowness invites erratic tests, so the reset between tests is part of the rule. A test that changes state the reset cannot restore starts its own instance. Session-scoped set-up runs once in every worker, so set-up that must run once per whole run needs the runner's own mechanism for it.

## Validator
Grep the hunk for per-test set-up hooks and fixtures, and for calls that start a process, a server, a browser or a DOM environment. Open the test file and the runner's configuration, and trace how often each such start runs: once per test, once per file, or once per worker. Check that a shared instance is reset or left unchanged between the tests that use it. Validator question: **Does a test file the change adds or edits start a process, a server, a browser or a DOM environment for each test or each file where one instance per worker, reset between tests, would serve the same tests?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: TST-65`, severity minor, `file`, `symbol`, `code` = the set-up line that starts the resource quoted verbatim from the diff, `fix` = the resource started once per worker with a reset between tests, in the file's language, `rationale` = the start-up cost paid per test or per file and the number of tests that pay it).
