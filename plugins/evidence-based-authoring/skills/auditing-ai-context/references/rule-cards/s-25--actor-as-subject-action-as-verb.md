---
title: An action is named by its verb, and an actor that is known and material is the subject of that verb
rule_id: S-25
applies_to_target: [context-file, skill, agent-prompt, doc, answer]
check_kind: semantic
severity_default: low
---

# An action is named by its verb, and an actor that is known and material is the subject of that verb

## Thesis
An action is named by its verb, not by a noun of the action that a light verb carries: "check the file", not "perform a check of the file", and «проверить», not «осуществить проверку». This holds in English and in Russian wherever a verb of the same root exists, whether or not the sentence names the actor. Where the actor is known and material to the reader's decision, the actor is the grammatical subject of the verb, so an agentless passive that hides that actor is rewritten. In an instruction file, each instruction shows in the active voice who acts: the agent, a named sub-agent, a script, a hook or the user. A passive stays only where the actor is unknown or does not matter to the reader.

## Rationale
A noun that stands in for an action is read more slowly than other nouns. In an eye-tracking study of 80 readers, nominalizations raised total reading time (β = 0.131, SE = 0.015, t = 8.911) and were skipped far less often than other nouns (β = -0.536, z = -16.087, p < .0001). This result reverses the general pattern that nouns are read faster than other words. Against other word classes on total reading time, nominalizations run β = 0.053, t = 6.80, and finite verbs run β = 0.016, t = 2.55. The saving is in reading effort, and every reader gains it each time the sentence is read.

In a study of Russian federal laws read by 41 readers with legal training, a low share of verbs among all words was the largest single contributor to an integral difficulty score, with an 18 % share, and long noun phrases came second. A standard for technical writing names each action by a verb, because a verb describes an action more clearly than a noun, and it asks for the active voice. In an instruction file, a passive such as "the file is audited" leaves unnamed whether the agent, a sub-agent, a script or the user acts. That a verb and a named actor help the readers of these texts is a hypothesis of this skill (H-S-25-verb, H-R-22-mood).

## Example
```
bad:  A decision was made regarding the cancellation of the booking.
good: The office cancelled the booking.
bad:  Perform a check of the tire pressure before the trip.
good: Check the tire pressure before the trip.
```

## Limits
The measurement is reading time, not understanding: on the same texts, comprehension did not move — "84% of all questions after original excerpts were answered correctly", against 88% for moderately and 87% for strongly rewritten versions — and "Just because some parts of the texts are read considerably slower does not mean that they are not comprehended at all". The reading-time gain from rewriting into verbs is itself fragile: "If the reading times for the baseline models are used, no significant effects can be shown", and at text level only the strong rewrite is read faster (β = -0.157, t = -2.58) while the moderate one is not. The genre is German jurisdictional texts — court decisions, press releases and newspaper articles — read by 80 students with no legal background, the rewritten court-decision excerpts by 40 of them. On the passive side the trigger is deliberately narrow: "sometimes the agent is not relevant or is unknown, and in these cases, a structure allowing it to be omitted may be useful", so an agentless passive is not itself the defect, and no surface heuristic finds passives reliably — "none of the elements of the heuristic is necessary and all of them are jointly insufficient to reliably identify passives".

The Russian study gave legally trained readers one fragment of a statute for each syntactic parameter, so it bears on verbs against nouns in Russian legal text alone. No measurement covers instruction files or a model reader, so for them the rule rests on a standard for technical writing and not on a measurement. Code, quoted text, command lines and citations keep their own form. A noun that names a thing rather than an act, such as "a commit" or "the deployment", stays a noun.

## Validator
For each noun that names an action, most often after a light verb such as "perform", "make", "carry out", «осуществлять» or «производить», check whether a verb of the same root states the action. Flag the noun where such a verb exists, whether or not the actor is named. A grep for `-tion`, `-ment`, `-ние` or `was <participle>` locates candidates but decides nothing.

For each agentless passive, ask two questions in order: is the actor known from the surrounding text, and would the reader's decision change if the actor stays unnamed? Flag the passive only where both answers are yes. In an instruction file, the second answer is yes wherever the passive hides whether the agent, a sub-agent, a script, a hook or the user acts. Validator question: is every action named by its verb, and is every known, material actor the subject of that verb?

## Patch output
When auditing a target that names an action by a noun, or that keeps a known, material actor out of the subject position, emit one patch (`rule_id: S-25`, `location.section` + `line_hint`, severity low) proposing the verb or the actor-as-subject rewrite. Whether the actor is material, and whether the construction is a passive at all, are reading calls, so set `proposed: null` and `needs_human: true`.
