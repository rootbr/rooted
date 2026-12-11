---
title: Prose is written for its target reader, omitting what that reader decodes himself and keeping what he cannot reconstruct
rule_id: S-27
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: medium
---

# Prose is written for its target reader, omitting what that reader decodes himself and keeping what he cannot reconstruct

## Thesis
Prose is written for its target reader and matched to what that reader already holds; an artifact written for someone other than the person who asked for it is calibrated on its own reader. It omits what the reader decodes himself — a known term, an obvious step — and keeps what he cannot reconstruct. Brevity and clarity both follow from that one setting rather than trading off against each other. Where the meaning is dense the precision costs words, and protecting load-bearing text outranks cutting them.

## Rationale
The help one reader needs is a cost to another. Over 60 experiments with 5,924 participants, instruction with high assistance raised the learning of learners with low prior knowledge (d = 0.505, 95% CI 0.260 to 0.750) and lowered that of learners with high prior knowledge (d = −0.428, 95% CI −0.647 to −0.209), so no one version of a text serves both: a step spelled out for the first is a step the second must read past. A text set for its one reader is short where he already holds the matter and full where he does not, so length and clarity stop pulling against each other.

## Example
```
bad:  To a chef: "Sear the steak — searing means browning the surface in a very hot pan — first."
good: To a chef: "Sear the steak first."  To a first-time cook: "Brown the steak in a very hot pan first."
```

## Limits
Covers the amount of definition, explanation and step-by-step support a text gives against what its stated reader holds. Where the target names no reader, the person who asked is the reader, and where his knowledge of a piece is unclear, its support stays. The measurements are of learners in instruction, from primary school to higher education, never of a professional reading a technical answer, so applying them to an answer is a transfer; whether a single restated sentence costs a knowledgeable reader anything is untested.

## Validator
Establish the target's reader from the request, the addressee or the target's own stated audience. Read each definition, gloss, spelled-out step and background passage, and ask whether that reader already holds it; flag one he holds. Read each step the text leaves out, and ask whether that reader can rebuild it; flag a gap he cannot bridge. Validator question: does every passage of support match what this reader holds — none he would read past, none missing that he cannot rebuild?

## Patch output
When auditing a target whose support is set for a reader other than its own, emit one patch (`rule_id: S-27`, `location.section` + `line_hint`, `current` = the passage, severity medium) proposing the passage cut to what the reader lacks or filled with the step he cannot rebuild. What the reader already holds is a reading call, so set `proposed: null` and `needs_human: true`.
