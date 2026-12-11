---
title: The cases for one input follow its equivalence partitions, invalid ones included, and their boundaries, and a further example from a partition already covered is not added
rule_id: TST-57
domain: tests
step: [design, test]
applies_to: [tests]
triggers: ['signal:test_file', '@(ParameterizedTest|CsvSource|ValueSource)\b|pytest[.]mark[.]parametrize|\b(it|test|describe)[.]each\b|#\[(rstest|case)\b|\[\]struct\{']
scope: callers
check_kind: semantic
severity_default: minor
---

# The cases for one input follow its equivalence partitions, invalid ones included, and their boundaries, and a further example from a partition already covered is not added

## Thesis
For each input or output the change adds or alters, the test cases follow its equivalence partitions, the sets of values the code is expected to process the same way, invalid partitions included: one case per partition, plus cases at the boundary values of each ordered partition. A further example from a partition that a case already covers is not added, unless the design names a risk that calls for testing deeper than that.

## Rationale
If a test case that tests one value from an equivalence partition detects a defect, this defect should also be detected by test cases that test any other value from the same partition, so one test for each partition is sufficient. Boundary values are where developers are more likely to make errors: typical defects sit where implemented boundaries are misplaced to positions above or below their intended positions or are omitted altogether. A condition written `x == 10` where `x <= 10` was meant passes the two-value boundary cases 10 and 11 and fails the three-value case 9, so the stricter analysis takes both neighbours of a boundary. Branch coverage does not reach this: of 13 developers observed while testing, five reached 100% coverage and still missed the boundary that a conditional-boundary mutant showed a test could have caught.

## Example
```python
bad:  @pytest.mark.parametrize("qty", [150, 200, 250, 300])
      def test_bulk_discount(qty): assert discount(qty) == 0.1
good: @pytest.mark.parametrize("qty, expected", [
          (99, 0.0), (100, 0.1),  # boundary of the bulk partition
          (1, 0.0), (500, 0.1),   # one value inside each valid partition
      ])
      def test_discount(qty, expected): assert discount(qty) == expected
      def test_discount_rejects_non_positive_quantity():
          with pytest.raises(ValueError): discount(0)
```

## Limits
Partitions are identified with care: they can be found in inputs, outputs, configuration, internal values, time values and interface parameters, and with several parameters the simplest criterion takes each partition of each parameter at least once, without combinations. The empirical comparison of boundary values with random testing is contested: one study found boundary value analysis the more effective at finding faults, and an earlier study found random testing more effective. Inputs the change leaves untouched are outside the rule.

## Validator
Grep the hunk for added test cases and parameter tables. Open the code under test and list, for each input or output the change adds or alters, its partitions, invalid ones included, and the boundaries of its ordered partitions. Map each added case to its partition or boundary. Validator question: **Does the change leave a partition or a boundary of a changed input without a case, or add a case from a partition another case already covers while the design names no risk that calls for it?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: TST-57`, severity minor, `file`, `symbol`, `code` = the test or parameter table quoted verbatim from the diff, `fix` = the cases reduced or completed to one per partition, invalid partitions included, plus the boundary values, in the file's language, `rationale` = the partition or boundary left without a case, or the partition the extra case repeats).
