---
title: The value that decides a fork in a diagram stands on the fork's edge, not in the prose beside the diagram
rule_id: S-39
applies_to_target: [answer, doc]
check_kind: mechanical
severity_default: low
---

# The value that decides a fork in a diagram stands on the fork's edge, not in the prose beside the diagram

## Thesis
In a diagram of a branching process, each edge out of a fork carries the condition or value that selects it: the value that decides a fork stands on its edge, not in the prose beside the diagram.

## Rationale
A reader following a diagram chooses his branch at the fork, and the edge is where he looks. A condition written in the prose makes him leave the diagram, find the sentence and match it back to an edge, at each fork. Words placed next to the part of a picture they describe beat words set apart from it: over 58 comparisons, text integrated with its picture gave learners a gain of g = 0.63.

## Example
```
bad:  [Raining?] --> [Umbrella]   [Raining?] --> [Sunglasses]   Take the umbrella if it rains.
good: [Raining?] --yes--> [Umbrella]   [Raining?] --no--> [Sunglasses]
```

## Limits
Covers diagrams that hold a fork: a decision, a branch, a state with two or more exits. A label too long for its edge stands on the edge in a short form, with a legend keyed by that label. The measurement is of learners reading text placed with or apart from a picture, never of edge labels in a character diagram, and no study compares a label on an arrow with one in a caption or a legend.

## Validator
Find every fork in the target's diagrams: a node with two or more outgoing edges. Check that each outgoing edge carries the value or condition that selects it. Flag a fork whose edges are bare, or labelled only in the prose or a caption. Validator question: can the reader choose a branch at every fork from the diagram alone?

## Patch output
When auditing a target whose fork leaves its deciding value off the edges, emit one patch (`rule_id: S-39`, `location.section` + `line_hint`, `current` = the fork's lines, `proposed` = the same lines with each edge labelled by the condition the prose states, severity low). Where the prose states no condition for an edge, set `proposed: null` and `needs_human: true`.
