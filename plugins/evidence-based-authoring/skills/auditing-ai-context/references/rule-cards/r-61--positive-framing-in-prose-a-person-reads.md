---
title: Positive framing in prose a person reads
rule_id: R-61
applies_to_target: [doc, code, answer]
check_kind: semantic
severity_default: low
---

# Positive framing in prose a person reads

## Thesis
In prose a person reads — a document, a code comment, an answer — state what a thing does rather than what it does not do. A double negative becomes one affirmative statement.

## Rationale
The Federal Plain Language Guidelines say that writing in the negative places a stumbling block in the reader's way, and prescribe avoiding double negatives and exceptions to exceptions. That a reader reaches a correct verdict sooner on the affirmative statement is a hypothesis of this skill (H-R-61).

## Example
```
bad:  "No explicit flush is needed."
good: "The writer flushes on close."
bad:  "A request is not rejected unless its token is missing."
good: "The server rejects a request only when its token is missing."
```

## Limits
A denial stays where the reader holds the denied thing: a misreading the text corrects, a default the reader would otherwise assume ("the cursor offers no random access"), and a safety or data-integrity prohibition. A sentence that argues with an earlier or rejected design is the subject of D-01, D-02 and D-06.

## Validator
Grep the prose for `not`, `no`, `never`, `don't`, `cannot`, `without`, `unless`, `avoid`. For each hit, classify: a double negative → one affirmative statement; a denial whose affirmative counterpart the text can state → convert; a denial the reader needs by the Limits → keep. Flag each double negative and each convertible denial.

## Patch output
Emit one patch per flagged denial (`rule_id: R-61`, `location` set to the heading and line hint, `current` = the denial, severity low) proposing the affirmative statement; set `needs_human: true` when the affirmative form needs a fact the text does not give.
