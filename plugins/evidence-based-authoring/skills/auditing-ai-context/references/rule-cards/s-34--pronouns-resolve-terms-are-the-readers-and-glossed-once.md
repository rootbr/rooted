---
title: Every pronoun resolves, a thing is named by the term its reader holds, and an unfamiliar term is glossed once at its first use
rule_id: S-34
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# Every pronoun resolves, a thing is named by the term its reader holds, and an unfamiliar term is glossed once at its first use

## Thesis
Every pronoun is resolved; a thing is named by the term its reader holds, and an unfamiliar one is glossed once, at first use.

## Rationale
A reader binds a pronoun to an antecedent as he reads, and the binding is not free: readers reinstated a late antecedent faster than an early one, and an elaborated antecedent faster than a bare one, and reading was disrupted where gender or number information contradicted the referent readers had already preferred for a pronoun. A pronoun with two candidates in reach makes him choose, and a wrong choice changes the claim without any sign on the page. A thing named by a term the reader does not hold, or by two terms in turn, makes him wonder whether two things are meant. A gloss at the first use serves the reader who lacks the term; repeated at every later use, it costs the reader who now holds it.

## Example
```
bad:  After the plumber spoke to the landlord, he raised the rent.
good: After speaking to the plumber, the landlord raised the rent.
```

## Limits
Covers pronouns and the naming of things and terms in prose. A pronoun with one candidate antecedent in reach passes. A term the stated reader holds takes no gloss, and a term linked at its first use to the definition it needs counts as glossed. The measurements concern antecedents within one short passage and pronouns placed before their noun, never a technical term used sections after its definition, and no measurement compares a gloss at first use with none for a technical reader.

## Validator
For each pronoun and each demonstrative such as "it", "this", "that", "they" or "which", list the candidate antecedents in its own sentence and the one before; flag one with two or more candidates. For each technical term, ask whether the stated reader holds it; flag an unfamiliar term used without a gloss at its first use, a gloss repeated at a later use, and a thing named by two terms, or by a term the reader lacks where one he holds exists. Validator question: does the reader know, at every pronoun and every term, which thing is meant?

## Patch output
When auditing a target with an unresolved pronoun or a term set wrongly for its reader, emit one patch (`rule_id: S-34`, `location.section` + `line_hint`, `current` = the sentence, severity low) proposing the pronoun replaced by its noun, the reader's term, or the gloss moved to the first use. Which antecedent was meant and which terms the reader holds are reading calls, so set `proposed: null` and `needs_human: true`.
