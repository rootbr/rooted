# Plain-language standards against the house writing rules

This folder compares ASD-STE100 Simplified Technical English, Issue 9 (2025), with the repository's writing rules, and holds a Russian controlled vocabulary built from Russian sources.

## The STE comparison

Each file gives the 61 items of STE Part 1 (53 writing rules and 8 general recommendations) one verdict against one set of rules: `covered`, `partial`, `conflict`, `absent-applicable` or `absent-not-applicable`. Each verdict carries anchors into the rules it was judged against, as those files stood at commit `2497be08`, and, where a change would help, a proposal.

| File | Set of rules judged against |
|--|--|
| `ste-vs-handing-over.json` | the skill `handing-over-to-readers` and the operator's style rules (`global.md`, sections Style, Screen and Voice) |
| `ste-vs-prose-cards.json` | the 50 rule cards of `auditing-ai-context` that apply to answers and documents |
| `ste-vs-context-cards.json` | the 51 rule cards of `auditing-ai-context` that apply to context files, skills and agent prompts |

The owner approved thirteen proposals from this comparison on 2026-12-16. The clauses that carry them, each with its source and record, are listed by skill:

| File | Clauses |
|--|--|
| `rules-handing-over-to-readers.md` | the "Rules and data" table of the clauses added to `handing-over-to-readers` |
| `rules-auditing-ai-context.md` | the "Rules and data" table of the clauses added to the rule cards of `auditing-ai-context` |

STE is the property of ASD, and its license forbids redistribution: the files restate each rule in their own words and quote no more than a rule's short statement. The STE text itself is kept outside the repository.

## The Russian vocabulary

The vocabulary serves plain Russian in reports, instructions, explanations and questions that an agent writes to an engineer: one word, one meaning, and each barred word has one approved replacement. It was built in two passes. The first drew only on Russian norms, style guides and reader research. The second compared that list with the STE dictionary and with section 8.2 of ГОСТ Р 58049-2017 («Упрощённый технический русский», a controlled Russian modeled on STE) and added what the first pass missed; the Russian words of the second pass are chosen by the review, not taken from either reference.

| File | Content |
|--|--|
| `ru-norms-sources.md`, `ru-norms-candidates.json` | national standards (ГОСТ Р 2.105-2019, ГОСТ 1.5-2001, ГОСТ 19.106-78, СТБ 2595-2021), the Ministry of Justice drafting instructions, Federal Law 53-ФЗ and the Accounts Chamber plain-language guide, with the candidate entries they give |
| `ru-style-sources.md`, `ru-style-candidates.json` | editors and style guides (Nora Gal, Chukovsky, Rozental, the RANEPA plain-language guide, the Microsoft Russian style guide), the HSE 2020 reader study of Russian laws, frequency and learner word lists, with the candidate entries they give |
| `ru-gaps-sources.md` | the two references of the second pass: the STE dictionary and ГОСТ Р 58049-2017 section 8.2 |
| `ru-vocabulary.json` | the vocabulary: 218 entries with `term`, `is`, `not`, `why`, `source` and `standing` (`norm`, `evidence`, `advice` or `proposal`) |
| `ru-vocabulary-review.md` | every change both passes made, with its reason, and the owner's answers to its open questions |

The vocabulary is a list of terms that `handing-over-to-readers/scripts/build_page.py --terms` reads as it stands: the builder holds a page to `term`, `is` and `not` and ignores `pos`, `why`, `source` and `standing`.

Two entries rest on a measurement of readers (the HSE 2020 study: verbs over verbal nouns, short noun phrases), and the second of them carries `norm`, since ГОСТ Р 58049-2017 also prescribes it. The others rest on a norm, on an editor's advice or on a proposal that names the principle it applies.
