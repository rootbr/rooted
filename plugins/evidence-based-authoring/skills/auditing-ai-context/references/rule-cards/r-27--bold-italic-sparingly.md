---
title: Bold and italic are reserved for critical warnings, first-term introductions and labels the format fixes
rule_id: R-27
applies_to_target: [context-file, skill, agent-prompt, doc, answer]
check_kind: semantic
severity_default: low
---

# Bold and italic are reserved for critical warnings, first-term introductions and labels the format fixes

## Thesis
Bold only critical warnings (safety, data integrity), the first introduction of a term, and a label the target's format fixes, such as `**Prompt:**` — nothing else.

## Rationale
Bold every fifth phrase and bold loses meaning: when emphasis is everywhere, it stops signalling importance anywhere.

## Example
```
bad:  "**Always** use **the** validator for **each** rule."
good: "Always use the validator for each rule."
```

## Limits
Covers emphasis density and target only. A high count is the trigger, but whether a given bolded phrase is a genuine safety warning, a first-term introduction or a label the format fixes — and so may stay — is a reading judgement. A label is fixed by the format when the rules or the schema the target follows prescribe it in bold.

## Validator
Count `**` occurrences per 100 lines. If there are more than 10 per 100 lines, the file is over-emphasizing. Sample the emphasized phrases: are they safety warnings, the first introduction of a defined term, or a label the target's format fixes? If none → propose unbolding.

## Patch output
When emphasis density exceeds 10 per 100 lines and a phrase is neither a warning, a first-term introduction nor a label the format fixes, emit one patch (`rule_id: R-27`, `location.section` + `line_hint`, `current` = the bolded phrase, severity low) proposing the unbolded equivalent; set `needs_human: true` when the phrase's status as a warning, term or label is unclear.
