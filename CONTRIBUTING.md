# Contributing to Rooted

Rooted is a Claude Code plugin marketplace rooted in evidence. Contributions are welcome — with one hard rule.

## The rule

Every rule, checklist item, or review criterion — whether newly added **or edited** — says what it rests on, and a claim rests on a test that could have refuted it. The method is [`references/method.md`](plugins/evidence-based-authoring/skills/scientific-method/references/method.md) of the `/scientific-method` skill; in short, a statement is one of four kinds:

- **A claim** — "this technique works better" — names its measure, what it is compared with, the conditions it is made for, and the outcome that would refute it. It carries a test: a study you opened, with its comparison, measure, sample and result in view — for a peer-reviewed study its abstract suffices, and the record says so — or a test of your own in the repository. A study whose comparison or measure is another one than the claim's tests a neighboring question: the record keeps it in the field `beside`, with what it showed, and it supports nothing. A claim about one event — what caused one failure — names instead its rival explanations and the trace that tells them apart.
- **A norm** — a standard, a specification, official documentation, a tool's rule — is cited by issuer, version and place. It shows that a practice is accepted; whether the practice works better is a separate claim.
- **A decision** — a goal, a priority, a matter of taste — is recorded under its owner, with what it is for.
- **A definition** is recorded with its term.

A claim with no test yet is a hypothesis: it goes to its skill's list of hypotheses with its refuting outcome. A rule needed before its test exists is in force as the repository owner's decision, and its claim waits in that list for its test. A claim for which no refuting outcome can be named is an opinion and stays out.

Cite a source in the form anyone can open: an arXiv ID or DOI, an RFC number or a link to the specification, a linked commit. A source that cannot be fetched cannot be re-verified — by a reviewer, by a later reader, or by the reader that checks the record.

## A rule of your own

A rule of your own enters on a test of your own:

1. Commit the hypothesis: the measure, the comparison, the scope, the refuting outcome, the threshold and the number of runs.
2. Run the same work with the technique and without it, and keep every run.
3. Commit the result with the conditions it was obtained under and what checked the measure; a comparison of shares names its test and its p-value or interval. A claim about a model's behavior at the standing `supported` or `law` carries the field `review`, the term at which its record is read again: the retirement of the model version its test or bounds name, or, where they name none, a date twelve months after the latest run of its tests, the source's date standing in for runs it leaves undated.

The result decides the standing:

- the run failed its own checks — its prompt, stand or judge did not pass the check made of it: the run is recorded with the check it failed, and the standing stays;
- the claim held: it enters as a rule with the bounds of its test;
- it failed once: it waits in the list, the failure recorded;
- the tests disagree: it is contested and waits, both sides recorded;
- it failed repeatably: it is refuted, and the record stays.

`check_record.py --staged` reads the order from history and rejects a result whose hypothesis was not committed before it, a supported claim or law whose scope names a model version listed in [`references/model-versions.md`](plugins/evidence-based-authoring/skills/scientific-method/references/model-versions.md) and carries no `review`, a hypothesis that names a published source in `test`, which holds only the test of our own it plans, and a claim at another standing that names there a source read about and not yet opened. A record whose term has come prints as a `DUE` line and fails no commit.

## When the rule comes from a book or a blog

A practitioner text is where a formulation comes from; the rule's claim stands on a test, or waits as a hypothesis until one is found. Three steps:

1. Word the claim so that it can fail.
2. Find the study that tested it, open it, and rest the rule on that test — or run the test yourself. Where no test is found, the claim waits as a hypothesis, and the rule enters as its owner's decision under § The rule.
3. Name the practitioner text on the rule's provenance line as the formulation the rule follows. Attribution lives on that line alone (`C-E2`), and the rule rests on the record of step 2.

Worked example: the "one thesis per card" rule was formulated by the Zettelkasten literature, whose own pages call it "a guiding compass" with "no clear litmus test". The candidate test is Dense X Retrieval (Chen et al., EMNLP 2024, [arXiv:2312.06648](https://arxiv.org/abs/2312.06648)): its Table 3 gives proposition-level indexing a higher average Recall@5 than passage-level indexing for four dense retrievers, SimCSE 34.3 to 46.3 among them, and names no test, p-value or interval that tells these differences from chance. So the rule, `C-B1`, is in force as the repository owner's decision, its claim waits as the hypothesis `H-C-B1` in the skill's list, and the Zettelkasten pages are named as its formulation.

## Before you open a PR

Find the smallest change that solves the problem. Then run the checks of `AGENTS.md` § Quality Gate. Enable the repository's hooks once per clone — `git config core.hooksPath .githooks` — and the layout check, the rule index check, the record check, the coverage check and the spelling check run on the content of every commit. The rule index check, `check-rule-index.py`, compares each plugin's `rule-index.json` with the rule ids its files hold: run it with `--write` after you add, move or rename a rule, and give a rule that left a line in the `moved` block. The spelling check, `check-spelling.py`, refuses a British form that the commit brings in: the repository writes American English. A line that a commit only respells from British to American needs no new record and no new quote: the record check and the coverage check read the same list of spellings.

The hooks also run `check-private-words.py`: it refuses a commit whose added lines or whose message carry an entry of your private word list — a name, a home path, an employer. The list is a file outside the repository, one regular expression a line; name it once per clone with `git config rooted.privateWords <path>`. A clone without the key passes the check.

## What we accept

- New skills, agents, or checklists — each rule inside with its record
- Improvements to existing skills — same requirement on every line they add or change
- Corrections to references, examples, or evidence that is out of date; a test that goes against an existing rule
- Infrastructure and tooling that keeps the records checkable

## What we reject

- A claim presented as a finding with no test behind it, whoever or whatever proposed it
- Rules with "best practice" or "everyone knows" as the only ground
- A claim whose only ground is a paper that states the rule without testing it, or a source nobody opened

## Code of conduct

Be direct, be cited, be kind. A disagreement about a claim resolves by a test; a disagreement about a decision resolves by argument and the owner's word.
