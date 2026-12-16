---
title: A working file states the merged rule, and a precedence that must hold is executed by code, never declared between peer rules
rule_id: S-03
applies_to_target: [context-file, skill, agent-prompt, doc]
check_kind: semantic
severity_default: medium
---

# A working file states the merged rule, and a precedence that must hold is executed by code, never declared between peer rules

## Thesis
Where two rules in a file prescribe different actions for the same case, the file states one merged rule carrying the condition that separates them. A precedence between peer rules is not written as a resolution clause. A precedence that must hold is executed by the code that applies the rules.

## Rationale
An unresolved contradiction fails silently. Models detect a conflict inside a set of instructions well — the highest measured average F1 scores are 91.5% and 87.3% — yet they rarely notify the reader of the conflict or ask for clarification. One side is chosen, the answer looks plausible, and nothing in the output marks the arbitrary choice. Declaring an order repairs this only in part: compliance with a declared hierarchy spans 97.8% down to 32.9% across 32 model configurations, and strengthening the wording raises mean compliance from 78.3% to 93.2% while some failures persist at every strictness level. Training a model on the hierarchy makes it more robust than an untrained baseline, and no test sets that training against a document announcing the order. That a clause ranking two peer rules inside a file has nothing enforcing it is a house inference.

## Example
```
bad:  "Book the cheapest flight." … "Book the direct flight." … "The earlier rule wins."
good: "Book the direct flight. When no direct flight exists, book the cheapest one."
```

## Limits
The compliance range measures privilege between message roles rather than precedence between peer rules inside one document, so applying it here is an extrapolation — one running in the pessimistic direction, since role hierarchies are the case models are trained for and peer-rule precedence is not. A precedence recorded as guidance for whoever maintains the file, not as an instruction to be obeyed at runtime, is out of scope. Merging is the treatment for a genuine contradiction, not for two rules that merely sit near each other.

## Validator
Find pairs of rules that can both apply to one case and prescribe different actions. For each pair, check whether the file states a single rule with the condition that separates the cases, or leaves both standing behind a resolution clause ("the earlier wins", "in case of conflict", "unless stated otherwise"). Flag the resolution clause and the unmerged pair together. Validator question: does the file say what to do in the overlapping case, or only which rule wins it?

## Patch output
When auditing a file that leaves two conflicting peer rules standing behind a declared precedence, emit one patch (`rule_id: S-03`, `location` set to the heading and line hint, `current` = the clause plus the conflicting pair, severity medium) proposing the merged rule with its explicit condition. Judging whether two rules truly conflict, and what condition separates them, is a semantic call, so set `proposed: null` and `needs_human: true`.
