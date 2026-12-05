---
title: Match constraint density to target-model tier
rule_id: R-60
applies_to_target: [context-file, skill, agent-prompt]
check_kind: semantic
severity_default: medium
---

# Match constraint density to target-model tier

## Thesis
Set the number of hard constraints by the tier of the target model. For a frontier-tier target, keep prompts simple and goal-oriented and minimize prohibitions. For a smaller-tier target, add hard constraints (Sculpting-style). Where the task has an eval, run both densities on the target model and keep the one that scores higher.

## Rationale
Hard constraints that raise a mid-tier model by +4 points can degrade a frontier model by ~2.4 points: the same constraint set helps the weaker tier and handcuffs the stronger one. Implicit-rule inference also varies by model — one model guesses 44.7% of unstated requirements, 20.2% more than another — so a file tuned on a frontier model under-specifies for smaller models.

## Example
```
bad:  frontier-target skill loaded with 9 MUST/ONLY prohibitions
good: frontier-target skill: goal-oriented prose, prohibitions reserved for safety
```

## Limits
The measured reversal between tiers rests on OpenAI-model measurements; transferring it to other model families is an extrapolation. The *direction* is vendor-confirmed for the Claude family: newer generations over-trigger on aggressive "CRITICAL: You MUST" language, and skills authored for prior models are often too prescriptive for the newest tier and can degrade output. The check needs the target model's tier: if frontmatter pins `model: <id>`, audit constraint count against that tier; if no model is pinned, default to a broad target with moderate constraints and positive framing.

## Validator
Determine the target model from frontmatter (`model: <id>`) or treat as broad/unspecified. Count hard constraints and ALL-CAPS prohibition markers in the file. For a frontier-tier or unspecified-broad target carrying a dense prohibition set, flag the mismatch; for a smaller-tier target carrying almost no constraints, flag under-specification. The judgement of which tier the file is really aimed at is the semantic call.

## Patch output
When auditing constraint density against the declared or inferred model target, emit one patch (`rule_id: R-60`, `location` set to the heading or frontmatter plus the model target, `current` = constraint and ALL-CAPS counts, severity medium) proposing to reduce, increase, or rephrase constraints for the tier; set `needs_human: true` when the intended tier is ambiguous.
