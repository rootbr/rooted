---
title: A sentence carries one claim or one instruction, and a second one starts a new sentence rather than following a semicolon
rule_id: S-43
applies_to_target: [context-file, skill, agent-prompt, doc, answer]
check_kind: semantic
severity_default: low
---

# A sentence carries one claim or one instruction, and a second one starts a new sentence rather than following a semicolon

## Thesis
A sentence carries one claim, a house default, and a second claim starts a new sentence rather than being carried by the first. In an instruction file, a sentence carries one instruction. Two actions share a sentence only when they form one act, as in "read and quote the line". Prose uses no semicolon: two clauses that a semicolon would join become two sentences, and a series of long items becomes a list.

## Rationale
A sentence that carries one claim can be checked, quoted or disputed on its own. A second claim added after the first is complete is easy to read past, and a reader who doubts one of the two has to take the sentence apart to say which. In an instruction file, a second instruction inside a sentence escapes a check that reads one rule per sentence, and a count of the file's instructions misses it. A semicolon joins two clauses without naming how they relate, so the reader must infer where the first claim ends and how the second bears on it.

## Example
```
bad:  The train leaves at 8:10, and the station café opens at 7:30 and sells tickets too.
good: The train leaves at 8:10. The station café opens at 7:30. The café also sells tickets.
bad:  Water the plants; feed the cat and lock the door.
good: Water the plants. Feed the cat. Lock the door.
```

## Limits
Covers the prose of every target type: answers, documents and instruction files. Table cells, code, headings, command lines and quoted sentences are outside the clauses on claims and instructions. The semicolon clause covers headings as well, and a semicolon inside a table cell, code, a command line or a quotation keeps its place. A reply's spoken span is outside too: its sentences are judged as heard, under the rule for that span.

Two statements joined by a verb or a conjunction that names their relation — a cause, a contrast, a condition — make one claim about that relation and pass. A qualifier that sets the claim's own scope belongs to the claim. Two actions form one act when the reader does them together, as in reading a line and quoting it.

No measurement of claims per written sentence was located, so the clause on claims stands as a house default. The clauses on instructions and on the semicolon rest on a standard for technical writing, and no measurement covers them either.

## Validator
For each sentence of the prose, list the claims it asserts that could each be true while the other is false. Flag a sentence that asserts a second such claim after the first is complete, joined by "and" or a dash with no relation named between them. In an instruction file, list the actions that each sentence orders, and flag a sentence that orders two actions the reader can do apart. Flag every semicolon in prose and in a heading. Validator question: does every sentence assert one claim, or one relation between two statements, and order at most one act?

## Patch output
When auditing a target whose sentence carries a second claim or a second instruction, or joins two clauses by a semicolon, emit one patch (`rule_id: S-43`, `location.section` + `line_hint`, `current` = the sentence, severity low) proposing one sentence per claim or per instruction, or a list for a series of long items. Where a sentence's claims divide is a reading call, so set `proposed: null` and `needs_human: true`.
