---
title: English prose uses simple verb forms, plain verbs and short noun phrases, so that each sentence has one parse
rule_id: S-44
applies_to_target: [context-file, skill, agent-prompt, doc, answer]
check_kind: semantic
severity_default: low
---

# English prose uses simple verb forms, plain verbs and short noun phrases, so that each sentence has one parse

## Thesis
English prose prefers the simple tenses and the imperative. A perfect or a progressive form stays only where its time relation is the claim, as in "the job has failed twice since Monday". A main verb takes at most one auxiliary before it: "the agent must check the file", not "the file must have been checked". A clause that opens with an "-ing" form does not hang on the end of a sentence, as in "..., making the check faster". Its claim is written as a sentence of its own.

A phrasal verb that has a one-word equivalent becomes that word: "learn", not "find out". A phrasal verb that the trade uses as a term, such as "roll back" or "log in", stays. A noun used as a verb gets a verb: "do it", not "action it". A verb that the trade says, such as "commit" or "grep", stays.

A noun cluster holds at most three nouns, and a longer one is unpacked with a preposition or a verb. In Russian, a chain of three or more nouns in the genitive case is broken the same way. A compound modifier before a noun takes a hyphen: "a read-only check". A "with" that could mean having, together with, or by means of is replaced by the verb of the relation: "use the script to run the check".

## Rationale
A standard for technical writing for readers with limited English limits the verb forms to the simple tenses, the imperative and one auxiliary, and it replaces a phrasal verb with one word. It gives its reasons for the other limits. The words of a long noun cluster can connect in more than one way, so the cluster becomes ambiguous. An "-ing" form can do several jobs in a sentence and often makes it ambiguous or long. A hyphen shows which words of a modifier belong together, and "with" can mean three relations. That these limits help the readers of these texts is a hypothesis of this skill (H-S-44).

In a study of Russian federal laws read by 41 readers with legal training, long noun phrases were the second-largest contributor to an integral difficulty score, after a low share of verbs.

## Example
```
bad:  The plumber found out the boiler pressure valve fault, making the repair urgent.
good: The plumber learned that the pressure valve of the boiler was faulty. The repair is urgent.
```

## Limits
Covers the prose of every target type: answers, documents and instruction files. Code, quoted text, command lines, citations, headings and table cells keep their own form. The clauses on tenses, auxiliaries, "-ing" clauses, phrasal verbs, nouns used as verbs, hyphens and "with" cover English alone. The clause on noun clusters covers Russian as well. In the Russian study, gerund phrases did not make a text harder, so the rule sets no limit on them in Russian. No measurement covers the English clauses, which rest on a standard for technical writing, and the Russian study measured legally trained readers of statutes.

## Validator
Read each English sentence of the prose. Flag a perfect or a progressive form whose time relation the sentence does not need, a main verb with two or more auxiliaries before it, and a clause that opens with an "-ing" form at the end of a sentence. Flag a phrasal verb that has a one-word equivalent, and a noun used as a verb, unless the trade uses that phrasal verb or that verb as a term.

Flag a noun cluster of four nouns or more, and in Russian a chain of three or more nouns in the genitive case. Flag a compound modifier before a noun that lacks its hyphen, and a "with" whose relation the sentence leaves open. Validator question: does every sentence use a simple verb form, a plain verb and short noun phrases, so that it has one parse?

## Patch output
When auditing a target whose sentence breaks one of these clauses, emit one patch (`rule_id: S-44`, `location.section` + `line_hint`, `current` = the sentence, severity low) proposing the simple form, the one-word verb, the unpacked noun phrase, the hyphen or the verb of the relation. Whether a time relation is the claim, and whether the trade uses a word as a term, are reading calls, so set `proposed: null` and `needs_human: true`.
