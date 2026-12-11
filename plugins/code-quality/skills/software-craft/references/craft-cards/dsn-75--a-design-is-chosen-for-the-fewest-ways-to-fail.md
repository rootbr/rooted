---
title: A design is chosen for leaving the fewest ways to fail, the simpler of two that leave the same, with effort and deadline out of the choice
rule_id: DSN-75
domain: design
step: [design, review]
applies_to: [universal]
triggers: ['(?i)\b(for\snow|quick(er)?[\s-]fix|faster\sto\s(build|implement|write|ship)|less\s(work|effort)|deadline|time\sconstraints?|out\sof\stime|simplest\sto\simplement)\b', '(?i)\b(alternatives?\sconsidered|options?\sconsidered|we\s(chose|picked|went\swith)|instead\sof|trade-?off)\b']
scope: file
check_kind: semantic
severity_default: minor
---

# A design is chosen for leaving the fewest ways to fail, the simpler of two that leave the same, with effort and deadline out of the choice

## Thesis
Of the architectures and designs that meet the requirement, the one chosen leaves the fewest ways to fail; of two that leave the same, the simpler is chosen. A way to fail is a state, an input, an interleaving or a misuse under which the design can give a wrong result or none: two fields that can disagree, a copy that can drift from its source, a step a caller can forget, a lock order two callers can reverse. The effort a design takes to build and the deadline it must meet are no reason to choose one that leaves more ways to fail.

## Rationale
Every way to fail that a design leaves stays open for every later change and every run, while the effort of building the safer design is paid once. Of two designs that leave the same ways to fail, the one with less machinery costs less to read and to change: complexity is easy to add as it is needed and much harder to remove once it turns out to be unnecessary. Effort and schedule enter a design choice as reasons that do not weigh what the design will do once it runs, so a choice resting on them trades a lasting cost for a passing one.

## Example
```go
bad:  // quicker to build: Status and ErrMsg must agree, and any writer can set one without the other
      type Job struct { Status string; ErrMsg string }
good: type Job interface{ isJob() }
      type Running struct{}
      type Failed struct{ ErrMsg string }
      func (Running) isJob() {}
      func (Failed) isJob()  {}
```

## Limits
The rule weighs designs that meet the same requirement. A requirement one design cannot meet, such as a latency budget, a memory bound or an interface another party fixes, removes that design from the comparison, and a date that the requirement itself fixes, such as one a regulation sets, is part of the requirement rather than a schedule preference. The finder judges a choice the change, its description or its design note states, or an alternative that a way to fail the change adds makes evident; it does not invent designs no one named. A tolerance stated in the project context, such as a prototype marked for disposal, rejects the finding. No measurement ties the count of a design's ways to fail to its defects; the rule is a house design criterion.

## Validator
Grep the added lines of the change, its description, design note or decision record for a choice between designs and for effort or schedule given as its reason. Open the file and list, for the chosen design and for each alternative named or evident, the states, inputs, interleavings and misuses under which it can give a wrong result. Compare the lists, and between designs whose lists match, compare their machinery. **Does the change choose a design that leaves more ways to fail than an alternative meeting the same requirement, or the more complex of two that leave the same, with effort or a deadline as the stated reason or with no reason given?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: DSN-75`, severity minor, `file`, `symbol`, `code` = the stated choice or the declaration of the chosen design quoted verbatim from the diff, `fix` = the design that leaves fewer ways to fail, sketched in the file's language, `rationale` = names each way to fail the chosen design leaves and the alternative removes).
