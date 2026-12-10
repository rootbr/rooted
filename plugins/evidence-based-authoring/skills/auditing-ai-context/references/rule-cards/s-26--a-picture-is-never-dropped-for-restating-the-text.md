---
title: An instruction file never makes a picture in its agent's output depend on the picture's not restating the text
rule_id: S-26
applies_to_target: [context-file, skill, agent-prompt]
check_kind: semantic
severity_default: medium
---

# An instruction file never makes a picture in its agent's output depend on the picture's not restating the text

## Thesis
A rule that tells an agent when to draw a picture in its output — a figure, a tree, a table, a diagram — names the content that takes the picture. No clause deletes, skips or withholds a picture because the sentences beside it state the same content.

## Rationale
Where the sentences of an output carry its whole claim, every picture beside them restates them, so a clause that removes a restating picture removes every picture, whatever the content calls for. A restating picture is not idle: two representations that hold the same information differ in which inferences they make cheap, and in one test of 125 readers checking a model's reasoning for errors, the error detection rate was 85.6% with an interactive graph wrapped around the same reasoning as the text, against 73.5% with the static text and 80.6% with interactive text. A formatting rule written against an earlier model's heavy markup can suppress structure the content needs on a model that already formats less, and the vendor's guidance for such a rule is to remove it or to replace it with one that says when the formatting is appropriate.

## Example
```
bad:  "A picture that restates the sentences is deleted."
good: "A part that gives a plan with dependencies carries its dependency figure."
```

## Limits
Covers a clause that ties a picture to its not restating the text: one that deletes it, skips it, or allows it only where the sentences fall short. A rule that names which content takes a picture, a cap on the number of pictures, and a rule that a picture states no claim the text lacks are out of scope. Whether a picture that restates the text costs a reader who already knows the matter is untested; a clause that trims restated text beside a picture, leaving the picture, is outside this rule.

## Validator
For each rule in the file that governs pictures, figures, trees, tables or diagrams in the agent's output, ask whether it removes, skips or forbids a picture on the ground that the sentences already say the same — a picture kept only where the text alone would lose a relation, a picture deleted for restating the sentences, sentences kept whole without the picture so that the picture can be skipped. Flag each such clause. Validator question: does this rule let the agent draw a picture whose content the sentences also state?

## Patch output
When auditing an instruction file that carries such a clause, emit one patch (`rule_id: S-26`, `location.section` + `line_hint`, `current` = the clause, severity medium) proposing a rule that names the content kind that takes the picture. Which content kinds take a picture is the file owner's call, so set `proposed: null` and `needs_human: true`.
