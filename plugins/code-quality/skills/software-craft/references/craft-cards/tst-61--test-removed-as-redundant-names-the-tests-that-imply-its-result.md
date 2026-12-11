---
title: A test is removed as redundant only when the change names the remaining tests whose results imply its result
rule_id: TST-61
domain: tests
step: [design, test]
applies_to: [tests]
triggers: ['signal:test_file', '(?i)\b(redundant|duplicat\w*|superseded|already\s+covered|covered\s+(by|elsewhere))\b']
scope: base-compare
check_kind: semantic
severity_default: major
---

# A test is removed as redundant only when the change names the remaining tests whose results imply its result

## Thesis
A change that removes an existing test as redundant names the remaining tests whose results imply its result: whenever the removed test would fail, one of the named tests fails as well. Unchanged coverage after the removal does not show that the test was redundant.

## Rationale
A test is redundant when other tests' results imply its result: if a component test failing makes a system test fail, and a second system test failing makes it fail too, then with both of those passing the first system test is completely redundant, and its pass or failure creates no new feedback. Redundancy judged by coverage loses fault detection. On 1,478 real failed builds from 32 projects, suites reduced while keeping their coverage missed the faults of 21.3–26.1% of the builds under the most favourable mapping of failures to faults and of up to 52.2% under the least favourable one, and suites reduced while keeping their killed mutants still missed 10.5–13.1%. The traditional measures of reduction were not good predictors of that loss, which leaves a remover without a number to rely on.

## Example
```rust
bad:  // removed fn amount_rejects_negative(): "coverage unchanged, covered elsewhere"
      #[test]
      fn parse_amount_accepts_cents() { assert_eq!(parse_amount("1.25"), Ok(Amount(125))); }
good: // removed fn amount_rejects_negative(): implied by parse_amount_rejects_negative,
      // because parse_amount is the only constructor of Amount
      #[test]
      fn parse_amount_rejects_negative() { assert!(parse_amount("-1").is_err()); }
```

## Limits
A test deleted because the task removes or changes the behaviour it checks is not removed as redundant and is outside the rule. Some practitioners never delete a test at all; the rule allows a removal where the implication is named, and requires nothing more. A test moved or renamed with its checks unchanged is not removed.

## Validator
Open the test files at base and at head and list the tests the change removes, skips or disables. For each, read the change's description and comments for the tests named as implying its result, open those tests, and check that every way the removed test could fail also fails one of them. Validator question: **Does the change remove a test as redundant without naming remaining tests whose results imply its result, or name tests whose results do not imply it?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: TST-61`, severity major, `file`, `symbol`, `code` = the removed test's declaration line from the base, or the line that skips or disables it, quoted verbatim, `fix` = the test restored, or the removal stated with the remaining tests that imply its result, in the file's language, `rationale` = the failure of the removed test that no remaining test would show).
