---
title: An answer ends at its delivered result, with no suggested next step, no offer of further work and no question the reader did not ask for
rule_id: S-28
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# An answer ends at its delivered result, with no suggested next step, no offer of further work and no question the reader did not ask for

## Thesis
The text ends at the delivered result: no suggested next step, no offer of further work, no question the reader did not ask for. It raises only what blocks the work, once — a question left unanswered is dropped, never repeated.

## Rationale
A closing offer, a suggested next step and a question nobody asked carry no part of the result; they lengthen the text after its last claim and leave the reader to decide whether they need an answer. Reward models trained on human preferences favour length: a purely length-based reward reproduces most of the improvement that reinforcement learning from human feedback brings over supervised fine-tuning, so a model's habit of closing on such a sentence is a residue of its training rather than a service to the reader. A question that blocks the work is the one close a reader must act on; asked once, it leaves the decision with him, and asking it again after he passed over it spends his attention on a matter he chose not to take up.

## Example
```
bad:  The leak was the washer; I replaced it. Want me to check the other taps too?
good: The leak was the washer; I replaced it, and the tap now holds pressure.
```

## Limits
Covers the close of an answer or document and every question it puts to its reader. A question the work cannot proceed without — a missing input, a choice only the reader can make — stays, asked once. A document whose own form fixes a closing section, such as the open items of a plan, keeps that section. The training measurement concerns response length in general, not offers of further work in particular: it explains where the habit comes from and measures no cost to the reader, and no measurement covers the reader's side. A repeated question is judged across the exchange only where the target shows the earlier turn.

## Validator
Read the last paragraph and every question the target puts to its reader. Flag a sentence that offers more work, suggests a next step the reader did not ask for, or asks a question whose answer the work does not need. Where the target shows an earlier turn that asked the same question and the reader passed over it, flag the repetition. Validator question: does the text stop at its result, asking only what blocks the work, and asking it once?

## Patch output
When auditing a target that closes on an offer, an unasked next step or an unneeded question, emit one patch (`rule_id: S-28`, `location.section` + `line_hint`, `current` = the closing sentence, severity low) proposing the text without it. An offer of further work is decidable from the text, so propose the deletion; whether a question blocks the work is a reading call, so for a question set `proposed: null` and `needs_human: true`.
