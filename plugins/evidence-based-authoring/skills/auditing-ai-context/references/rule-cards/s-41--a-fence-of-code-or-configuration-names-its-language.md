---
title: A fenced block of code or configuration names its language on its opening fence
rule_id: S-41
applies_to_target: [answer, doc]
check_kind: mechanical
severity_default: low
---

# A fenced block of code or configuration names its language on its opening fence

## Thesis
A fenced block whose content is code or configuration carries its language as a tag on the opening fence.

## Rationale
The tag tells the renderer which syntax to highlight and tells the reader which language he is about to read before the first line; specifying a language improves rendering by using the correct syntax highlighting for code. An untagged fence leaves both to guess.

## Example
~~~
bad:  ```          then  max_guests: 8  then  ```
good: ```yaml      then  max_guests: 8  then  ```
~~~

## Limits
Covers fenced blocks that hold code, a shell command, configuration, or data in a named format. A plain fence that holds a drawing, a tree, aligned columns, bars or program output holds no language and stays untagged; a fence whose language tag names a form such as `diff` counts as tagged.

## Validator
For each fenced block, read its opening fence and its content. Flag a block whose opening fence has no info string and whose content is code, a command or configuration. Validator question: does every fence of code or configuration name its language?

## Patch output
When auditing a target with an untagged fence of code or configuration, emit one patch (`rule_id: S-41`, `location.section` + `line_hint`, `current` = the opening fence, `proposed` = the opening fence with the language tag, severity low). The language is readable from the content in the clear case, so no `needs_human` flag there; where the content fits two languages, set `needs_human: true`.
