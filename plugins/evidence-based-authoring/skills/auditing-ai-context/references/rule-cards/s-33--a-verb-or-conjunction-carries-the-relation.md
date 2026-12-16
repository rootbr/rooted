---
title: The relation between two adjacent statements is named, and a verb or conjunction carries it
rule_id: S-33
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# The relation between two adjacent statements is named, and a verb or conjunction carries it

## Thesis
The relation between two adjacent statements — cause, contrast, condition — is named, and a verb or a conjunction carries it; merging the two statements is usually the shorter fix.

## Rationale
Two statements set side by side leave the reader to infer how they relate, and he may infer the wrong relation or none. In cloze tests on 20 authentic texts filled in by 794 adolescents, sentences of contrastive relations were answered better with their connective present, causal ones marginally better (removing the connective: estimate −0.060, p = .053), temporal ones no differently, and additive ones worse. A verb such as "causes" or a conjunction such as "because", "but" or "if" states the relation in the text, and joining the two statements into one sentence around it usually takes fewer words than the pair did.

## Example
```
bad:  The road was icy. We stayed home.
good: We stayed home because the road was icy.
```

## Limits
Covers two adjacent statements whose relation is cause, contrast or condition. An additive relation is outside: in the cloze measurement an additive connective made answers worse. The measurements are of Dutch adolescents filling cloze tests, never of readers of a technical answer, and the causal effect fell short of the conventional threshold of p < .05; for college students who knew much but read less skillfully a text low in cohesion served better, while skilled readers who knew much gained from a cohesive one. The rule is therefore a transfer, and its benefit for a knowledgeable reader is contested.

## Validator
Read each pair of adjacent sentences, and each pair of clauses joined only by a comma, a semicolon or a dash. Ask whether the second stands to the first as its cause, effect, contrast or condition. Flag a pair whose relation is one of these and that no verb, conjunction or connective names. Validator question: is every causal, contrastive or conditional link between adjacent statements carried by a word?

## Patch output
When auditing a target whose adjacent statements leave their relation unnamed, emit one patch (`rule_id: S-33`, `location.section` + `line_hint`, `current` = the pair, severity low) proposing the two statements merged around the verb or conjunction that names the relation. Which relation the writer meant is a reading call, so set `proposed: null` and `needs_human: true`.
