---
title: An expected value in a test comes from the specification, the issue or the caller's contract and never from the output of the code under change
rule_id: TST-58
domain: tests
step: [design, test]
applies_to: [tests]
triggers: ['\b(assert\w*|expect|require[.]\w+)\s*[(!]|\bt[.](Error|Errorf|Fatal|Fatalf)\(|[.]to(Be|Equal|StrictEqual)\w*\(', '(?i)\b(want|expected|golden|snapshot)\w*\s*[:=]|[.]toMatch(Inline)?Snapshot\(']
scope: base-compare
check_kind: semantic
severity_default: major
---

# An expected value in a test comes from the specification, the issue or the caller's contract and never from the output of the code under change

## Thesis
Every expected value in a test the change adds or edits, whether a literal, a golden file or a snapshot, traces to the specification, the issue or the caller's contract. It is never obtained by running the code under change and copying its output, and an expected value rewritten after a failing run names the source that makes the new value right.

## Rationale
A test whose expected value was obtained by running the code under change shows that the code is consistent with itself, not that it is correct. Language models given buggy code can be misled by the buggy implementation and generate tests that assert the erroneous behavior of the buggy code rather than the intended behavior; over 101,123 generated tests, coverage then stopped indicating whether the tests detect the bug. In a controlled comparison over 24 repositories, models were more likely to generate test oracles that capture the actual program behaviour than the expected one. A generation loop that repairs failing tests updated the expected value in an assertion as per the assertion error message, so the repaired test asserts whatever the code returned.

## Example
```rust
bad:  #[test]
      fn total_includes_vat() {
          assert_eq!(total(100, Region::De), 118); // value printed by a run of total()
      }
good: #[test]
      fn total_includes_vat() {
          assert_eq!(total(100, Region::De), 119); // spec: VAT in DE is 19 %
      }
```

## Limits
A test that pins the present behaviour of a line no test executes, written before a refactoring of that line, takes the present output on purpose, and is outside the rule. A value that the specification leaves open is not asserted at all, so it needs no source. An expected value copied from the issue's reproduction, such as the output a reporter expected and did not get, traces to the issue and meets the rule.

## Validator
Grep the hunk for assertions, expected-value assignments, golden files and snapshots the change adds or edits. Open the test at base and at head, and for each new or changed expected value find its source in the specification, the issue, a documented contract or a comment naming one. Check whether a rewritten value equals the actual value of a failing run, and whether a golden file or snapshot was written by running the code under change with no source behind its content. Validator question: **Does a test the change adds or edits hold an expected value that traces to no specification, issue or caller's contract but to the output of the code under change?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: TST-58`, severity major, `file`, `symbol`, `code` = the assertion or expected-value line quoted verbatim from the diff, `fix` = the expected value taken from the named specification, issue or contract, in the file's language, `rationale` = where the value came from and which source should have fixed it).
