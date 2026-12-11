---
title: A defect is repaired at the level that made it possible, a slip in place and a defect the design or architecture permits by changing that level first
rule_id: PRF-32
domain: performance
step: [implement, review]
applies_to: [universal]
triggers: ['(?i)\b(fix(es|ed)?|closes?|resolves?)\b\s*[#:]?\s*[A-Z]*-?\d+', '(?i)\b(bug|defect|regression|root cause|hotfix|work-?around)\b']
scope: callers
check_kind: semantic
severity_default: major
---

# A defect is repaired at the level that made it possible, a slip in place and a defect the design or architecture permits by changing that level first

## Thesis
Before a defect is repaired, the level that made it possible is named: a line, the design of a module, or the architecture of the system. A slip, a wrong line inside a design that is sound, is repaired in place. A defect that the design or the architecture made possible, so that the same structure lets it recur at another call site, input or interleaving, is repaired by changing that level first and then bringing the code to the changed design, so the repair removes the way to fail and not one occurrence of it.

## Rationale
A repair made in place at a defect the design permits leaves the design able to produce the next one, and repairs made where a failure surfaced are often incomplete: 22% to 33% of resolved bugs in the studied open-source projects took more than one fix attempt. A slip repaired by redesigning adds machinery that removes no way to fail. Naming the level first decides which of the two repairs the defect takes.

## Example
```rust
bad:  // fix: some callers pass cents, so treat large amounts as cents
      fn charge(amount: u64) { let euros = if amount > 10_000 { amount / 100 } else { amount }; ... }
good: struct Cents(u64);
      fn charge(amount: Cents) { ... }
```

## Limits
A defect caused by one wrong line in a sound design is a slip, and the in-place repair is the whole fix; the rule never asks a slip to be redesigned. Where the level that permits the defect lies beyond what the change may alter, such as a dependency, an interface other parties call or the platform, the in-place repair stands, and the finder names that level and stops. Correcting each place that repeats a mistake keeps the structure that produces the repeats and is not a change of level. A data race, a deadlock and a failure traced across services lie outside the rule; the finder names them and stops.

## Validator
Grep the change's message, linked issue and added lines for the repair of a reported defect. Open the callers of the changed code and the code that produces the wrong value or state. Name the level that made the defect possible: ask whether the design admits the same defect elsewhere, through another caller passing the same unchecked value, another state the type admits or another order the structure allows. **Does the change repair in place a defect that the design or the architecture made possible, leaving that structure able to produce the same defect again?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: PRF-32`, severity major, `file`, `symbol`, `code` = the in-place repair quoted verbatim from the diff, `fix` = the change to the design or architecture that removes the way to fail, with the repaired code brought to it, in the file's language, `rationale` = names the level that made the defect possible and the other places or inputs where the unchanged structure lets it recur).
