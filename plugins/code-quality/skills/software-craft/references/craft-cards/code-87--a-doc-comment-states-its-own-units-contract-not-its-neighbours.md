---
title: A doc comment states its own unit's contract, and another unit appears in it only as a dependency, never as the subject that does something
rule_id: CODE-87
domain: code
step: [document, review]
applies_to: [universal]
triggers: ['^\s*([rR]?"""|/\*\*|///)|^//\s*[A-Z]\w*\s']
scope: file
check_kind: semantic
severity_default: suggestion
---

# A doc comment states its own unit's contract, and another unit appears in it only as a dependency, never as the subject that does something

## Thesis
A doc comment states the contract of the unit it documents: what an instance of a type represents or provides, what a routine returns or, for a routine called for its side effects, what it does. Its first sentence states that unit's own responsibility and names no other class. Another unit appears in the doc only as a dependency of this one, as what this unit takes, holds, returns or calls, and what that neighbour does is left to the neighbour's own doc: a sentence whose subject is another class doing something marks the defect. A doc that turns out to be entirely about its neighbours documents a shallow pass-through; the doc is deleted, and inlining the unit into its callers is considered.

## Rationale
A caller reads a doc comment to use the unit without reading its code, so the doc of a type explains what each instance represents or provides, the doc of a routine what it returns or does, and its opening sentence names the declared symbol. A sentence about what a neighbour does states the neighbour's contract a second time, in a place that drifts when the neighbour changes and the documented unit does not, and it tells the caller nothing about the unit he holds. A doc with nothing to say but what its neighbours do shows a unit that adds nothing of its own between its callers and those neighbours.

## Example
```rust
bad:  /// The OrderStore loads orders, and the PriceTable computes their totals.
      pub struct Checkout { store: OrderStore, prices: PriceTable }
good: /// A Checkout turns a cart into a placed order whose total is final.
      /// Reads orders from an OrderStore and prices from a PriceTable.
      pub struct Checkout { store: OrderStore, prices: PriceTable }
```

## Limits
The rule reaches doc comments, the comments a language's documented convention attaches to a declaration; comments inside a body are outside. A neighbour named as what this unit takes, holds, returns or calls passes, as does a cross-reference link to the neighbour's doc. A unit whose own contract is to coordinate others, such as a facade or the code that wires a program's components, states that coordination as its responsibility and may name what it coordinates; a sentence that restates what each coordinated unit does is still the defect. The rule flags the doc and names the unit as a candidate for inlining; whether to inline the unit is a question of its design, outside the rule. A documentation convention in the project context that prescribes describing collaborators rejects the finding.

## Validator
Grep the added lines for the opening of a doc comment. Open the file and read each doc comment the change adds or changes together with the declaration it documents. Mark the first sentence when it names another type, class, module or service, and mark each sentence whose grammatical subject is such a unit and whose verb states what that unit does. Where every sentence is marked, the doc is entirely about neighbours. **Does a doc comment the change adds or changes open on another unit, or carry a sentence whose subject is another unit doing something, instead of stating its own unit's contract?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: CODE-87`, severity suggestion, `file`, `symbol`, `code` = the doc comment and its declaration quoted verbatim from the diff, `fix` = the doc comment restated as its own unit's contract with the neighbour named as a dependency, or, where nothing of the unit's own remains, the doc deleted and the unit named as a candidate for inlining, in the file's language, `rationale` = names the neighbour whose behaviour the doc states and the contract of the documented unit that it leaves out).
