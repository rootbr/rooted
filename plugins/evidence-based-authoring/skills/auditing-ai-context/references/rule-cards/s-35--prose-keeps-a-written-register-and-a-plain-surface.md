---
title: Prose keeps a written register in full sentences and a plain surface, with no contractions, Latin abbreviations, emojis, exclamation marks, capitals for emphasis, slang, jokes, irony, idioms or metaphors
rule_id: S-35
applies_to_target: [context-file, skill, agent-prompt, doc, answer]
check_kind: semantic
severity_default: low
---

# Prose keeps a written register in full sentences and a plain surface, with no contractions, Latin abbreviations, emojis, exclamation marks, capitals for emphasis, slang, jokes, irony, idioms or metaphors

## Thesis
The register is written rather than conversational, carried by precise word choice and connected logic, not bookish openers. A prose sentence keeps its subject, its verb, its articles and the "that" after a verb of saying, showing or checking: "the log shows that the job failed". It uses no contractions: "do not", not "don't". A sentence fragment, which lacks its subject or its verb, stands only in a heading, a table cell, a list label and an arrow trail such as `path:line → cause`. In an instruction file, a sentence fragment that keeps its verb, its modal strength and its object also passes, and it drops its subject only where the agent acts throughout.

The surface is plain: no emojis, exclamation marks, ALL CAPS, chat slang, jokes, irony, idioms or metaphors, and a familiar tone only when the reader invited it. Prose writes "for example", "that is" and "and so on" in place of "e.g.", "i.e." and "etc." In Russian it writes «например» and «то есть», a full list in place of «и т. д.», and «так как» in place of «т. к.».

## Rationale
An idiom, a metaphor or irony makes the reader translate the words into the literal claim, and a reader who misses the figure takes away a different claim. Plain words serve readers of every level: 105 attorneys and 108 laypeople both understood contract excerpts better in plain English than in legalese (beta = 0.354, p < .001) and recalled them better (beta = 0.360, p = .003), with no interaction of version and reader group (p = .638). An emoji, an exclamation mark or a word in capitals adds an emphasis the words do not carry, and a conversational aside or a ceremonial opener spends words that carry no part of the claim. Precise words and stated connections carry the claim instead.

A standard for technical writing for readers with limited English keeps the verb, the subject and the articles of a sentence: without the verb or the subject the reader does not know the action, and an omitted article can make the sentence ambiguous. It keeps the "that" after a verb such as "show", because the word marks where the main clause ends and the next clause starts. The same standard bars contractions as hard to understand, and it writes English words in place of Latin abbreviations, which can confuse a reader who does not know them. That full sentences and written-out markers help the readers of these texts is a hypothesis of this skill (H-S-35-full-sentence, H-S-35-Latin-abbreviation).

## Example
```
bad:  Great news!! The boiler is FIXED 🎉 — it was a piece of cake, basically.
good: The boiler is fixed: a blocked valve had cut the gas, and it now heats normally.
bad:  Valve replaced, pipes etc. not checked. Don't restart.
good: The plumber replaced the valve but did not check the pipes or the pump. Do not restart the boiler.
```

## Limits
Covers the prose of every target type: answers, documents and instruction files. Quoted material, code identifiers and constants written in capitals, command lines, citations, a normative keyword that a specification or an instruction writes in capitals, and a term of art that began as a figure, such as a memory leak or a race condition, are outside it. A familiar tone counts as invited when the reader asked for it or wrote in it first. The abbreviation clause covers Latin abbreviations alone. The measurement concerns legal register against plain English: it bears on plain wording alone and measures nothing about emojis, exclamation marks, irony, idioms, metaphors, full sentences, contractions or Latin abbreviations, so those clauses rest on no measurement.

## Validator
Scan for emojis, exclamation marks, words in capitals used for emphasis, chat slang, jokes, irony, idioms and metaphors, and flag each that the rule's limits leave in scope. Scan for contractions and for the Latin abbreviations "e.g.", "i.e.", "etc.", «и т. д.», «т. е.» and «т. к.», and flag each. Flag a prose sentence that lacks its subject, its verb, an article that an English noun needs or the "that" after a verb of saying, showing or checking, outside headings, table cells, list labels and arrow trails. In an instruction file, flag a sentence fragment only where it drops its verb, its modal strength or its object, or drops its subject where an actor other than the agent acts.

Read the opening of each paragraph for a ceremonial opener such as "It is worth noting that", and the prose for conversational filler such as "So," "Basically" or "Let's", and flag each. Flag a familiar address the reader did not invite. Validator question: does every word of the prose carry its claim literally, in full sentences and a written register?

## Patch output
When auditing a target whose register or surface departs from the rule, emit one patch (`rule_id: S-35`, `location.section` + `line_hint`, `current` = the sentence, severity low). For an emoji, an exclamation mark, a word in capitals for emphasis, a contraction or a Latin abbreviation, propose the sentence without it, which the text decides. For an idiom, a metaphor, irony, a register or a sentence fragment, the literal wording is a reading call, so set `proposed: null` and `needs_human: true`.
