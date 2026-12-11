---
title: A long-running test, or one that opens a network connection, database, file, subprocess, server or browser, carries the selection marker the project's runner filters on, so the routine run can exclude it and a deliberate run includes it
rule_id: TST-28
domain: tests
step: [test]
applies_to: [tests, build-config]
triggers: ['(?i)[\x22\x27\x60][\w./-]*(postgres|mysql|mariadb|mongo|redis|kafka|rabbitmq|localstack|elasticsearch|selenium)[\w./-]*:[\w.-]+[\x22\x27\x60]', 'signal:test_file']
scope: callers
check_kind: semantic
severity_default: minor
---

# A long-running test, or one that opens a network connection, database, file, subprocess, server or browser, carries the selection marker the project's runner filters on, so the routine run can exclude it and a deliberate run includes it

## Thesis
A time-consuming test (integration and other high-level tests tend to be slower than unit tests) carries the selection mechanism the project's test runner filters on: a registered marker or tag, a size attribute, a skip under the runner's short mode, an ignore attribute, or a place in a separate suite. The routine run can then deselect it, and a deliberate run includes it when there is time to wait for its results. A test that opens a network connection, database, file, subprocess, server or browser is not a small test and carries the same mark whatever its measured run time.

## Rationale
Test runners document this selection as a feature of their own. A short-mode flag tells long-running tests to shorten their run time, so that a sanity-check run does not spend time running exhaustive tests, and a test checks that mode and skips itself. An ignore attribute excludes time-consuming tests from most runs, one flag runs only the ignored tests, and another runs all tests whether ignored or not. A registered slow marker is deselected with a not-slow expression, tags filter test discovery and execution, and a size filter tests only targets of the listed sizes, with a minus sign excluding a size. Without the mark, excluding the time-consuming test means listing as arguments every test that should run instead. Controlling which tests run keeps the routine results quick to return, and splitting the suite into unit and integration parts helps keep build times manageable because high-level tests tend to be slower. In an observational study of test runs in the IDE, developers frequently selected a specific set of tests to run, in most cases one test, and those runs took a very short amount of time.

## Example
```python
bad:  def test_order_roundtrip():
          with PostgresContainer("postgres:16") as db:
              assert OrderRepo(db.get_connection_url()).roundtrip()
good: @pytest.mark.slow  # registered marker; routine run: -m "not slow"
      def test_order_roundtrip():
          with PostgresContainer("postgres:16") as db:
              assert OrderRepo(db.get_connection_url()).roundtrip()
```

## Limits
Splitting off the slow suite has a documented cost: when only the fast suite gates merges, code that breaks the build can be merged, so the slow suite's results need extra vigilance. Where the mechanism is off by default, as a short mode or a size filter is, the mark deselects nothing until the routine run passes the filter. The condition is run time or what the test opens: the mechanisms target long-running, time-consuming tests, and a test that opens a network connection, database, file, subprocess, server or browser needs the mark even where it runs as fast as the routine suite, so that the size the runner filters on states what the test opens. The rule claims only that a long test can be selected out: in the IDE study, fast tests did not correlate with more frequent test execution. Which pipeline runs each suite, and how often, is outside this rule.

## Validator
Grep the hunk for a test that opens a network connection, database, file, subprocess, server or browser, a container among them, and for a slow or size mark, a raised timeout or a duration note on its neighbours. Open the file and the project's test configuration (registered markers or tags, size attributes, short-mode skips, ignore attributes, separate suite directories or targets) and note which selection the project already uses. Trace whether the added test carries that mark or sits in the suite the routine run excludes; where the project has no mechanism yet, any one the runner documents answers. Count as needing the mark every test that opens a network connection, database, file, subprocess, server or browser, a container among them, and every test that the file or the project documents as slow, by a slow or size mark on its neighbours, a raised timeout, or a duration note. Validator question: **Does the hunk add a test that opens a network connection, database, file, subprocess, server or browser, or that the file or the project documents as slow, and that carries no selection mark the project's runner filters on and sits outside any suite the routine run already excludes?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: TST-28`, severity minor, `file`, `symbol`, `code` = the test's signature line and the line that opens the resource or documents the test as slow, `fix` = the test carrying the project's selection mark (a marker or tag, a size attribute, a short-mode skip, an ignore attribute) or moved into the suite the routine run excludes, in the file's language, `rationale` = names the resource the test opens or the slowness the project documents, and the runner's deselection the mark enables).
