---
title: A skill body mixes the five instruction styles, and each sentence takes the form of its style
rule_id: R-22
applies_to_target: [context-file, skill, agent-prompt]
check_kind: semantic
severity_default: low
---

# A skill body mixes the five instruction styles, and each sentence takes the form of its style

## Thesis
Across the body, use all five instruction styles: descriptive ("The service uses dependency injection."), prescriptive ("Follow the validator-per-rule convention."), prohibitive ("Never commit without tests."), explanatory ("Avoid X, because Y rots on edit."), and conditional, in which a rule that holds only in some situations names them ("Apply the hot-tier caps to every hot-tier file."). The conditional style is judged by the situation a rule names, in whatever sentence form carries it: a qualifier ("every hot-tier file"), a relative clause or an if-clause.

Each sentence takes the form of its style. A step that the agent takes is an imperative: "Run the check." What a script, a hook or another agent does is stated in the indicative, with that actor as its subject: "The hook blocks the commit." A condition that the reader must know before acting opens its instruction and is separated from the command by a comma: "When the checker exits 1, fix the text." A situation that only says which things an action applies to stays a qualifier of its object, as in "every hot-tier file". A note, a parenthesis or a Limits paragraph gives information only, and an instruction found there moves into the rule it qualifies.

## Rationale
A body that uses only prescriptive sentences cues the model to read everything as an order. Mixing styles helps the model classify each rule's strictness and applicability. A situation left unnamed is guessed poorly: models meet only 22.9% of unstated conditional requirements more than 98% of the time, against 41.1% of unstated requirements overall. A plain instruction that names the situation was followed more often than an if-clause: compliance with one rule appended to a context file was 78.0% and 71.6% on two models when it was written as a plain instruction naming its situation ("every Python function you add or modify"), against 64.2% and 35.6% when the same situation opened the sentence as an if-clause.

An imperative tells the reader that the sentence orders a step, and an indicative sentence with its actor tells them who does what. A sentence such as "the brief is read" leaves both open. A reader who meets a command before its condition can act before the condition is read. A reader who takes a note or a parenthesis for background information misses an instruction placed there.

## Example
```
bad:  every sentence prescriptive and none naming when it applies: "Do X. Do Y. Do Z."
good: "The service uses X (descriptive). Apply the caps to every hot-tier file (prescriptive, its situation named)."
bad:  "The brief should be read. Fix the text if the checker exits 1 (keep a copy first)."
good: "Read the brief. Before each fix, copy the text. When the checker exits 1, fix the text."
```

## Limits
The spread of styles is judged across the body. The form of each sentence, which covers its mood, the place of its condition and whether a note carries an instruction, is judged sentence by sentence. A short file may legitimately lean on fewer styles, and the check targets monoculture across a substantial body. Categorizing a sentence by style is a reading judgment. The compliance figures compare a situation written as a qualifier of the object with the same situation written as an opening if-clause. No figure compares a condition clause at the opening of a sentence with the same clause at its end, and the clauses on mood, on a condition and on notes rest on a standard for technical writing, not on a measurement.

## Validator
Sample 10–15 rule sentences from the body and categorize each by style, counting a sentence as conditional, beside its other style, when it names the situation its rule applies in — by a qualifier, a relative clause or an if-clause alike. If any of the five styles is missing or under 5% of the sample → flag and propose adding one or two sentences in the missing style.

Then read every sentence of the body. Flag a step for the agent that is not an imperative, such as "the agent should read the brief" or "the brief is read". Flag a sentence that says what a script, a hook or another agent does without that actor as its subject. Flag an instruction whose condition, the event or state that the reader must check before acting, follows the command. Flag an instruction, a requirement or a limit that stands in a note, a parenthesis or a Limits paragraph, and propose it as part of the rule it qualifies.

## Patch output
When a style is missing or under-represented, emit one patch (`rule_id: R-22`, `location.section` = whole file, `current` = the style distribution, severity low) proposing one or two sentences in the missing style with example phrasings. Set `needs_human: true` when phrasing the new rule needs domain knowledge. When a sentence breaks the form of its style, emit one patch (`rule_id: R-22`, `location.section` + `line_hint`, `current` = the sentence, severity low) proposing the imperative, the actor as subject, the condition first, or the instruction moved into its rule.
