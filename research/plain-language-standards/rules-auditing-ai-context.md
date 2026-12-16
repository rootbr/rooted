# Plain-language clauses of auditing-ai-context

On 2026-12-16 the repository's owner approved thirteen proposals that came from comparing ASD-STE100 Simplified Technical English, Issue 9, with the house writing rules in `ste-vs-prose-cards.json` and `ste-vs-context-cards.json`. This file is the table of the clauses that those proposals added to the rule cards of the skill `auditing-ai-context`. Each row names a clause by the id of its line in `plugins/evidence-based-authoring/skills/auditing-ai-context/maintenance/rule-cards-provenance.md` or `skill-provenance.md`, where its record and the quotations of its card stand. A claim that a clause helps the readers of these texts waits as a hypothesis in `maintenance/pending-evidence.md` of the same skill.

The two norms behind most rows are ASD-STE100, Issue 9, 2025-01-15, Part 1, and ГОСТ Р 58049-2017, section 8.2. Both were read first-hand in copies kept outside the repository, and `ru-gaps-sources.md` describes them. Neither measures a reader, and both are written for the maintenance documentation of aircraft. A row that carries one of them to the prose of an agent is therefore a transfer, and the owner's decision carries it.

## Rules and data

One row per clause. The kind of record follows the ground of the clause. The fit is to a reader with B2 English, or a model, that reads an answer, a document or an instruction file of this repository.

| Clause | Proposal | STE item or GOST clause | Kind of record | Fit | Bound |
|--|--|--|--|--|--|
| S-25 § verb: an action is named by its verb, in English and in Russian, whether or not the actor is named | П1 | STE rules 3.7 and 1.13, ГОСТ Р 58049-2017 clause 8.2.3.10, and beside them the HSE 2020 study of Russian laws, in which a low share of verbs was the largest single contributor to difficulty | `norm` | `transfer` | A noun that names a thing, such as "a commit", stays a noun. The HSE study read statutes with 41 legal professionals and measured the share of verbs across a text. |
| S-25 § instruction files: each instruction shows in the active voice who acts | П2 | STE rule 3.6, ГОСТ Р 58049-2017 clause 8.2.3.13 | `norm` | `transfer` | A passive stays where the actor does not matter to the reader, a looser bound than the unknown actor of rule 3.6. |
| S-43 § one instruction: one instruction in a sentence | П2 | STE rule 5.2, ГОСТ Р 58049-2017 clause 8.2.5.2 | `norm` | `transfer` | Two actions that form one act, such as reading a line and quoting it, share a sentence. |
| S-43 § semicolon: no semicolon in prose | П6 | STE rule 8.1 | `norm` | `transfer` | Headings count as prose. Table cells, code, command lines and quotations keep their semicolons. |
| S-43, the card: its clause on claims reaches instruction files | П2, П6 | the owner's decision | `decision` | none | The clause on claims stays a house default with no measurement. |
| S-35 § full sentence: subject, verb, articles and "that" kept, no contractions | П3 | STE rules 4.2 and 4.5 and general recommendation GR-1 | `norm` | `transfer` | A heading, a table cell, a list label and an arrow trail keep their sentence fragments. In an instruction file, a sentence fragment that keeps its verb, its modal strength and its object passes. |
| S-35 § Latin abbreviation: "for example", "that is", "and so on" | П4 | STE general recommendation GR-6, ГОСТ Р 58049-2017 clause 8.2.3.15 | `norm` | `transfer` | The clause covers Latin abbreviations alone, and in Russian «и т. д.» and «т. к.». |
| S-35, the card: its register and surface rules reach instruction files | П3, П4 | the owner's decision | `decision` | none | The legal-register measurement of the card bears on plain wording alone. |
| S-34 § person in general: "they" for a person in general | П9 | STE general recommendation GR-7 | `norm` | `transfer` | "He" or "she" stays for a named person with that pronoun. |
| S-34 § one sense one name: one sense per term, one name per thing, one wording per recurring step, a coined term defined at its first use | П11 | STE rules 1.3, 1.10, 1.11, 6.2 and 9.4, ГОСТ Р 58049-2017 clause 8.2.3.7 | `norm` | `transfer` | The audit reads one file at a time. For a file of a skill, the validator also reads its `SKILL.md`. |
| S-34, the card: its pronoun and term rules reach instruction files | П9, П11 | the owner's decision | `decision` | none | The pronoun measurements concern short passages, not technical terms across sections. |
| S-44: the English grammar of STE | П7 | STE rules 1.7, 2.1, 3.2, 3.4, 3.5, 8.2 and 9.3 and general recommendation GR-2, ГОСТ Р 58049-2017 clause 8.2.3.10 for Russian noun chains | `norm` | `transfer` | The clauses cover English alone, except the clause on noun clusters. The card sets no limit on Russian gerund phrases, which did not raise difficulty in the HSE study. |
| S-04 § condition first: an instruction to the reader opens on its condition | П12 | STE rule 5.4, ГОСТ Р 58049-2017 clause 8.2.7 for a warning | `norm` | `transfer` | A situation that only says which things an action applies to stays a qualifier of its object. |
| R-22 § mood: a step of the agent is an imperative, and the action of a script, a hook or another agent is indicative with that actor as subject | П2 | STE rule 5.3, ГОСТ Р 58049-2017 clause 8.2.5.3 | `norm` | `transfer` | The clause covers context files, skills and agent prompts, briefs among them. |
| R-22 § notes: a note, a parenthesis or a Limits paragraph gives information only | П2 | STE rule 5.5, ГОСТ Р 58049-2017 clause 8.2.3.19 | `norm` | `transfer` | An instruction found there moves into the rule it qualifies. |
| R-22 § condition first: a condition that the reader must know before acting opens its instruction | П12 | STE rule 5.4 | `norm` | `transfer` | The card's measurement compared a situation in a qualifier of the object with the same situation in an opening if-clause: 78.0 % against 64.2 % on claude-opus-5 and 71.6 % against 35.6 % on claude-sonnet-5. No arm placed the clause after the command. A scope stays a qualifier. |
| R-21 § paragraph: one topic and at most six sentences | П5 | STE rules 6.4, 6.5 and 6.6, ГОСТ Р 58049-2017 clause 8.2.6.2 | `norm` | `transfer` | The cap of three sentences binds a paragraph that carries one argument in place of a list. A list, a table and a code block are outside both caps. |
| R-62 § warning: **Warning:**, the command or its condition, then the consequence and whether it is reversible | П10 | STE rules 7.1, 7.2 and 7.3, ГОСТ Р 58049-2017 clause 8.2.7 | `norm` | `transfer` | The owner's decision fixes one label for an action that can lose data or is irreversible. Rule 7.1 allows another signal word where the three parts stay. |
| R-11 § verb: a verb in place of its verbal noun is a safe compression | П1 | STE rule 3.7 | `norm` | `transfer` | The compression keeps every proposition of the line. |
| R-11 § fragment: a sentence fragment is safe only with its verb, its modal strength and its object | П3 | STE rule 4.2 bars every omitted word, and the owner keeps the bounded fragment | `decision` | none | The sentence fragment drops its subject only where the agent acts throughout. |
| R-11 § abbreviation: a Latin abbreviation is no safe compression | П4 | STE general recommendation GR-6, ГОСТ Р 58049-2017 clause 8.2.3.15 | `norm` | `transfer` | An abbreviation that the file defines at its first use stays a safe compression. |
| R-47 § coined term: a reference file defines a coined term again or uses its plain description | П11 | STE rule 1.10 | `norm` | `transfer` | The clause covers a reference file of a skill. |
| rule cards § plain form: the edited cards follow the clauses in their own prose | П3, П4, П6, П9 | the owner's decision | `decision` | none | The examples were rewritten as well: S-03, S-12, R-22 and R-62 join no two clauses by a semicolon. |
| SKILL.md § Phase 1, the plain-language cards: instruction files run S-25, S-34, S-35, S-43 and S-44 | П1 to П7, П9 to П12 | the owner's decision | `decision` | none | Gate mode runs these cards and R-21 and R-62 on a rewritten passage of prose, with R-22 on an instruction file and S-04 on a doc or an answer. |
| SKILL.md § plain form: `SKILL.md` follows the clauses in its own prose | П3, П4, П6 | the owner's decision | `decision` | none | The description keeps every trigger within its limit of 1,024 characters. |

## Hypotheses

| Proposal | Hypothesis in `maintenance/pending-evidence.md` |
|--|--|
| П1 | H-S-25-verb |
| П2 | H-R-22-mood |
| П3 | H-S-35-full-sentence, and H-R-11-fragment for the bounded sentence fragment |
| П4 | H-S-35-Latin-abbreviation |
| П5 | H-R-21-paragraph |
| П6 | H-S-43-semicolon |
| П7 | H-S-44 |
| П10 | H-R-62-warning |
| П11 | H-S-34-one-sense-one-name |
| П12 | H-R-22-condition-first |

П9 claims no effect on understanding: a "he" for a person in general names a gender that the text does not mean, and no hypothesis waits for it. П8, the American spelling of the repository, and П13, the defects of the checks of `handing-over-to-readers`, change no rule card of this skill.
