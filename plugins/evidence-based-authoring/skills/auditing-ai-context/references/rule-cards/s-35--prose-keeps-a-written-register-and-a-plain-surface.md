---
title: Prose keeps a written register and a plain surface, with no emojis, exclamation marks, capitals for emphasis, slang, jokes, irony, idioms or metaphors
rule_id: S-35
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# Prose keeps a written register and a plain surface, with no emojis, exclamation marks, capitals for emphasis, slang, jokes, irony, idioms or metaphors

## Thesis
The register is written rather than conversational, carried by precise word choice and connected logic, not bookish openers. The surface is plain: no emojis, exclamation marks, ALL CAPS, chat slang, jokes, irony, idioms or metaphors, and a familiar tone only when the reader invited it.

## Rationale
An idiom, a metaphor or irony makes the reader translate the words into the literal claim, and a reader who misses the figure takes away a different claim. Plain words serve readers of every level: 105 attorneys and 108 laypeople both understood contract excerpts better in plain English than in legalese (beta = 0.354, p < .001) and recalled them better (beta = 0.360, p = .003), with no interaction of version and reader group (p = .638). An emoji, an exclamation mark or a word in capitals adds an emphasis the words do not carry, and a conversational aside or a ceremonial opener spends words that carry no part of the claim; precise words and stated connections carry the claim instead.

## Example
```
bad:  Great news!! The boiler is FIXED 🎉 — it was a piece of cake, basically.
good: The boiler is fixed: a blocked valve had cut the gas, and it now heats normally.
```

## Limits
Covers the prose of an answer or a document. Outside it: quoted material, code identifiers and constants written in capitals, a normative keyword that a specification or an instruction writes in capitals, and a term of art that began as a figure, such as a memory leak or a race condition. A familiar tone counts as invited when the reader asked for it or wrote in it first. The measurement concerns legal register against plain English: it bears on plain wording alone and measures nothing about emojis, exclamation marks, irony, idioms or metaphors, so those clauses rest on no measurement.

## Validator
Scan for emojis, exclamation marks, words in capitals used for emphasis, chat slang, jokes, irony, idioms and metaphors; flag each that the rule's limits leave in scope. Read the opening of each paragraph for a ceremonial opener such as "It is worth noting that", and the prose for conversational filler such as "So," "Basically" or "Let's"; flag each. Flag a familiar address the reader did not invite. Validator question: does every word of the prose carry its claim literally, in a written register?

## Patch output
When auditing a target whose register or surface departs from the rule, emit one patch (`rule_id: S-35`, `location.section` + `line_hint`, `current` = the sentence, severity low). For an emoji, an exclamation mark or a word in capitals for emphasis, propose the sentence without it, which the text decides; for an idiom, a metaphor, irony or a register, the literal wording is a reading call, so set `proposed: null` and `needs_human: true`.
