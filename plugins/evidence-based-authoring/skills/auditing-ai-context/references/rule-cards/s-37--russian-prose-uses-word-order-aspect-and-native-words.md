---
title: Russian prose carries emphasis by word order, completion by verb aspect, and prefers a native word to a calque
rule_id: S-37
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# Russian prose carries emphasis by word order, completion by verb aspect, and prefers a native word to a calque

## Thesis
In Russian, emphasis is carried by word order rather than by amplifiers such as «именно», verb aspect carries completion, and a native word is chosen over a calque except for an established domain term.

## Rationale
Russian word order is free enough that the end of a sentence carries its new and stressed element, so the position marks the emphasis that an amplifier adds as an extra word. A perfective verb states that an action was completed, which a noun of process with an auxiliary verb leaves to inference. A calque copies an English construction whose Russian reading is stilted or shifted in meaning, where a native word says the same plainly.

## Example
```
bad:  Именно молоко я забыл. Процесс покупки был выполнен. Это имеет смысл.
good: Я забыл молоко. Покупки я сделал. Это разумно.
```

## Limits
Covers answers and documents written in Russian; prose in any other language is outside, and a target with no Russian prose yields no finding. An established domain term borrowed from English stays, as does a quotation. No measurement covers the rule: reading research done in English does not transfer to Russian by translation, and the three clauses rest on a house convention.

## Validator
Run only on Russian prose. Flag an amplifier such as «именно», «как раз» or «действительно» that marks an emphasis word order could carry. Flag a completed action stated by an imperfective verb or a noun of process where a perfective verb would state the completion. Flag a calque of an English construction where a native word exists, unless it is an established domain term. Validator question: does the Russian sentence carry its emphasis, its completion and its words by Russian means?

## Patch output
When auditing a Russian target whose sentence carries emphasis, completion or a word by an English pattern, emit one patch (`rule_id: S-37`, `location.section` + `line_hint`, `current` = the sentence, severity low) proposing the sentence reordered, the verb made perfective, or the native word. Telling an established domain term from a calque is a reading call, so set `proposed: null` and `needs_human: true`.
