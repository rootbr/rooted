---
title: Topology is rendered as arrow-notation text, not Mermaid or ASCII art
rule_id: R-23
applies_to_target: [context-file, skill, agent-prompt]
check_kind: mechanical
severity_default: low
---

# Topology is rendered as arrow-notation text, not Mermaid or ASCII art

## Thesis
Describe data flow, hierarchies, and process diagrams using compact text notation — `A → B → C[]`, `Hierarchy: parent → child → grandchild`, `Flow: ingest → parse → emit` — rather than Mermaid fences or ASCII boxes.

## Rationale
Mermaid diagrams appear only twice across 328 surveyed instruction files: it is not the convention, and a file read without a renderer shows its reader the fence's syntax rather than a picture. A model plans from a Mermaid flowchart about as well as from prose: given the same workflow as text, as pseudo-code or as a Mermaid flowchart, three models of 2024 planned with success rates a few points apart and no format ahead for every model. A box drawn in characters is the weaker form: in a 2024 test, models recognised single letters drawn in characters at no more than 25.19% across 36 classes. Arrow notation keeps the topology in plain text that both readers parse.

## Example
```
bad:  a mermaid fence: graph LR; A --> B --> C
good: Flow: A → B → C
```

## Limits
Covers diagram rendering only. A diagram that is genuinely load-bearing and cannot be linearized may warrant author review rather than a silent rewrite, but arrow notation covers the common flow, hierarchy, and pipeline cases. A fenced picture that the file shows as the form its agent draws for a human reader — an example tree, table or figure of the agent's output — describes no topology to the model and is out of scope.

## Validator
Search for Mermaid fences (` ```mermaid `) and large ASCII boxes. Pass a block the file presents as an example of what its agent draws for a human reader. For each other occurrence, propose the equivalent text-arrow notation.

## Patch output
When a Mermaid fence or ASCII diagram appears outside an example of the agent's output, emit one patch (`rule_id: R-23`, `location.section` + `line_hint`, `current` = the diagram, severity low) proposing the arrow-notation text equivalent.
