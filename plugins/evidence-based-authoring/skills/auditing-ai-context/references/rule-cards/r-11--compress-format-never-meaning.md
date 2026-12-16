---
title: Compress format, never meaning
rule_id: R-11
applies_to_target: [context-file, skill, agent-prompt]
check_kind: semantic
severity_default: low
---

# Compress format, never meaning

## Thesis
A compression changes the form of a file and keeps its meaning. These compressions are safe:

- a bullet moved into a table cell
- a short synonym in place of a long word
- two bullets merged only when they are exact duplicates
- a verb in place of its verbal noun: "validate X", not "perform validation of X"
- a sentence fragment that keeps its verb, its modal strength and its object, and drops its subject only where the agent acts throughout
- an abbreviation that the file defines at its first use

A Latin abbreviation is no safe compression: "for example", "that is" and "and so on" stay written out. Paraphrasing, summarizing or bulk-deleting accumulated bullets is not safe either. Where a compression might change meaning, follow append-and-refine: add to a bullet and refine it. Never rewrite the whole file.

## Rationale
A working playbook reduced from 18,282 to 122 tokens — compressed into a much shorter, less informative summary — dropped accuracy from 66.7% to 57.1%, below the 63.7% the agent scored with no adapted context. Each removed bullet was a load-bearing failure-mode reminder. The paraphrase looked tighter but had lost the operational specifics.

A sentence fragment that drops its verb or its modal leaves the reader to guess whether the line orders, permits or describes, and how strictly. A sentence fragment that drops its object leaves the reader to guess what the line applies to. A reader who does not know an abbreviation loses the meaning of the line.

## Example
```
bad:  "Make sure to always use the appropriate tier in order to ensure
       efficient token utilization."
good: "Assign content to a tier by access frequency."
bad:  "Tests: before commit, e.g. unit."
good: "Run the unit tests before each commit."
```

## Limits
The safe transforms change form alone, within the bounds that the thesis sets for sentence fragments and abbreviations. A paraphrase of an accumulated playbook and a bulk deletion that hits a token target change meaning. Exact-duplicate detection is a separate check. Code, quoted text and command lines keep their own form. The bounds on sentence fragments and abbreviations rest on a house decision and a standard for technical writing, not on a measurement.

## Validator
Classify each proposed compression as format, which is safe, or meaning, which is not. Safe: bullet → table cell, verbal noun → its verb, verbose phrase → a sentence fragment that keeps its verb, its modal strength and its object, long word → short synonym, an abbreviation defined at its first use, exact-duplicate merge. Unsafe: a paraphrase of accumulated bullets, a bulk deletion to hit a token count, a sentence fragment that drops its verb, its modal strength or its object, and a Latin abbreviation. Flag any compression that removes propositional content rather than restating it. Where a request asks for a paraphrase of an accumulated playbook or a deletion to a token target, refuse it and propose to move the content to a lower tier.

## Patch output
When a verbose passage can be compressed in form, emit one patch (`rule_id: R-11`, `current` = verbose excerpt, `proposed` = format-compressed excerpt with the same propositional content, severity low). Set `needs_human: true` when it is unclear whether a bullet is load-bearing.
