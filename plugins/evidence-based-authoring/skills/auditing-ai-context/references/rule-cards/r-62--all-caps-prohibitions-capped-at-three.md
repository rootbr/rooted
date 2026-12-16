---
title: ALL-CAPS prohibitions capped at three per file, each tied to safety or data integrity, and an action that can lose data carries a labeled warning
rule_id: R-62
applies_to_target: [context-file, skill, agent-prompt, doc, answer]
check_kind: mechanical
severity_default: medium
---

# ALL-CAPS prohibitions capped at three per file, each tied to safety or data integrity, and an action that can lose data carries a labeled warning

## Thesis
Count the ALL-CAPS markers (MUST, MUST NOT, SHALL, SHALL NOT, NEVER, ALWAYS, ONLY) in the body. The soft ceiling is 3 per file. Each remaining capitalized marker must pair with a one-sentence rationale, so the agent can judge edge cases rather than mimic edicts. A bare ALL-CAPS marker is a yellow flag.

An action that can lose data or is irreversible gets a warning in three parts. The warning opens with one fixed label, "**Warning:**", or «**Предупреждение:**» in Russian. The command or its condition follows the label: "Do not force-push to main." The next sentence states the consequence and whether it is reversible.

## Rationale
Caps compound: each prohibition spreads the attention budget across constraint enforcement, and the marginal cost rises with every additional rule (the bundling tax). Reserve ALL-CAPS for safety, compliance, and data integrity, where the cost of mis-application is severe enough to justify the handcuff effect on model behavior.

A fixed label lets a reader, and a search, find every warning in a file. A warning that opens on its command tells the reader what to do before it says why. Whether the damage is reversible tells the reader how careful the step must be.

## Example
```
bad:  MUST indent. NEVER commit binaries. MUST lint. MUST add tests. MUST update CHANGELOG.
good: Indent 2 spaces. Add tests for new paths. Update CHANGELOG. The linter MUST pass, because a failure blocks shared CI.
bad:  NEVER force-push to main!!
good: **Warning:** Do not force-push to main. A force-push replaces the commits that others pushed, and their work is not always recoverable.
```

## Limits
The ceiling of 3 is a soft target on the body, not the `description`. Markers that are genuinely safety-, compliance-, or data-integrity-class may stay above a style downgrade, but even those need an adjacent rationale. Only when the safety-class count itself exceeds 3 is the body over-strict. Style-class markers are always candidates for downgrade. The warning covers an action that can lose data or that no command undoes, such as a force-push, a hard reset or a deletion without a copy. The warning rests on a standard for technical writing, not on a measurement.

## Validator
Inventory every ALL-CAPS marker in the body. (1) Count them. (2) Classify each as safety, data-integrity, compliance, or style. (3) Any style-class marker → propose downgrading to SHOULD or to positive framing. (4) More than 3 in the safety class → flag the body as over-strict. (5) Any marker with no adjacent rationale → propose adding one or downgrading.

For each action the target describes that can lose data or is irreversible, check that a warning carries it: the label **Warning:**, then the command or its condition, then in the next sentence the consequence and whether it is reversible. Propose the part that is missing.

## Patch output
When the ALL-CAPS count exceeds the ceiling or a marker is unjustified, emit one patch (`rule_id: R-62`, `location` set to the heading and line hint, `current` = the marker rule, severity medium) proposing a downgrade to SHOULD, a positive rephrase, or an added rationale. When an action that can lose data lacks its warning or a part of it, emit one patch with `current` = the sentence of the action, proposing the warning. Set `needs_human: true` when the consequence of the action needs knowledge that the file does not hold.
