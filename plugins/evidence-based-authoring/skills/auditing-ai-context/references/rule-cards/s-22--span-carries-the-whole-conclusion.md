---
title: The span carries the whole conclusion; the screen keeps what cannot be heard — code, tables, paths, formulas
rule_id: S-22
applies_to_target: [answer]
check_kind: semantic
severity_default: medium
---

# The span carries the whole conclusion; the screen keeps what cannot be heard — code, tables, paths, formulas

## Thesis
A spoken span states the conclusion whole — the same conclusion the printed reply delivers, not a pointer into it. Material a listener cannot receive stays on screen alone: code, commands, tables, file paths, identifiers, formulas.

## Rationale
Carrying the conclusion in both channels costs nothing where nothing else competes for the visual channel. Hearing an explanation while reading identical printed text beat hearing it alone on every measure over 74 college students, with no concurrent animation present: "the redundancy effect sizes were 0.78 for the retention test, 1.62 for the transfer test, and 0.39 for the matching test", "provided there was no other concurrent visual material". A span that names its conclusion instead of stating it hands the listener a pointer into a channel he is not reading; a path or a formula spoken aloud arrives as characters no listener can reassemble, and it displaces the conclusion from the one span available.

## Example
```
bad:  spoken "Done — the details are in the table above."
good: spoken "The lease renews in March; the three dates sit in the table."
```

## Limits
The measured comparison has no graphics beside the words — narration against narration plus identical on-screen text, with an animation segment either shown before the words or absent — which is the configuration of a printed reply carrying a spoken span. It does not transfer to words set beside a picture: there, duplicating the narration on screen lost in 16 of 16 tests at a median d = 0.86 on problem-solving transfer, range 0.19 to 1.91 in one tally, and in 8 of 12 tests at a median d = 0.10 in a later tally of the same laboratory's tests. That boundary is stated where the effect is: it "can be eliminated or even reversed when the learners are experienced, the on-screen text is short, or the material lacks graphics", the last case holding "because there is no other material to process in the visual channel", and the later tally adds a lesson that is slow-paced or under learner control, on-screen text in a reworded form, and words in the learner's second language. A target that carries no spoken channel has no span to check.

## Validator
Locate the spoken span. Read it alone, with the printed reply hidden, and ask whether the conclusion it delivers is complete — the answer plus any caveat that would change the reader's decision. Flag a span that names the conclusion instead of stating it ("as shown below", "see the table", "done"), and flag a span that speaks material only the screen can carry: code, commands, a table read out row by row, paths, identifiers, formulas. A span that gives the one row that matters with its value and says how many rows stay on screen states a conclusion and passes. Validator question: heard alone, does the span deliver the same conclusion the screen delivers?

## Patch output
When auditing an answer whose span carries less than the printed conclusion, or speaks material only the screen can carry, emit one patch (`rule_id: S-22`, `location.section` + `line_hint`, severity medium) proposing a span that states the conclusion whole and leaves the unspeakable material on screen. Identifying the conclusion requires reading the whole reply, so set `proposed: null` and `needs_human: true`.
