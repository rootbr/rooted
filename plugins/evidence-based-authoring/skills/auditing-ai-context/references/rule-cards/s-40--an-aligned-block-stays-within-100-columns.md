---
title: An aligned block stays within 100 columns
rule_id: S-40
applies_to_target: [answer, doc]
check_kind: mechanical
severity_default: low
---

# An aligned block stays within 100 columns

## Thesis
An aligned block — a fenced block whose columns, tree or drawing depend on character positions — keeps every line within 100 columns.

## Rationale
A line wider than the screen wraps, and a wrapped line breaks the columns and the drawing the block was aligned to show. A fixed cap lets the writer check the block before the reader sees it.

## Example
```
bad:  a packing table whose rows run to 140 characters, so each row wraps onto a second line
good: the same table cut into two tables of 70 characters, item and box in one, weight and room in the other
```

## Limits
Covers fenced blocks whose layout depends on character position: aligned columns, trees, diagrams, bar blocks. Prose, a code listing and a GFM table that a Markdown viewer renders are outside. The value 100 is a house default with no located source, and research on typographic line length was not consulted for it.

## Validator
For each aligned block, measure its longest line in terminal columns. Flag every line past 100. Validator question: does every line of each aligned block fit within 100 columns?

## Patch output
When auditing a target whose aligned block has a line past 100 columns, emit one patch (`rule_id: S-40`, `location.section` + `line_hint`, `current` = the longest line, severity low) proposing the block narrowed or split. Where to split a block is a reading call, so set `proposed: null` and `needs_human: true`.
