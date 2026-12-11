---
title: The shape of a text fits its genre — decision first for architecture, location and effect for a code change, a location trail for code navigation
rule_id: S-32
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# The shape of a text fits its genre — decision first for architecture, location and effect for a code change, a location trail for code navigation

## Thesis
The shape fits the genre. Architecture: decision → why → invariant or boundary. A code change: what → where (path:line) → effect, dropping the why when the edit is self-evident. Code navigation: a trail of path:line → role, not a narration of the search.

## Rationale
Each genre's reader brings his questions in a fixed order. The reader of an architecture text needs the decision before he can weigh its reason, and the invariant or boundary last, as what he must keep when he works inside the design. The reader of a code change needs what changed, where to look and what it does; the reason earns a line only where the edit does not explain itself. The reader of a navigation answer wants to reach the code: a trail of locations, each with its role, lets him open them one by one, while a story of the search makes him dig the locations out of it.

## Example
```
bad:  I looked in the kitchen, then the hall, and finally found the keys in the coat.
good: Keys → coat pocket, hall closet; spare key → drawer under the kettle.
```

## Limits
Covers three genres: an architecture description or decision, a report of a code change, and an answer that locates code. Other genres are outside. A code-change report whose edit is not self-evident keeps its why, after the effect. In a document, the where of a code change is given by name, since a document cites no line. No measurement covers these shapes; they are a house convention.

## Validator
Name the target's genre among the three, or pass it. For architecture, check that the decision comes first, then its reason, then the invariant or boundary it keeps. For a code change, check the order what, where, effect, and flag a why given for an edit that explains itself. For navigation, flag an account of the search where a trail of locations with their roles should stand. Validator question: does the target follow the order its genre's reader needs?

## Patch output
When auditing a target whose shape departs from its genre's, emit one patch (`rule_id: S-32`, `location.section` + `line_hint`, severity low) proposing the text in its genre's order. Naming the genre and judging whether an edit is self-evident are reading calls, so set `proposed: null` and `needs_human: true`.
