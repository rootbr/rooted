---
title: A figure that ages is given as a magnitude, and an exact number is kept where it is the argument
rule_id: S-29
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# A figure that ages is given as a magnitude, and an exact number is kept where it is the argument

## Thesis
A figure that ages is given as a magnitude; an exact number is kept where it is the argument — a threshold, a measurement, the cost of an error.

## Rationale
A count that the next ordinary change moves — files in a directory, tests in a suite, open items — is wrong as soon as that change lands, and nothing in the text tells the reader that it went stale; a magnitude such as "over a thousand" stays true across every change that leaves its order in place. A threshold, a measured result and the cost of an error are the claim itself: rounding a threshold changes which cases it admits, and rounding a measurement changes what it can be compared with. A word standing in for such a number is read loosely: members of the public reading words of likelihood placed their best estimates within the intended range 59% of the time with the word alone and 82% with its numeric range beside it.

## Example
```
bad:  The town has 1,284 street lamps, and the bus waits a short while at each stop.
good: The town has over a thousand street lamps, and the bus waits 30 seconds at each stop.
```

## Limits
Covers a number stated in an answer or a document. A figure ages when the next ordinary change of its subject moves it; a figure tied in the text to a stated date, version or commit does not age. Kept exact: a threshold or limit, a measured result with its unit, the cost of an error. The measurement on words of likelihood is a transfer — lay readers interpreting probability words, not readers of a technical answer — and no measurement covers how often a stated count goes stale or what a stale count costs its reader.

## Validator
Find every number in the target. For each, ask whether the next ordinary change to its subject would make it wrong; flag an exact figure that ages where a magnitude carries the point. Then ask whether the number is the argument — a threshold, a measurement, the cost of an error; flag a rounding, a magnitude or a vague word standing where such a number belongs. Validator question: does each number keep the precision its role needs — rounded where it ages, exact where it is the argument?

## Patch output
When auditing a target whose number carries the wrong precision for its role, emit one patch (`rule_id: S-29`, `location.section` + `line_hint`, `current` = the sentence with the number, severity low) proposing the ageing figure as a magnitude, or the exact value where the argument needs it. The exact value is often absent from the target and the role of a number is a reading call, so set `proposed: null` and `needs_human: true`.
