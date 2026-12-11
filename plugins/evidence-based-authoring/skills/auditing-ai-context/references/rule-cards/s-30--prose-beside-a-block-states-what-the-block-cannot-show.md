---
title: The prose beside a code block, diagram or table states only what the block cannot show
rule_id: S-30
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# The prose beside a code block, diagram or table states only what the block cannot show

## Thesis
Beside a block — code, diagram, table — the prose states only what the block cannot show: the why, the trade-off, the cost of an error. A sentence that walks through what the block already shows is cut, and the block stays.

## Rationale
A reader who can read the block gains nothing from prose that walks through it again, and pays for reading it twice: over three experiments, as learners' expertise grew, the best instructional design moved from diagrams with physically integrated text to diagrams with the text eliminated. What a block cannot show is the reason behind it, the alternative it was weighed against, and what an error in it would cost; a sentence carrying one of these adds what the reader cannot get from the block.

## Example
```
bad:  [map of the route] Take Main Street, turn left at the bakery, then right at the park.
good: [map of the route] The bridge on this route closes at 22:00; after that, add ten minutes.
```

## Limits
Covers the sentences before or after a block that speak about it. A sentence that states the conclusion the block is evidence for, or names the row or node the conclusion turns on, says what the block cannot say for itself and stays. The block is kept in every case; the rule removes prose, never the block. Where the reader cannot read the block — a spoken channel, a notation new to him — the walk-through serves him and stays. The measurements are of learners, not of readers of technical answers, and they point both ways: experienced learners did best without the redundant text, while students who met unnecessary text describing a picture lost nothing reliable on a cloze test, so the cost to a knowledgeable reader is a transfer.

## Validator
For each fenced block, table or diagram, read the sentences that speak about it. For each sentence, ask whether the block already displays its content; flag a sentence that walks through rows, lines, steps or arrows the block shows. Keep a sentence that gives the reason, the trade-off, the cost of an error, or the conclusion the block supports. Validator question: does every sentence beside the block say something the block cannot show?

## Patch output
When auditing a target whose prose restates its block, emit one patch (`rule_id: S-30`, `location.section` + `line_hint`, `current` = the restating sentence, severity low) proposing the sentence deleted, or replaced by the reason, trade-off or cost the block cannot show, with the block unchanged. Whether the sentence only restates the block is a reading call, so set `proposed: null` and `needs_human: true`.
