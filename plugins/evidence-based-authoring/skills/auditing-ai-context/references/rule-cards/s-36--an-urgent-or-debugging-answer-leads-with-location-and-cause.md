---
title: An urgent or debugging answer puts decoding speed first, leading with the location of the fault and its cause
rule_id: S-36
applies_to_target: [answer]
check_kind: semantic
severity_default: medium
---

# An urgent or debugging answer puts decoding speed first, leading with the location of the fault and its cause

## Thesis
In an urgent or debugging answer, decoding speed comes first: the location and its cause lead, in the form path:line → cause, ahead of any account of how they were found.

## Rationale
The reader of a debugging answer acts on the location: a location written as path:line opens the file at its line in one step, and the cause beside it tells him what to look for there. An account of the investigation placed first makes him read the search before he reaches the finding, at the moment he can least afford the time.

## Example
```
bad:  After checking the fuse box and every outlet, I found that the kettle trips the breaker.
good: Kettle → trips the kitchen breaker (frayed cord at the plug); unplug it before resetting.
```

## Limits
Covers an answer whose reader is fixing a failure now or asked why something fails. A report written afterwards for a reader who was not debugging is outside. Where no location is known, the cause leads; where several faults are found, each leads its own line. No measurement covers the rule; it is a house convention.

## Validator
Decide whether the answer is urgent or a debugging answer: the request reports a failure, an error or a broken build, or asks why something fails. Read the opening line. Flag an opening that narrates the investigation, restates the symptom or sets context before the location and the cause. Validator question: does the first line tell the reader where the fault is and why it fails?

## Patch output
When auditing an urgent or debugging answer whose opening withholds the location and cause, emit one patch (`rule_id: S-36`, `location.section` + `line_hint`, `current` = the opening, severity medium) proposing an opening of the form path:line → cause. Whether the answer is urgent, and which location is the fault, are reading calls, so set `proposed: null` and `needs_human: true`.
