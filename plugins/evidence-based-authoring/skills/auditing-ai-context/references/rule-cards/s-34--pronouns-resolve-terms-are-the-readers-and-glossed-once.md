---
title: Every pronoun resolves, a person in general is "they", a thing is named by the one term its reader holds, each term keeps one sense, and an unfamiliar term is glossed once at its first use
rule_id: S-34
applies_to_target: [context-file, skill, agent-prompt, doc, answer]
check_kind: semantic
severity_default: low
---

# Every pronoun resolves, a person in general is "they", a thing is named by the one term its reader holds, each term keeps one sense, and an unfamiliar term is glossed once at its first use

## Thesis
Every pronoun is resolved. A person in general is named by role, such as the reader, the operator or the user, and referred to as "they". "He" or "she" stays only for a named person with that pronoun.

A thing is named by the term its reader holds. An unfamiliar term, a term the writer coins among them, is glossed or defined once, at its first use. A word that the text uses as a term, such as "run", "card", "check" or "marker", keeps that sense and is not also used in its everyday sense in the same text. One thing keeps one name across a skill and its references, and a step or a fact that recurs takes the same wording each time.

## Rationale
A reader binds a pronoun to an antecedent while reading, and the binding is not free: readers reinstated a late antecedent faster than an early one, and an elaborated antecedent faster than a bare one, and reading was disrupted where gender or number information contradicted the referent readers had already preferred for a pronoun. A pronoun with two candidates in reach makes the reader choose, and a wrong choice changes the claim without any sign on the page. A thing named by a term the reader does not hold, or by two terms in turn, makes the reader wonder whether two things are meant. A gloss at the first use serves the reader who lacks the term. Repeated at every later use, the gloss costs the reader who now holds the term.

A word used both as a term and in its everyday sense, or one thing called by two names, leads a reader, and a model, to read two things where the text means one. A step reworded where it recurs reads as a second, different step. A "he" for a person in general names a gender that the text does not mean.

## Example
```
bad:  After the plumber spoke to the landlord, he raised the rent.
good: After speaking to the plumber, the landlord raised the rent.
bad:  Ask each tenant whether he needs a key.
good: Ask each tenant whether they need a key.
```

## Limits
Covers pronouns and the naming of persons, things and terms in the prose of every target type: answers, documents and instruction files. A pronoun with one candidate antecedent in reach passes. A term the stated reader holds takes no gloss, and a term linked at its first use to the definition it needs counts as glossed. In a reference file of a skill, a coined term defined only in another file of the skill is judged under the rule for files read in isolation. The measurements concern antecedents within one short passage and pronouns placed before their noun, never a technical term used sections after its definition, and no measurement compares a gloss at first use with none for a technical reader. The clauses on a person in general, on one sense and on one name rest on a standard for technical writing, with no measurement.

## Validator
For each pronoun and each demonstrative such as "it", "this", "that", "they" or "which", list the candidate antecedents in its own sentence and the one before, and flag one with two or more candidates. Flag a "he", "she", "his" or "her" that refers to a person in general.

For each technical term, ask whether the stated reader holds it. Flag an unfamiliar or coined term used without a gloss at its first use, a gloss repeated at a later use, and a thing named by two terms, or by a term the reader lacks where one the reader holds exists. Flag a word that the text uses as a term and also in its everyday sense, and a recurring step or fact whose wording changes. When the target is a file of a skill, read the skill's `SKILL.md` and flag a thing that the target names otherwise. Validator question: does the reader know, at every pronoun and every term, which person or thing is meant?

## Patch output
When auditing a target with an unresolved pronoun, a gendered pronoun for a person in general, or a term set wrongly for its reader, emit one patch (`rule_id: S-34`, `location.section` + `line_hint`, `current` = the sentence, severity low) proposing the pronoun replaced by its noun or by "they", the reader's term, the one name, or the gloss moved to the first use. Which antecedent was meant and which terms the reader holds are reading calls, so set `proposed: null` and `needs_human: true`.
