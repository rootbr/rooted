---
title: A magnitude row carries its printed number
rule_id: S-21
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: medium
---

# A magnitude row carries its printed number

## Thesis
Every row of a bar block prints the value it encodes, on the same row as the bar. The drawn length carries the comparison between rows; the digits carry the quantity.

## Rationale
Reading a quantity off a bar draws in part on a length judgment — on an ordinary bar chart position along a common scale is the primary task, and length probably also plays a role — and a length is judged less accurately than a position along a common scale. Measured over 51 usable subjects on five bar-chart forms, the lengths being those of divided-bar segments, "the average errors for length judgments are 40%-250% larger than those for position judgments", and gross errors concentrate on the length judgments at 5.3 times the position rate. A printed number is read rather than judged, so the reader states the row's value without the length judgment, while the bar keeps the at-a-glance ranking it is good at. The digits serve the value and not every comparison: over 60 adults reading rendered bar charts, printed labels lowered the error of picking out the bars whose values fall within a range, and left unchanged the error of stating one bar as a percentage of another.

## Example
```
bad:  rent   ▆▆▆▆▆▆
good: rent   ▆▆▆▆▆▆  1,240 €
```

## Limits
The six-rank ordering of perceptual tasks that places length below position is hypothesized, not measured: it is offered as "an ordering of the 10 elementary perceptual tasks on the basis of the accuracy with which people can extract quantitative information by using them", and only position against length and position against angle were ever put in front of a subject, on bar and pie charts, 51 usable subjects each. The guideline drawn from that ordering — "Graphs should employ elementary tasks as high in the ordering as possible" — is bounded where it is stated: "The ordering of the perceptual tasks does not provide a complete prescription for how to make a graph", and is to be "used with judgment". A row that encodes no magnitude — a label, a status, a category — has no number to print and is out of scope. The scale the bars are drawn on is out of scope too, and the printed number does not repair it: in one test 25 readers who reported the plotted values accurately still judged a difference more severe the higher the axis began.

## Validator
Find every fenced block whose rows carry bar glyphs — the lower eighths `▁▂▃▄▅▆▇█` of a vertical bar or the left eighths `▏▎▍▌▋▊▉` that end a horizontal one — or a repeated fill character standing for a quantity. For each such row, check whether a digit appears on the same row. Flag a row whose magnitude reaches the reader only as drawn length. Validator question: can the reader state this row's value without measuring its bar?

## Patch output
When auditing a target whose magnitude row draws a bar with no printed value, emit one patch (`rule_id: S-21`, `location.section` + `line_hint`, severity medium) proposing that the value be printed on the row. The quantity the bar encodes is not recoverable from the rendered text, so set `proposed: null` and `needs_human: true`.
