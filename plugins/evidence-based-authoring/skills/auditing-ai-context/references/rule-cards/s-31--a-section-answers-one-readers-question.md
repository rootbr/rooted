---
title: A section answers one reader's question, and a special case stands inside it as an example
rule_id: S-31
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# A section answers one reader's question, and a special case stands inside it as an example

## Thesis
A section is kept to one reader's question; a special case is an example inside it, not a section of its own.

## Rationale
A reader looks for the section that answers the question he brings. A section that answers two makes him read the half he did not come for, and a special case set up as a section of its own reads as a second question with a rule of its own, so the rule it only illustrates is read twice and its scope blurs.

## Example
```
bad:  ## Watering  Water when the topsoil is dry.  ## Watering in a heatwave  Topsoil dries in two days.
good: ## Watering  Water when the topsoil is dry; in a heatwave, for example, that is every two days.
```

## Limits
Covers the sections of an answer or document, under headings or as paragraphs the target uses as sections. A target whose sections follow a fixed schema keeps that schema. A case that changes the answer rather than illustrating it — a different rule for a different condition — is a question of its own and earns its own section. No measurement covers the rule: in the one test located, headings came bundled with six other revisions of agency reports, and analysts' decisions from the revised reports did not differ significantly from those taken on the originals.

## Validator
For each section, state the question its heading answers. Flag a section whose body answers two questions a reader would bring apart, and a section whose whole body is one case of the rule a neighbouring section states. Validator question: can the section's content be stated as the answer to one question its reader brings?

## Patch output
When auditing a target whose section answers two questions, or whose special case stands as a section of its own, emit one patch (`rule_id: S-31`, `location.section` + `line_hint`, severity low) proposing the split section or the special case folded into its rule as an example. Which questions a reader brings is a reading call, so set `proposed: null` and `needs_human: true`.
