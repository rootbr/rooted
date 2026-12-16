---
title: Lists carry instructions, tables carry lookup data, prose carries argument, and a paragraph holds one topic in at most six sentences
rule_id: R-21
applies_to_target: [context-file, skill, agent-prompt, doc, answer]
check_kind: semantic
severity_default: low
---

# Lists carry instructions, tables carry lookup data, prose carries argument, and a paragraph holds one topic in at most six sentences

## Thesis
Match the form of each block to its function:

- An ordered procedure or a multi-step instruction is a numbered list.
- Independent rules, options and anti-patterns are a bullet list.
- A comparison across a fixed set of dimensions is a table.
- A single proposition with its reasoning is one sentence and one explanation.
- Multi-clause reasoning that needs a sequence, in place of a list, is a prose paragraph of at most three sentences.

Every other prose paragraph holds one topic and at most six sentences, and a new topic opens a new paragraph.

## Rationale
Structural coherence hurts retrieval in long inputs, and itemized bullets permit localized edits that monolithic prose does not. The reverse does not hold: forcing a single complex argument into a bullet list creates orphan claims with no connective tissue. A paragraph of one topic lets a reader who reaches it by a pointer or a search find one subject there, and a new paragraph tells the reader that the topic changes.

## Example
```
bad:  one paragraph: "First validate, second parse, third emit…"
good: 1. Validate  2. Parse  3. Emit
```

## Limits
Covers the form/function fit and the length of a prose paragraph, not heading depth or emphasis. A multi-clause argument that genuinely needs sequencing belongs in prose, not a list — over-itemizing is the symmetric error. Deciding whether a block is an argument or a lookup set is a reading judgment. The cap of three sentences binds a paragraph that carries one argument in place of a list, and the cap of six binds every other prose paragraph. A list, a table and a code block are outside both caps. The paragraph clause rests on a standard for technical writing, not on a measurement.

## Validator
Scan paragraphs. A paragraph with numbered or pseudo-numbered items ("First, …; second, …") → propose conversion to an ordered list. Two consecutive paragraphs comparing the same fixed dimensions ("A is …; B is …") → propose a table. A single bullet stretching over four or more lines → check whether it is actually a multi-clause argument that should be a paragraph. Count the sentences of each prose paragraph, and flag a paragraph of more than six sentences and a paragraph that moves to a second topic. Propose the split at the topic boundary.

## Patch output
When a block's form mismatches its content, or a paragraph runs past six sentences or past one topic, emit one patch (`rule_id: R-21`, `location.section` + `line_hint`, severity low) proposing the converted form: a list, a table, split sentences or split paragraphs. Set `needs_human: true` when the content type or the topic boundary is ambiguous.
