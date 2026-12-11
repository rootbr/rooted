---
title: Each kind of content an answer or document shows is printed in the form fixed for that kind
rule_id: S-38
applies_to_target: [answer, doc]
check_kind: semantic
severity_default: low
---

# Each kind of content an answer or document shows is printed in the form fixed for that kind

## Thesis
Each kind of content is printed in the form fixed for it:

- a comparison with a verdict — safe or unsafe, before or after, kept or dropped — prints as a diff fence, whose lines starting with `+` print green, with `-` red, and with a space neutral;
- nesting, grouping and a file tree print as a plain fence drawn with `├──`, `│` and `└──`;
- a directed chain or pipeline prints as a plain fence with `-->` between its stages;
- a branching process, a fork with two or more outcomes, prints as a plain fence of boxed nodes with a visible outcome at every branch end;
- magnitudes print as a plain fence of `▁▂▃▄▅▆▇█` bars;
- up to ten short rows of values print as a GFM table, each row standing alone as header: value;
- wider or longer data prints as a plain fence with its columns aligned by spaces;
- a path, an identifier, a number, a version, a flag or a command prints in inline backticks, which are its emphasis;
- a section and then a subsection take `##` and then `###`, two levels at most.

## Rationale
A fixed form for each kind lets the reader recognise the kind before he reads the content: the prefix of a diff line carries its verdict, the glyphs of a tree carry its nesting, the arrows of a chain carry its order, and a table row read alone gives a value under its header. A GFM table wider or longer than the screen wraps or scrolls out of its headers, which an aligned fence avoids. Inline backticks set a path or an identifier apart from the words around it, so the reader copies and searches it exactly.

## Example
```
bad:  * recipes/   * cakes/   * soups/   * notes.txt   (a nested bullet list)
good: recipes/ ├── cakes/ ├── soups/ └── notes.txt   (one entry per line in the fence)
```

## Limits
Covers content of the nine kinds the rule lists; prose and content of any other kind are outside. A comparison of several items across a fixed set of dimensions, with no verdict on each line, is not a comparison with a verdict. The two heading levels count from the level below the target's title. A target rendered by something other than a terminal or a Markdown viewer, and a document whose own schema fixes its forms, keep their forms. No measurement compares these forms with others; the mapping is a house convention tied to how a terminal renders Markdown.

## Validator
For each structured block, list, inline code span and heading of the target, name its kind among the nine. Flag a comparison with a verdict printed as a table or a list instead of a diff fence; a tree or grouping printed as indentation or a nested list instead of a drawn fence; a chain or pipeline printed as a list, or drawn with another arrow, instead of a fence with `-->`; a fork drawn without boxed nodes or with a branch that ends in no outcome; a table of more than ten rows or rows too wide for the screen; a path, identifier, number, version, flag or command outside backticks; a heading deeper than `###`. Content the target writes as prose is outside, apart from a span that belongs in backticks. Validator question: does each piece of content the target prints as a structure, a code span or a heading take the form its kind takes?

## Patch output
When auditing a target whose content prints in a form other than its kind's, emit one patch (`rule_id: S-38`, `location.section` + `line_hint`, `current` = the block or span, severity low) proposing the same content in its kind's form. Reprinting a block is mechanical once its kind is named; where the kind is ambiguous, set `proposed: null` and `needs_human: true`.
