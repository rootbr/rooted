# Craft-cards taxonomy & corpus schema

Out-of-runtime maintainer doc; `maintenance/scripts/validate-craft-cards.py` validates the controlled vocabulary below facet by facet. Neither consumer receives this file: the developer agent receives the cards block `scripts/select-cards.py` selects for each step of its dispatch — id, title, path, Thesis, Limits — and the review workflow passes a card to its finder. Paths in this document are relative to `plugins/code-quality/skills/software-craft/`.

This corpus is a specialization of `plugins/evidence-based-authoring/skills/auditing-ai-context/references/kb-card-specification.md` for two consumption models of one card. The developer agent receives the cards a script selects for its dispatch — the base specification's facet filter, then the cards whose `triggers` match the write zone or the task and brief, ranked and capped per step — and opens a whole card only to apply its Validator or Example to a named decision or edit. The review finder receives one card, dispatched whole, and reads it in isolation with the diff hunks whose added lines matched the card's triggers, the inventory, and what the card's `scope` lets it open. The deltas from the base specification follow from serving both.

## How this corpus specializes the KB card spec

| Spec feature | Here | Why |
|--|--|--|
| `links` + linker | dropped | a card is selected by facet and triggers or dispatched; it is never traversed |
| `tags` (grep index) | dropped | the selection script matches `triggers` against the write zone and the task or brief, and the pre-pass against the diff; no agent greps the pool |
| Facets (retrieval filter) | kept as `step` and `applies_to`, which the selection script filters by step and by language; added as `triggers`, which both the selection script and the finder's dispatch match, and the finder's reading-budget facet `scope` | two consumers, one facet set on one card |
| `confidence` facet | dropped from the card; recorded in the provenance map | neither consumer weighs evidence strength at runtime |
| Inline citation | no citation in the card; the provenance map, keyed by `rule_id`, carries the full citation, every quoted statement and the caveat on the evidence's scope (Provenance); the report renderer and `scripts/craft-cards.py --provenance` read it | no consumer opens a source at runtime: the finder applies the Validator, the verifier weighs what it opens in the repository, the developer implements to Thesis, Limits and Validator. The corpus conforms to C-A5. The prose stays attribution-free, as C-E2 requires: a tool, a PEP, a library or a style guide is named in Thesis, Rationale, Limits or Validator only as the subject of a fact the card depends on — a configuration key the Validator reads (a disabled Ruff or Pylint rule, a `target-version`), a version floor, the documented behaviour of the library the card governs — and never as the holder of a position ("Ruff says", "PEP 8 recommends", "this card follows"); a split between sources is stated as positions without their holders, and the provenance line carries the holders |
| `## Example` form (C-F3) | a fenced `bad:` / `good:` pair in one of five languages, defined under Body block schema | a three-line everyday-domain pair cannot carry a programming defect; the reader is a programmer and the defect is the card's own. A documented deviation from C-F3 |
| Numbers in claims | kept in the card | C-E3: the number is the load-bearing part |
| Self-containedness (group C) | strict: no sibling-rule ids, no "the skill", no "see above", no author, book or blog | each reader sees only its card plus the hunks and the inventory, or the card plus its task |
| Cross-card concerns (ownership / defer, conflict priority) | in `scripts/craft-review-workflow.js` (`DEFER_TO`, `DOMAIN_PRIORITY`), keyed by `rule_id` / `domain` | orchestration belongs to the workflow, and the atom stays free of it |

## Frontmatter fields

Exactly these keys, all required, in this order; the validator rejects any other key or order.

| Field | Meaning |
|--|--|
| `title` | the rule as one complete, checkable declarative claim (C-A1); identical to the H1 |
| `rule_id` | stable id `<PREFIX>-NN`, two digits, or three once a prefix passes 99 cards; the finder stamps it on every finding and the workflow dedups and applies ownership by it. A finding is `<rule_id>.<ordinal>` |
| `domain` | the owning topic group; decides conflict priority. In the universal corpus the prefix and the domain agree by the table under Allowed values; a language corpus card takes any domain of that table, `concurrency` and `security` among them (Language corpora) |
| `step` | inline list of the moments in the developer's work at which it loads the card — `design` on its design dispatch, the rest on its implementation; the developer's retrieval facet |
| `applies_to` | inline list: `[universal]`, or the named scopes where the rule holds; a self-restriction (C-C3) |
| `triggers` | inline list of Python `re` patterns, each matched with `re.search` against one added line of the diff at a time in any language, or `signal:<name>` naming a structural signal the pre-pass computes; a card runs on a file when any pattern matches any added line or any hunk carries the named signal. `[]` means every diff and is reserved for a handful of always-on cards |
| `scope` | what the finder reads beyond the matched hunk |
| `check_kind` | `mechanical` or `semantic`, defined under Allowed values |
| `severity_default` | the severity the finder emits; the verifier calibrates |

Lists are YAML inline lists of quoted strings, `['a', 'b']`; `step` and `applies_to` values may be bare.

## Allowed values

| Facet | Value | Meaning |
|--|--|--|
| `rule_id` prefix, `domain` | `CODE-`, `code` | code inside a function: naming, comments, layout, routine shape, variables and numerics, control flow, table-driven and state-machine construction, generics |
| | `DSN-`, `design` | module design: complexity and depth, information hiding, coupling and dependency direction, duplication, inheritance and composition, patterns, mutable state, functional style, domain modeling |
| | `API-`, `interface` | interfaces: API design and use, contracts and assertions, evolution and deprecation |
| | `ERR-`, `errors` | errors and resilience: error and exception handling, defensive programming, fault tolerance, resource management, logging |
| | `TST-`, `tests` | tests: unit testing and test quality, test-first, test doubles, larger tests, property-based testing, the tests a change needs and leaves out, test speed and parallel runs |
| | `CHG-`, `change` | changing code: refactoring, smells, seams and characterization tests, large-scale change, small steps, technical debt |
| | `PRF-`, `performance` | diagnostics and performance: debugging, profiling and tuning, algorithm and data-structure choice |
| | `TOOL-`, `tooling` | tools and hygiene: build, warnings, static analysis, CI, dependencies, runtime configuration, internationalization and encoding |
| | `DOC-`, `docs` | reading and documenting: reading code, code review as author and reviewer, documentation beyond comments |
| | `INP-`, `input` | input and security hygiene: parsing and grammar-based input, security hygiene in ordinary code |
| | `ARCH-`, `architecture` | architecture: component cohesion and change coupling, stable dependencies between components, boundary enforcement and package structure, boundaries and adapters, composition root and wiring, services as components, architecture decisions and their record |
| | `META-`, `meta` | the quality of the project's own `config.md` invariants; a `meta` card dispatches onto that file alone |
| | no prefix, `concurrency` | concurrency: races, visibility, atomicity, locks, executors and thread pools, virtual threads; no universal prefix owns it, and a language corpus card may take it |
| | no prefix, `security` | security: injection, cross-site scripting, request forgery, authentication and authorization, cryptography, secrets, deserialization; no universal prefix owns it, and a language corpus card may take it |
| | `PROJ-`, `project` | a project card synthesized from a project's `config.md`; never shipped with the plugin |
| `step` | `design` | shaping a module, its interface, its data and its dependencies before code is written |
| | `implement` | writing the body of a routine, a type or a data structure |
| | `handle-errors` | deciding what code does on failure: exceptions or results, validation, resources, logging |
| | `test` | writing or changing tests |
| | `refactor` | changing structure while keeping behaviour |
| | `document` | writing comments, doc-comments, READMEs and change descriptions |
| | `review` | the shape, size and description of a change, as a review of the diff reads them |
| `applies_to` | `universal` | every mainstream language and paradigm; stands alone |
| | `object-oriented`, `functional` | a paradigm |
| | `public-api`, `service-boundary`, `library` | a boundary kind: an interface other code depends on, a process or network boundary, code shipped for others to call |
| | `exceptions`, `result-types`, `garbage-collected`, `manual-memory`, `static-types`, `dynamic-types` | a language trait: how failures propagate, how memory is reclaimed, when types are checked |
| | `tests`, `build-config`, `prose` | a file kind: a test file, a build or configuration file, a document |
| | `python`, `java` | a language corpus value: the rule holds because of that language's semantics, standard library or ecosystem; first in the list, followed by any other scope |
| `scope` | `hunk` | the added lines and their hunk context |
| | `file` | plus the whole file at HEAD or in the working tree |
| | `base-compare` | plus the base version via `git show <base_sha>:<path>` |
| | `callers` | plus usages of the changed symbols across the repository |
| `check_kind` | `mechanical` | the pattern or signal is the finding once one light context question is confirmed; routed to the `mechanical` tier |
| | `semantic` | the finder traces something (a call chain, a contract, a duplicate's divergence) before it can decide; routed to the `semantic` tier |
| `severity_default` | `critical` | data loss, a security breach — remote code execution, injection, auth bypass — or data corruption under normal operation |
| | `major` | a correctness bug, a resource leak that degrades over time, a concurrency defect that yields wrong results, a security defect that needs specific conditions, or a maintainability defect the card's evidence ties to failures or to measured cost |
| | `minor` | a performance cost, a clarity or design cost, missing error handling for an unlikely scenario |
| | `suggestion` | style, naming, documentation |
| `confidence` (provenance map only) | `high`, `moderate`, `low` | evidence strength recorded on the provenance line |
| fetch status (provenance map only) | `fetched`, `relayed`, `unfetched` | how the citation was verified from the authoring environment; a card's evidence is fetched or relayed |

`critical` is the top of the scale: a confirmed critical finding sets the review report's recommendation to Block. Rule ids carry two zero-padded digits, three once a prefix passes 99 cards, and are contiguous per prefix in shipping order; in the universal corpus a prefix is one domain, in a language corpus it spans every domain.

## Trigger discipline

- Broad beats narrow: a false trigger costs one finder that returns an empty array; a missed trigger costs a missed defect.
- A pattern is matched as the `triggers` row of the Frontmatter fields table defines, so it names the vocabulary of the defect as it appears across languages — the keyword family (`catch|except|rescue`), the call shape, the literal. A pattern that names one language's API matches the defect in that language and misses the same defect in every other, so a universal card avoids one; a language card may name its language's API (Language corpora). Escape parentheses (`'\b(catch|except|rescue)\b'`, `'[.]then\('`) and write a literal dot as a character class, so the pattern reads as a pattern rather than as a backslash path to a scanner. A pattern must compile; the validator compiles every one and rejects backslash-dot.
- A structural signal is named as `signal:<name>`, one of the names the design note lists under "Structural signals" and `scripts/static-craft.py` computes; the validator rejects a name outside that list. A signal is the trigger for a defect of shape — length, depth, arity, an empty block, a literal in an argument — that no vocabulary identifies.
- Prefer two to six triggers. A card takes `[]` only as the `triggers` row of the Frontmatter fields table defines.
- Triggers are case-sensitive except where a pattern says otherwise with `(?i)`.

## Body block schema (one schema across the corpus, C-F1)

In this order: `## Thesis` → `## Rationale` → `## Example` → `## Limits` → `## Validator` → `## Finding output`. Only the H1 precedes `## Thesis`; these six H2s are the only H2s, and the validator rejects a `## Source` block.

- `## Thesis` — the rule, one checkable claim, in the programmer's vocabulary: what the code must show, stated positively, in language-neutral terms.
- `## Rationale` — the mechanism and its numbers, attribution-free: why the defect costs what it costs, which property the rule restores. The Thesis or the Rationale carries every threshold, condition, identifier and qualifier the rule depends on.
- `## Example` — one fenced block tagged `java`, `python`, `typescript`, `go` or `rust`, holding a `bad:` line group and a `good:` line group, at most ten lines in total, with generic names. `{ ... }` or `...` marks an elided body and is the one non-code token allowed, so the `good:` half compiles in a plausible enclosing scope of that language once each elision gets a body; the fence carries plain code lines only. A `meta` card's fence is tagged `java` and holds the config's Markdown invariants, a `bad:` and a `good:` invariant, which the compile rule does not reach. Across the corpus the five languages rotate: no language carries more than a third of the examples and none fewer than a tenth; the validator reports the distribution.
- `## Limits` — when the pattern is correct: a documented project tolerance, a scope the rule does not reach, a language trait that changes the answer; for a contested rule, the condition that separates the cases, each side resting on its own evidence. The card's own bound, naming no sibling card. A tolerance stated in `project_context` rejects the finding; the Limits say which tolerance.
- `## Validator` — the operative check: what to grep in the hunk, what to open at the card's `scope`, what to trace, and one binary validator question in bold whose "yes" is the finding. Sentences are imperatives to the finder; the developer applies the same question to its own code before reporting.
- `## Finding output` — the consumer block (C-D2, one per card, one name per corpus). Its shape: "When the validator answers yes, the finder emits one finding (`rule_id: <ID>`, severity <severity_default>, `file`, `symbol`, `code` = <what to quote verbatim from the diff>, `fix` = <what the fix shows, in the file's language>, `rationale` = <what the rationale names>)." The `rule_id` in this block equals the frontmatter's. The developer reads the card whole and needs no second block.

## Filename

`<prefix lower-case>-NN--<slug>.md`, NN the digits of the rule id, the slug a lower-case ASCII kebab-case of the title's central claim, at most about sixty characters, in the shape `code-03--a-variable-is-named-with-a-word-not-a-single-letter.md`. Renaming a slug means renaming its provenance line; nothing else references it.

## Language corpora

A language corpus holds the rules that hold because of one language. Its ids take the corpus prefix with any domain of the Allowed values table, `concurrency` and `security` among them:

| Corpus | Directory | Prefix | Filename shape |
|--|--|--|--|
| Python | `references/craft-cards-python/` | `PY` | `py-NN--<slug>.md` |
| Java | `references/craft-cards-java/` | `JAVA` | `java-NN--<slug>.md`, three digits from `JAVA-100` |

A language card follows every rule of this schema except three:

- the `## Example` is one fenced block tagged with the corpus language (`python`, `java`);
- the Thesis may name that language, and no other;
- `applies_to` begins with the language value, followed by any other scope.

A trigger of a language card may name the language's API — `containsKey\(`, `ConcurrentMap<`, `@Retryable` — because the card reaches only files of its language, whose vocabulary is then the right net. A rule bound to a framework or library of the language — Spring, JPA and Hibernate, Jackson, Resilience4j — is admitted, because its triggers name that framework's API and so dispatch it only onto code that uses the framework.

The pre-pass dispatches a language card only on files of that language, and additionally on build and configuration files (`pyproject.toml`, `setup.cfg`, `pom.xml`, `build.gradle` and the like) when its `applies_to` also lists `build-config`. The validator checks a corpus with `--language python` or `--language java`. Each corpus has its own two maps of the shape Provenance defines: `craft-cards-python-provenance.md` and `pending-evidence-python.md`; `craft-cards-java-provenance.md` and `pending-evidence-java.md`. A Java card's provenance line names, in place of a topic's research note, the section of the Java review checklist the card was carded from, and the card and that line reconstruct everything known about the rule. `LANGUAGE_PREFIXES` in `scripts/cardlib.py` registers each language corpus by its prefix.

## Provenance

`craft-cards-provenance.md`, keyed by `rule_id` and never loaded at runtime, is the sole record of a card's sources. Its line holds every evidence citation — the document or tool, its section, rule id or clause, the `owner/repo path` of a document on GitHub, the URL, the fetch status and every quoted statement the card rests on — the topic and research note the card came from, the formulation source where a practitioner text supplied the wording, the reception (contested or not, and by whom), and the notes: the evidence strength, any ownership note, and the caveat on the evidence's scope, prefixed `caveat:`. The admissible evidence is an arXiv id or DOI, an IEEE or ISO/IEC standard by clause, the SWEBOK Guide V4.0 by section, an RFC by section, a language specification or official documentation page by section — a JDK Javadoc page by class and member, a JLS or JVMS section, a JEP, a Spring, Hibernate or Jakarta reference section among them — a jcstress sample, a SEI CERT rule id, a CWE id, an OWASP cheat sheet or ASVS item, a static-analysis rule id (a SonarSource RSPEC id, a PMD, Checkstyle, ESLint, Pylint, Ruff, `go vet`, clippy, Error Prone, SpotBugs or Semgrep rule name), or a fixture test path; a book, a blog, a talk or a course is named only as the formulation the rule follows. A limit of the rule itself belongs in the card's `## Limits`; a caveat on the evidence's scope belongs in the line's `notes`. The card carries no citation, and a reader finds its sources by `rule_id`: `scripts/craft-cards.py --provenance <RULE_ID>` prints the line, and `scripts/render-reports.py` takes the line's first citation as a finding's one-line source pointer. Round-trip rule: a card plus its provenance line plus its topic's research note reconstruct everything known about the rule.

A card that carries out a criterion of a research report cites, on its line, the criterion and the primary sources the topic's note quotes, each with its URL, and closes the line with the record of kind `claim` or `norm` its sources call for, in the form `plugins/evidence-based-authoring/skills/scientific-method/references/record-format.md` defines. The cards of test selection, test speed and parallel runs (`TST-56` to `TST-65`, and the amendments of `TST-21`, `TST-28`, `TST-34` and `CHG-05`) carry out criteria A–D of `research/2026-12-11_test-selection-evidence.md`. A line of that kind also quotes five consecutive words of every card sentence its citations do not already quote, under `carded as`, so that `check_coverage.py` finds each sentence's line.

A rule has no card and no id when it has no openable evidence, or when it is contested and no sourced condition separates the cases; it lives in `pending-evidence.md` with its original wording, its formulation source, its topic and what was searched.
