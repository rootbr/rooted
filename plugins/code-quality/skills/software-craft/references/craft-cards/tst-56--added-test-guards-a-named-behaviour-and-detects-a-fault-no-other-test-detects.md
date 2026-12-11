---
title: A test a change adds guards a named behaviour or failure path of the change and fails on a fault that no other test of the suite detects
rule_id: TST-56
domain: tests
step: [design, test]
applies_to: [tests]
triggers: ['signal:test_file', '@(Test|ParameterizedTest)\b|#\[(tokio::)?test\]|\bfunc\s+Test\w*\(|\bdef\s+test\w*\(|\b(it|test)\(\s*["''`]']
scope: callers
check_kind: semantic
severity_default: minor
---

# A test a change adds guards a named behaviour or failure path of the change and fails on a fault that no other test of the suite detects

## Thesis
Each test a change adds names the behaviour the change adds or alters, or the failure path it introduces (an error return, an exception, a timeout, a rejected input), that the test guards. Each such test fails on a fault that every other test of the suite lets pass: the revision before the change, a named condition of the change inverted, or a named boundary shifted. A test that only raises coverage, or only repeats what another test already detects, is not added.

## Rationale
Mutants are small artificial faults placed in the code. At one large company, mutants were coupled with 70% of 1,502 high-priority bugs, a live mutant standing on the bug-introducing change, and each bug-introducing change was covered by the existing tests, suggesting that code coverage had exhausted its usefulness. Among 571 generated tests that each killed a mutant no earlier test killed, 49% (277) added no line coverage, so judging tests solely on the coverage they add would have wrongly discarded half of the tests that detect something new. On 500 benchmark tasks, telling coding agents to write more or fewer test files changed no model's resolved-task total significantly (0–13 of 500), while token use changed by up to half. A test earns its place by the fault it detects, not by the lines it executes or by the count of tests.

## Example
```go
bad:  func TestOrderService(t *testing.T) {
          s := NewOrderService(store)
          _, _ = s.Place(Order{Lines: lines})
      }
good: // guards: rejected input, an order without lines; fails if the empty check is inverted
      func TestPlaceRejectsOrderWithoutLines(t *testing.T) {
          if _, err := NewOrderService(store).Place(Order{}); !errors.Is(err, ErrEmptyOrder) {
              t.Fatalf("Place(Order{}) error = %v, want ErrEmptyOrder", err)
          }
      }
```

## Limits
A test that reproduces a reported bug and fails on the revision before the fix meets the rule. The rule reads each added test against the change and caps no count of tests: one change needs thirty cases and another needs one. Running a mutation tool on the changed lines, where the project has one, is an alternative way to name the fault a test detects; a coverage percentage alone names none. Tests that existed before the change are outside the rule.

## Validator
Grep the hunk for test declarations the change adds. Open the change's production hunks and list the behaviours it adds or alters and the failure paths it introduces. For each added test, name the behaviour or failure path it guards and the fault it fails on, then open the other tests that reach the same code and check whether one of them already fails on that fault. Validator question: **Does the change add a test that guards no behaviour or failure path the change adds or alters, or whose every fault another test of the suite already detects?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: TST-56`, severity minor, `file`, `symbol`, `code` = the added test's declaration line quoted verbatim from the diff, `fix` = the test removed, or rewritten so that it guards a named behaviour or failure path and fails on a fault no other test detects, in the file's language, `rationale` = which behaviour or failure path the test fails to name, or which existing test already detects its fault).
