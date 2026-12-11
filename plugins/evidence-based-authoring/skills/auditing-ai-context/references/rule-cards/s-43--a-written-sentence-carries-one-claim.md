---
title: A sentence of an answer or document carries one claim, and a second claim starts a new sentence
rule_id: S-43
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# A sentence of an answer or document carries one claim, and a second claim starts a new sentence

## Thesis
One claim per sentence, a house default: a second claim starts a new sentence rather than being carried by the first.

## Rationale
A sentence that carries one claim can be checked, quoted or disputed on its own. A second claim added after the first is complete is easy to read past, and a reader who doubts one of the two has to take the sentence apart to say which.

## Example
```
bad:  The train leaves at 8:10, and the station café opens at 7:30 and sells tickets too.
good: The train leaves at 8:10. The station café opens at 7:30. The café also sells tickets.
```

## Limits
Covers the sentences of an answer's or a document's prose; table cells, code, headings and quoted sentences are outside. A reply's spoken span is outside too: its sentences are judged as heard, under the rule for that span. Two statements joined by a verb or a conjunction that names their relation — a cause, a contrast, a condition — make one claim about that relation and pass. A qualifier that sets the claim's own scope belongs to the claim. No measurement of claims per written sentence was located, so the rule stands as a house default.

## Validator
For each sentence of the prose, list the claims it asserts that could each be true while the other is false. Flag a sentence that asserts a second such claim after the first is complete, joined by "and", a semicolon or a dash with no relation named between them. Validator question: does every sentence assert one claim, or one relation between two statements?

## Patch output
When auditing a target whose sentence carries a second claim, emit one patch (`rule_id: S-43`, `location.section` + `line_hint`, `current` = the sentence, severity low) proposing one sentence per claim. Where a sentence's claims divide is a reading call, so set `proposed: null` and `needs_human: true`.
