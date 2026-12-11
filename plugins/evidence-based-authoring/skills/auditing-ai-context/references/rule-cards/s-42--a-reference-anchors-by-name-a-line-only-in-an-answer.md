---
title: A reference is anchored by name, and a position in the form path:line appears only in an answer
rule_id: S-42
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# A reference is anchored by name, and a position in the form path:line appears only in an answer

## Thesis
A reference is anchored by name — Type#member, a heading, an invariant id — instead of being dropped or over-explained; a position in the form path:line is given only in an answer, where it is clickable.

## Rationale
A name survives the edits that move lines; a line number points at another line after the next change above it, so a document that cites lines goes wrong without any sign. An answer is read once, close to the moment it is written, and a path:line there opens the file at the place in one click. A dropped reference such as "the function above" leaves the reader to search, and an over-explained one restates what its name would let him open.

## Example
```
bad:  In the family cookbook: "For the sauce, see page 212, the one described earlier."
good: In the family cookbook: "For the sauce, see the recipe Tomato sauce under Sauces."
```

## Limits
Covers references from an answer or a document to a code element, a section, a rule or a file. In an answer a path:line may stand beside the name or alone; in a document a line number never stands. A link that a tool regenerates from the current source on every build counts as a name.

## Validator
For each reference, check that it names its target by symbol, heading or id. In a document, flag a path:line or any line number. In either, flag a reference reduced to a pointing phrase such as "above" or "the earlier one", and a reference that restates its target's content where its name would do. Validator question: does every reference name its target, with a line number only where an answer is read once?

## Patch output
When auditing a target whose reference is unanchored, dropped or over-explained, or a document that cites a line, emit one patch (`rule_id: S-42`, `location.section` + `line_hint`, `current` = the reference, severity low) proposing the reference by the target's name. The name is often absent from the target, so set `proposed: null` and `needs_human: true`.
