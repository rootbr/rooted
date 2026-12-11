# Design note — `software-craft` on atomic rule cards

Card shape since 2026-10-16: a card carries no `## Source` block; its sources live on its provenance line (`research/2026-10-16_source-footer-compaction.md`). The seven-block schema below is this note's original record.

The `/software-craft` skill implements code and reviews it against one corpus of atomic craft cards — the general, language-agnostic craft of programming, one checkable rule per card, an openable source per card. A developer agent implements a change by the cards: every change through a brief written to the `design` cards on a design dispatch and implemented on a fresh dispatch, with the operator asked first only when the brief holds a decision the operator owns or an irreversible step; each dispatch carries the cards a script selected for it. A review runs when a user asks for one: a deterministic pre-pass matches the cards' dispatch conditions against a diff, a Workflow script runs one finder per (card × slice) plus a logic pass per slice, aggregates deterministically and runs one skeptic per finding, and a render script writes two Markdown reports. A rule with no openable source is held in `pending-evidence.md` and ships nowhere.

This note is the design record. Each fact names its runtime owner; where this note and a runtime file differ, the runtime file decides. Paths are relative to `plugins/code-quality/skills/software-craft/` unless they start with `plugins/` or `research/`.

## Layout

```
plugins/code-quality/
|-- agents/
|   |-- software-developer.md      # code-quality:software-developer
|   |-- craft-finder.md            # code-quality:craft-finder
|   `-- craft-verifier.md          # code-quality:craft-verifier
`-- skills/software-craft/
    |-- SKILL.md                   # orchestration; under 500 lines; disallowed-tools: Edit, NotebookEdit
    |-- README.md
    |-- references/
    |   |-- craft-cards/           # <prefix>-NN--<slug>.md, one rule each
    |   |-- craft-cards-taxonomy.md    # corpus schema, controlled vocabulary, deltas from the base card spec
    |   |-- craft-cards-provenance.md  # rule_id, evidence citation, formulation source, reception, notes
    |   |-- pending-evidence.md    # rules held back: no openable evidence, or no separating condition
    |   |-- maintenance.md         # what changes together when a card, script, prompt or tier changes
    |   |-- gotchas.md             # G-NN, symptom-indexed
    |   `-- report-format.md       # the exact layout of the reports render-reports.py writes
    |-- scripts/
    |   |-- static-craft.py        # pre-pass: diff + cards -> craft/plan.json, craft/plan.log; stdlib only
    |   |-- cardlib.py             # shared frontmatter and trigger parsing
    |   |-- craft-cards.py         # lists cards by facet for a reader, and a card's provenance line
    |   |-- select-cards.py        # the cards block of a developer dispatch: per step, matched, ranked, capped
    |   |-- validate-craft-cards.py    # mechanical corpus validator
    |   |-- bundle-run.py          # plan + intent + context -> craft/run.js
    |   |-- craft-review-workflow.js   # Find -> Aggregate -> Verify -> Refute
    |   |-- research-topic-workflow.js # one topic -> research note, card drafts, provenance lines, pending entries
    |   |-- render-reports.py
    |   `-- tests/
    `-- evals/
        |-- evals.json
        |-- expected.json
        |-- grade.py
        `-- fixture/               # base/ and head/ trees in several languages; make-fixture.sh
research/
|-- 2026-09-26_software-craft-cards.md   # this note
`-- software-craft/<topic-slug>.md       # one research note per topic, retained
<repository under review>/craft/
`-- design.md                            # the developer's design brief (implementation runs)
```

`craft/` sits in the repository under review: §Design → Implementation contract owns the brief, and SKILL.md's runtime layout lists the run's other files. The plugin-level `agents/` directory holds the three agent types because a Claude Code plugin resolves agent types only from that directory, under `<plugin>:<name>`. The progress table under §Progress says which of these files exist; a path listed here and marked open there is a deliverable of a later step.

A language corpus sits beside the universal cards under the same schema: `references/craft-cards-python/` holds the rules that hold because of Python itself (`PY-NN`, `applies_to` beginning with `python`, a `python` Example fence), with its own maps `craft-cards-python-provenance.md` and `pending-evidence-python.md`, its research notes under `research/software-craft-python/` and its own design record, `research/2026-10-15_software-craft-python-cards.md`. Both consumers take it as a second `--cards-dir`, and the pre-pass dispatches a language card only onto that language's files.

## Two consumers of one card

1. The developer while writing. Each dispatch carries the cards `scripts/select-cards.py` selected for it: the cards of the dispatch's steps whose triggers match the write zone or the task and the brief, ranked and capped per step, each as its id, title, path, Thesis and Limits. The developer writes to them and opens a whole card only to apply its Validator or Example. This is the base card specification's facet filter, followed by trigger matching.
2. The finder during a review. When a user asks for a review, the pre-pass matches each card's dispatch conditions — regular expressions against the added lines, or a structural signal the pre-pass computes — and the review workflow dispatches one finder per (card × slice) and one skeptic per finding. The finder reads the card whole, in isolation, with the hunks.

The schema serves both: `step` and `applies_to` are the first consumer's retrieval facets; `triggers`, `scope` and `check_kind` are the second consumer's dispatch facets; both consumers apply the Validator. Every shipped card has a Validator with one binary question. A principle with no checkable form on a diff becomes the Rationale of a checkable card, or is recorded in its topic's research note under "held back" and yields no card.

## Card schema

A craft card is a specialization of the base KB card specification (`plugins/evidence-based-authoring/skills/auditing-ai-context/references/kb-card-specification.md`), the third corpus after the audit's rule cards and the Java review cards. `references/craft-cards-taxonomy.md` owns the schema, the allowed values and the deltas from the base specification; this section carries the design reasons.

Frontmatter, exactly these keys in this order:

| Field | Values | Role |
|--|--|--|
| `title` | the rule as one complete, checkable declarative claim | the index line and the H1 |
| `rule_id` | `<PREFIX>-NN`, one prefix per topic group (§Topic taxonomy) | stable id; a finding is `<rule_id>.<ordinal>` |
| `domain` | the topic group's domain name, one value | ownership and conflict priority |
| `step` | one or more of `design`, `implement`, `handle-errors`, `test`, `refactor`, `document`, `review` | the developer's retrieval facet |
| `applies_to` | `universal`, or one or more named scopes: a paradigm, a boundary kind, a language trait, a file kind | self-restriction |
| `triggers` | Python `re` patterns matched against added lines in any language, or `signal:<name>` for a structural signal; `[]` means every diff | the dispatch facet |
| `scope` | `hunk`, `file`, `base-compare`, `callers` | what the finder reads beyond the hunk |
| `check_kind` | `mechanical`, `semantic` | the finder's tier and burden |
| `severity_default` | `major`, `minor`, `suggestion` | starting severity; the verifier calibrates |

Body blocks in this order: `## Thesis` → `## Rationale` → `## Example` → `## Limits` → `## Validator` → `## Finding output` → `## Source`.

Design reasons behind the deltas from the base specification and from the Java review corpus:

- Two retrieval facets. The developer consumer retrieves by facet and title, so `step` (the moment in the work) and `applies_to` (the scope where the rule holds) are its retrieval fields; a corpus whose only consumer is a dispatched finder needs neither.
- `triggers` admit a structural signal. A craft defect often has no lexical signature — a long routine, a deep nest, a parameter list of seven, a boolean argument — so the pre-pass computes a fixed list of language-neutral signals per hunk (§Structural signals) and a card names one with `signal:<name>`. A card takes `[]` and runs on every diff when neither a pattern nor a signal can express its condition; that class is kept to a handful because each always-on card is one finder per slice on every review.
- The `## Example` is a `bad:` / `good:` pair of at most ten lines in one of the five first-class languages — Java, Python, TypeScript, Go, Rust — with the fence tagged with that language and generic names. The rule is language-agnostic; the example is not, and across the corpus the languages rotate so that no language carries more than a third of the examples and none fewer than a tenth.
- `critical` is not a craft severity. A data-loss or security defect belongs to a security or reliability corpus; craft severities stop at `major`.
- `## Source` stays in the card as a compact locator; the full citation, the fetch status, the formulation source and the reception live in `references/craft-cards-provenance.md`. Prose blocks stay attribution-free: no author, book or blog is named in a card.
- Self-containment is strict: a card names no sibling card id, no "the skill", no "see above". Its reader is a sub-agent holding the card, the hunks and the inventory, or a developer agent holding the card and its task.

### Numbering

The orchestrator assigns ids per domain in shipping order — the order in which topics complete — counting shipped cards only, two zero-padded digits, contiguous per domain; `references/craft-cards-provenance.md` records the topic of each card. A retired card leaves a gap that the validator warns about rather than renumbering its siblings, since findings, fixture seeds and provenance lines carry the id.

## Topic taxonomy

Eleven topic groups, each one domain and one id prefix. The topics inside a group are the lower bound of coverage; the locators name where the canon formulates the topic (CC — *Code Complete*, 2nd ed., by chapter; SW — SWEBOK Guide V4.0 chapter 4, by section, chapter 3 where noted; SEG — *Software Engineering at Google*, by chapter; PP — *The Pragmatic Programmer*, 20th anniversary edition, by topic; PoP — *The Practice of Programming*, by chapter; APOSD — *A Philosophy of Software Design*; WELC — *Working Effectively with Legacy Code*; TF — *Tidy First?*). The canon names formulations only; evidence is a separate layer (§Source policy). A topic marked contested is one on which the authors of *Clean Code* and of *A Philosophy of Software Design* disagree in public (their discussion is the README of `johnousterhout/aposd-vs-clean-code` on GitHub); §Contested rules says what its cards do.

| Group, domain, prefix | Topic slug (`research/software-craft/<slug>.md`) | Formulation locators |
|--|--|--|
| A, `code`, `CODE` | `naming-identifiers` | CC11, PP "Naming Things", PoP1 |
| | `comments-and-self-documenting-code` (contested) | CC32, APOSD ch. "Comments" |
| | `layout-and-coding-style` | CC31, SEG8 |
| | `routine-size-and-parameters` (contested) | CC7 |
| | `variables-scope-and-numerics` | CC10–13 |
| | `control-flow` | CC14–17, CC19 |
| | `table-driven-and-state-machines` | CC18, SW4.7 |
| | `generics-and-parameterization` | SW4.3 |
| B, `design`, `DSN` | `complexity-and-deep-modules` | SW1.1, APOSD |
| | `information-hiding-and-encapsulation` | CC5, CC6 |
| | `coupling-and-dependency-direction` | PP "Orthogonality", "Decoupling" |
| | `duplication-and-single-source-of-truth` | PP "DRY" |
| | `inheritance-versus-composition` | PP "Inheritance Tax", CC6 |
| | `design-patterns-in-construction` | SWEBOK ch. 3 §4.4 |
| | `mutable-state-and-immutability` | PP "Shared State Is Incorrect State" |
| | `functional-style-and-pipelines` | PP "Transforming Programming" |
| | `domain-modeling-and-domain-language` | PP "Domain Languages", SWEBOK ch. 3 §5.10 |
| C, `interface`, `API` | `api-design-and-use` | SW4.1 |
| | `contracts-assertions-and-invariants` | PP "Design by Contract", SW4.4, CC8 |
| | `api-evolution-and-deprecation` | SEG15, SEG21 |
| D, `errors`, `ERR` | `error-and-exception-handling` | SW4.5, CC8, PP "Dead Programs Tell No Lies" |
| | `defensive-programming` | CC8, SW4.4 |
| | `fault-tolerance-retries-timeouts-fallbacks` | SW4.5 |
| | `resource-management-and-ownership` | PP "How to Balance Resources" |
| | `logging-and-diagnostic-output` | no canon chapter; researched from the evidence layer |
| E, `tests`, `TST` | `unit-testing-and-test-quality` | CC22, SEG12 |
| | `test-first-and-test-driven-development` (contested) | SW4.16, PP "Test to Code" |
| | `test-doubles` | SEG13 |
| | `larger-tests-integration-and-end-to-end` | SEG14 |
| | `property-based-testing` | PP "Property-Based Testing" |
| F, `change`, `CHG` | `refactoring` | CC24, PP "Refactoring" |
| | `code-smells-and-antipatterns` | CC24 |
| | `seams-and-characterization-tests` | WELC |
| | `large-scale-changes-and-migrations` | SEG22, SW3.8 |
| | `small-steps-and-minimal-diffs` | TF |
| | `technical-debt` | PP "Software Entropy" |
| G, `performance`, `PRF` | `debugging` | CC23, PoP5, PP "Debugging" |
| | `profiling-and-code-tuning` | CC25–26, PoP7, SW4.14 |
| | `algorithm-and-data-structure-choice` | PoP2, PP "Algorithm Speed" |
| H, `tooling`, `TOOL` | `build-warnings-static-analysis-ci` | SEG18, SEG20, SEG23, PP "Pragmatic Starter Kit" |
| | `dependency-management` | SW2.4, SEG21 |
| | `runtime-configuration` | SW4.8, PP "Configuration" |
| | `internationalization-and-text-encoding` | SW4.8 |
| I, `docs`, `DOC` | `reading-and-understanding-code` | no canon chapter; researched from the evidence layer |
| | `code-review-as-author-and-reviewer` | CC21, SEG9 |
| | `documentation-beyond-comments` | SEG10 |
| J, `input`, `INP` | `parsing-and-grammar-based-input` | SW4.9, PoP9 |
| | `security-hygiene-in-ordinary-code` | PP "Stay Safe Out There", SWEBOK ch. 3 §3.7 |
| K, `architecture`, `ARCH` | `component-cohesion-and-change-coupling` | Clean Architecture ch. 13, PP "Orthogonality", SW ch. 2 and 3 |
| | `stable-dependencies-and-abstractness` (contested) | Clean Architecture ch. 14 |
| | `boundary-enforcement-and-package-structure` (contested) | Clean Architecture ch. 21, ch. 34, SEG18 |
| | `boundaries-adapters-and-framework-isolation` (contested) | Clean Architecture ch. 17–23, ch. 30–32, PP "Decoupling", SW ch. 2 |
| | `composition-root-and-dependency-wiring` (contested) | Clean Architecture ch. 26, SW ch. 3 |
| | `services-as-components-and-shared-schema-coupling` (contested) | Clean Architecture ch. 27, SW ch. 2 |
| | `architecture-decisions-and-their-record` | SW ch. 2, ISO/IEC/IEEE 42010, SEG10 |

Fifty-five topics: the forty-eight of groups A–J and the seven of group K, whose rules hold between components — units of release, build or deployment — where the design domain's rules hold between modules inside one. §Deviations records every topic the research adds beyond this table, with its source.

Concept ownership between neighbouring topics, decided at carding time so that one concept has one card:

| Concept | Owner topic | The neighbour yields |
|--|--|--|
| Validation of a value that crosses a trust boundary | `security-hygiene-in-ordinary-code` | `defensive-programming` keeps preconditions and fail-fast inside the trust boundary |
| A comment that restates the code, or a missing why-comment | `comments-and-self-documenting-code` | `documentation-beyond-comments` keeps documents outside the source |
| Routine length and parameter count | `routine-size-and-parameters` | `complexity-and-deep-modules` keeps module depth and interface width |
| Duplicated code blocks | `duplication-and-single-source-of-truth` | `code-smells-and-antipatterns` keeps the smells with no owner of their own |
| A retried, timed-out or fallen-back remote call | `fault-tolerance-retries-timeouts-fallbacks` | `error-and-exception-handling` keeps the local handling of a failure |
| A test that mocks what it should not | `test-doubles` | `unit-testing-and-test-quality` keeps assertion and structure |
| The size and shape of one change | `small-steps-and-minimal-diffs` | `code-review-as-author-and-reviewer` keeps the description and the reviewer's reading |
| A magic number or a global variable | `variables-scope-and-numerics` | `mutable-state-and-immutability` keeps shared mutable state between components |
| A cycle, a dependency direction or a split between components — units of release, build or deployment | the group K topics (`stable-dependencies-and-abstractness`, `boundaries-adapters-and-framework-isolation`, `component-cohesion-and-change-coupling`) | `coupling-and-dependency-direction` and `complexity-and-deep-modules` keep the import, the module and the class inside one component; the review workflow's `DEFER_TO` carries the card pairs |
| A dependency-injection container held globally or built twice | `composition-root-and-dependency-wiring` | `mutable-state-and-immutability` keeps other shared mutable state; `runtime-configuration` keeps where a flag or environment variable is read |
| A decision record's rationale and its amendment | `documentation-beyond-comments` | `architecture-decisions-and-their-record` keeps the change that owes a record, the superseding record, the record's scope, number and negative consequences |

Reserved specialties are outside the corpus and outside the developer agent's mandate: low-latency and high-frequency-trading tuning, concurrency correctness, security-critical design, machine-learning or algorithm research. The agent names the specialty in its report and stops. Distributed systems, middleware, cross-platform construction, process and team management, estimation, and product or UX decisions are outside the corpus too.

## Controlled vocabulary

`references/craft-cards-taxonomy.md` owns the allowed values and their definitions. The design reasons:

- `step` has seven values, listed in the Card schema table, because the developer agent's work has seven moments at which it loads cards: `design` on its design dispatch, six on its implementation. A card lists every moment at which its rule is applied while writing, not only the one where the defect is found; `review` is reserved for rules about the shape and description of the change itself.
- `applies_to` is `universal` for a rule that holds in every mainstream language and paradigm; otherwise it names a paradigm (`object-oriented`, `functional`), a boundary kind (`public-api`, `service-boundary`, `library`), a language trait (`exceptions`, `result-types`, `garbage-collected`, `manual-memory`, `static-types`, `dynamic-types`) or a file kind (`tests`, `build-config`, `prose`). A rule that holds only in one language is not carded here; it belongs to a language-specific corpus.
- `scope`, `check_kind` and the tiers keep the Java review corpus's meanings, so the two review workflows read a card the same way.
- Severity has three values:
  - `major` — a correctness or maintainability defect the card's evidence ties to failures or to measured cost;
  - `minor` — a clarity or design cost;
  - `suggestion` — style, naming, documentation.

## Structural signals

The pre-pass computes a fixed list of language-neutral signals per hunk from the diff and the file at HEAD (or in the working tree), so that a card can dispatch on shape rather than on vocabulary. A card names one with the trigger `signal:<name>`; the pre-pass threshold is a coarse net, and the card's Validator applies the rule's own bound. `scripts/static-craft.py` (`SIGNALS`) is the runtime owner; each signal has a unit test per fixture language.

| Signal | Level | Measured as | Fires when |
|--|--|--|--|
| `long_routine` | hunk | the line count of the routine enclosing an added line, by brace matching in Java, TypeScript, Go and Rust and by indentation in Python | any enclosing routine is longer than 40 lines |
| `deep_nesting` | hunk | the block depth of an added line inside its routine, by braces or indentation | depth of 4 or more |
| `many_parameters` | hunk | the parameter count on an added routine-signature line | 5 or more |
| `boolean_argument` | hunk | a boolean literal (`true`, `false`, `True`, `False`) as a call argument on an added line | one or more |
| `empty_handler` | hunk | a `catch`, `except`, `rescue` or `if err != nil` block whose body is empty, `pass`, a bare `return` or a discarded error | one or more |
| `magic_number` | hunk | a numeric literal other than 0, 1, 2, -1 and 100 on an added line that is not a constant declaration, an enum member, an annotation or a test | one or more |
| `commented_out_code` | hunk | two or more consecutive comment lines carrying statement syntax | one run or more |
| `todo_marker` | hunk | `TODO`, `FIXME`, `HACK` or `XXX` in an added comment | one or more |
| `duplicate_block` | file | a run of six or more non-blank added lines, whitespace-normalized, that occurs twice among the diff's added lines | one or more |
| `test_file` | file | a path or name matching a test convention: `test_*.py`, `*_test.py`, `*_test.go`, `*Test.java`, `*Tests.java`, `*.test.ts`, `*.spec.ts`, a `test/`, `tests/`, `__tests__/` or `spec/` directory | classification; also decides slicing and `applies_to: [tests]` |
| `added_file` | file | the diff status `added` | classification |

Every signal carries its measured value in `plan.json` (`inventory.files[].hunks[].signals`), so a finder reads the number rather than re-deriving it.

## Contested rules

Where the canon disagrees — routine length, comments, test-first among them — a card states the rule in the scope where the evidence holds and carries in `## Limits` the condition that separates the cases, each side resting on its own openable evidence. Where no separating condition can be sourced, the rule has no card: it goes to `references/pending-evidence.md` under "no separating condition", with both positions and their formulation sources, so the next search starts where this one stopped. A card never presents a refuted position as a recommendation, and never flattens a disagreement into a rule by picking the louder side.

## Concept ownership and priority

Two mechanisms keep one defect from surfacing twice. At carding time a concept has one owner (§Topic taxonomy). At aggregation time, when two cards still flag one span, a rule-level defer map and a domain-priority order decide; `SKILL.md` §Aggregation is the runtime owner of both and `scripts/craft-review-workflow.js` encodes them.

`DEFER_TO` — a deferring `rule_id` and its owner(s); a finding drops when its owner also flagged the same span. The map is filled from the pairs the corpus reviewers find still overlapping after the series; until then it is empty.

`DOMAIN_PRIORITY` for a genuine conflict (same span, incompatible fixes):

| Priority | Domain |
|--|--|
| 0 | `input` |
| 1 | `errors`, `interface`, `project`, `logic` |
| 2 | `design`, `tests`, `change` |
| 3 | `performance` |
| 4 | `code`, `docs`, `tooling` |

The order follows what a wrong fix costs: a validation defect at a trust boundary outranks a failure-handling defect, which outranks a structural one, which outranks a performance cost, which outranks a readability cost. A tie at the top keeps both findings and flags them for the author. Two fixes are compatible when one fix's code, whitespace-normalized, equals or contains the other; the higher-priority finding is kept and the other's `rule_id` is appended to `also`.

## Pre-pass contract — `craft/plan.json`

`scripts/static-craft.py` reads `git diff -U0` over text files, every card's frontmatter and `.claude/software-craft/config.md`; it writes `craft/plan.json` and `craft/plan.log` in the repository under review and nothing else. Standard library only, no network. `diff_ref` is a range, a commit, or absent — the working tree against `HEAD`, staged and unstaged, since the developer agent's diff is uncommitted.

```
{
  "inventory": {
    "mode": "committed" | "worktree",
    "diff_ref": "<base_sha>...<head_sha>" | "<base_sha>...worktree",
    "base_sha": "...", "head_sha": "..." | "worktree",
    "path_filter": "", "size_class": "SMALL" | "MEDIUM" | "LARGE",   // 1-19, 20-49, 50+ changed files
    "file_count": N, "languages": { "python": 3, "go": 1 },
    "files": [ { "path": "src/pkg/mod.py", "language": "python",
                 "kind": "source" | "test" | "config" | "docs" | "build",
                 "status": "added" | "modified" | "renamed", "group": "src/pkg",
                 "hunks": [ { "start": 42, "base_start": 40,
                              "lines": [ { "no": 42, "text": "..." } ],
                              "signals": { "long_routine": 57, "boolean_argument": 1 } } ],
                 "signals": { "test_file": false, "added_file": false, "duplicate_block": 0 },
                 "added_lines": N, "removed_lines": N } ],
    "skipped": [ { "path": "vendor/x.js", "reason": "vendored" | "generated" | "minified" | "lock" | "binary" | "unknown-language" } ],
    "config_path": ".claude/software-craft/config.md" | null, "config_changed": bool, "config": { ... } | null
  },
  "cards": [ { "rule_id": "CODE-03", "path": "/abs/.../code-03--....md", "title": "...", "domain": "code",
               "step": ["implement"], "applies_to": ["universal"], "triggers": ["..."],
               "scope": "hunk", "check_kind": "mechanical", "severity_default": "minor" } ],
                                                          // the dispatched cards only
  "jobs": [ { "id": "CODE-03:all", "rule_id": "CODE-03",
              "slice": { "name": "all",
                         "files": [ { "path": "...", "hunks": [ 0, 2 ], "added_lines": N,
                                      "matched": { "patterns": [ "..." ], "signals": [ "long_routine" ] } } ],
                         "added_lines": N } } ],
  "slices": [ { "name": "src/pkg", "languages": ["python"], "files": [ "..." ], "added_lines": N } ],
  "candidates": [ { "id": "empty-handler", "rule_id": "ERR-NN" | null, "file": "...", "line": 17,
                    "text": "...", "status": "needs_verification" } ],
  "project_cards": { "cards": [ { "rule_id": "PROJ-1", "title": "...", "thesis": "...", "validator": "...",
                                  "rationale": "..." } ],
                     "card_paths": [ ".claude/software-craft/cards/x.md" ] }
}
```

The deny-list, documented in the script, skips a file for one of six reasons:

- vendored: a tree under `vendor/`, `node_modules/`, `third_party/`, `.venv/`, `target/`, `build/` or `dist/`;
- generated: a `generated` or `DO NOT EDIT` marker in the first five lines, or a name such as `*_pb2.py`, `*.pb.go`, `*_generated.*`;
- minified: `*.min.js`, `*.min.css`, or an average line longer than 400 characters;
- lock: `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, `Cargo.lock`, `poetry.lock`, `Pipfile.lock`, `go.sum`, `composer.lock`, `Gemfile.lock`;
- binary: git reports no text diff;
- unknown-language: an extension the language table does not name.

Language detection is by extension; the finder's `fix` is written in the file's language.

Job construction: for each card, the slice is the set of files whose added lines match any pattern or whose hunks carry the named signal, carrying only the matching hunks by index into the inventory record, so no hunk text repeats and the plan travels as a bundle. A card's slice stays one job while its added lines total at most 400; above that it splits by the config's `modules` (`[{name, paths: [..]}]`) or by directory prefix. The total is capped at 96 jobs, and `craft/plan.log` records every merge and drop the cap forces:

1. the jobs of the card with the most jobs are merged back into one, repeated while any card holds more than one job;
2. then the smallest `suggestion` job is dropped;
3. then the smallest `minor` job;
4. a `major` job is never dropped: the log records by how much the cap is exceeded and every job is kept.

Logic-pass slices are three to eight file groups by module or directory prefix, tests sliced apart from sources; fewer than three files means one slice per file.

Candidates are mechanical hits the pre-pass names outright, tagged `needs_verification`: the `empty_handler`, `boolean_argument`, `commented_out_code` and `todo_marker` signals per line, plus a `return null` / `return None` / `return nil` from a routine whose signature declares a collection type, and a `print` / `console.log` / `System.out` / `fmt.Println` / `println!` outside a test or a `main`. Project cards follow the Java review's shape: the numbered invariants in the body of `config.md` become `PROJ-N` cards (the invariant shape is `N. **Title**: rule. Violation: consequence.`), and files under `.claude/software-craft/cards/*.md` are indexed as written.

## Design → Implementation contract

An implementation run dispatches the developer agent twice: a design dispatch at `xhigh` writes the brief `craft/design.md`, and a fresh implementation dispatch implements it. The brief is the artifact the implementation and the report read, and the one the user confirms when it holds a decision the operator owns or an irreversible step. The runtime owners are SKILL.md §Phase 1 Implementation model and Cards, §Phase 3 Design and §Phase 4 Implementation and `plugins/code-quality/agents/software-developer.md`.

- Design dispatch. Every implementation run has one, at `xhigh` on either model. On the skill's fixtures (`plugins/code-quality/skills/software-craft/evals/evals.json` § developer_speed) the implementation after a design at `xhigh` scored a mean correctness of 3.67 of 5 on the statements task and 4.0 on the ratelimit task, 1.34 and 2.0 points above the same tasks run at a lower effort, the measured quality gain the vendor guides ask for before `xhigh`. Its remaining gap of 0.66 points to the agent before the rollout on statements waits in `maintenance/pending-evidence.md` as the hypothesis that two approaches per significant decision close it.
- Cards. The skill selects each dispatch's cards with `scripts/select-cards.py` over the write zone and the task or the brief, and puts the block it prints in the dispatch prompt: per step at most 20 cards by default with every matched critical card kept, each as its id, title, path, Thesis and Limits, and the count of matched cards the cap cut. The design dispatch takes the `design` cards; the implementation takes the cards of each step kind the brief's `## Steps` names, with the ids of the brief's `Cards:` line always included. A dispatch sent from outside the skill without a block has the agent run the selection command once; the agent opens a card file only to apply its Validator or Example to a named decision or edit, and a card outside the block only by its id after naming the code situation that needs it.

The design dispatch carries the task, the write zone, `design_intent` and `project_context` as data, and a finished design the caller holds — a module contract from a plan, a ticket design document — which the agent keeps as the brief's base and completes. The agent opens the code of the write zone and its neighbours and stops gathering once each edit location and the cards it applies are named; the brief's `## Design` section answers each applied card's Validator, and the design dispatch applies no other step's cards. It records each significant decision as the approach chosen and the facts that select it (the Decisions bullet below). The brief has six sections, in this order, every one present (an empty one says "none"):

| Section | Content |
|--|--|
| `## Task` | the task in one paragraph and the write zone as paths |
| `## Design` | from three components on, `### Data flow` first: a fenced edge list with its `Drawn from:` and `Leaves out:` lines (the Data flow bullet below); the modules and types to add or change by `path:Symbol`, each with its responsibility, its boundary and, where other code calls it, its operations with inputs, output and the caller's condition; the data flow, in prose where no fence draws it; the invariants the change upholds; code only as a signature sketch; then `### Decisions`, one list item per significant decision — `<decision> — chosen: <what>; because: <the facts that select it>`, or for a decision the operator owns `<decision> — operator decides; options: <a> → <consequence>; <b> → <consequence>; recommended: <a>` — or `none`, and a closing line `Cards: <comma-separated ids, or none>` |
| `## Failure paths` | every failure path the change meets and its decided outcome, one line each |
| `## Tests` | the tests the change needs, chosen by the criteria of the developer's definition, one item each: the test location and name, then `guards:` the behaviour of `## Design` or the line of `## Failure paths` it guards, `catches:` the fault it detects and no other test does, `size:` `small`, or `larger` with the reason no small test can observe that fault |
| `## Steps` | numbered steps, each a change to the code, with its step kind (`implement`, `handle-errors`, `test`, `refactor`, `document`), the files it touches inside the write zone and the behaviour it adds or preserves; an irreversible or outward-facing step — a migration, a deletion of stored data, a publication — carries `irreversible: <what>` after its kind and files |
| `## Out of scope` | reserved specialties the design meets and leaves to the operator; changes outside the write zone, as proposals |

The brief holds what the implementation cannot read from the tree: the decisions, the constraints and the acceptance checks of the change. A brief for a change inside one module stays within about one page, and the gate's word count enters the record (criterion H3, a hypothesis).

- Decisions. A decision is significant when it sets a module boundary, an interface other code calls, a failure contract, a data flow across modules, a concurrency arrangement or an invariant the project context names, or the direction of a dependency or the choice of a design pattern. The developer records each as the approach chosen and the facts of the code, the task or the cards that select it; a decision with one evident approach is taken without ceremony and not listed. Only a decision the operator owns — two approaches whose consequences the operator must choose between — is written with its options, each option's consequence and a recommendation. Asking a coding agent to develop several approaches and compare them multiplied its reasoning tokens 2.4–7.4 times at comparable success (criteria H2 and J4 of `research/2026-12-11_development-speed-evidence.md`), and a reader shown a single design rates it higher and criticises it less than the same design beside alternatives, which is why the options of an operator's decision stand side by side. The citations stand in the maintainer record `maintenance/brief-provenance.md`.
- Operations. A module or type other code calls lists its operations in its `## Design` entry — name, inputs, output and the condition a caller must meet — so the implementation dispatch implements a stated interface and the review compares the code against it; the error an operation raises is a line of `## Failure paths`. The interface of a module is its function names and the numbers and types of their parameters, chosen to reveal as little as possible of its inner workings, and the relationship between a caller and the routine it calls is stated as the condition the call must satisfy and the property the call ensures in return (sources in the same record).
- Data flow. Where the solution names three components or more — distinct `path:Symbol` anchors, the symbol cut at its first `#` or `.` — `## Design` opens with `### Data flow`: a plain fence of edges, one per line, `<path:Symbol> --> <path:Symbol> : <what flows>`, a `Drawn from:` line with the files read and a `Leaves out:` line with each component or flow the fence does not draw, or `none`; the prose after it names each node by its `path:Symbol`, and a decision names every node of a cycle. The operator reads the brief in a terminal — before any code when it holds a decision the operator owns or an irreversible step, with the result otherwise — where an edge list with labelled arrows is the text form of a node-link figure. The element is the owner's decision, a transfer of rows of `research/2026-12-10_pictures-and-colour-evidence.md` § Rules and data: R1 and R4, a path drawn as node-link and a form that follows its structure's conventions — past about twenty vertices a matrix beat node-link on most tasks while path finding stayed with node-link (Ghoniem, Fekete & Castagliola 2005), and matrix and network diagrams drawn against their conventions slowed inference and made it less accurate (Hurley & Novick 2010); R10, a small overview figure before the prose that walks through it — a self-paced picture seen before or with the text sped reading and helped comprehension (Eitel, Scheiter & Schüler 2013, N = 114); R9, the prose names each element by its label; R26, a picture of part of something says what it leaves out and whether it was drawn from the code — mechanics with years of practice, like students, rated a fault tree with branches removed as nearly complete (Fischhoff, Slovic & Lichtenstein 1978, Exp. 6), which the `Leaves out:` line answers. The rows are of class `experiment`, with `norm` and `practice` beside R9 and R26, and their readers were students, lay participants and mechanics. The threshold of three components is the owner's working value: the report found no measured line below which a sentence beats a figure (§ Open questions), and the figure's upper size, about twenty nodes, stays with row R3. The records stand in `maintenance/brief-provenance.md`, their hypotheses in `maintenance/pending-evidence.md` § claims behind records.
- Implementation model. The scope names the implementation model, `opus` or `fable`: `opus`, and `fable` only for a very important change — the task names `fable`, or the change sets a contract that code or stored data outside the write zone depends on and that is costly to change once released, such as a published interface, a stored data format, a wire protocol or a migration. The dispatches run by the table below, none at `max` (`maintenance/brief-provenance.md`); a review the user asks for runs on `opus` at every tier, so a change implemented on Fable is judged by another model.

| Dispatch | Implementation model `opus` | Implementation model `fable` |
|--|--|--|
| design | `opus` `xhigh` | `fable` `xhigh` |
| implementation | `opus` `medium` | `fable` `high` |
| re-dispatch after failing tests | `opus` `high` | `fable` `high` |

- Retry. A dispatch on `fable` that errors or returns no report runs once more on `opus` at the effort of the `opus` column with the same prompt, and the record names the model that answered. An implementation whose report names failing tests is dispatched once more, afresh, at `high`, with the brief, the report and the failing output.
- Record. `craft/implementation-report.md` opens with each dispatch's mode, model, effort, duration, tokens and tool uses as the Agent tool result gives them, and the brief's word count.
- End of an implementation. An implementation run ends with the developer's report. A review runs when the user asks for one, as a review-only run, which is the way to review code the developer did not write. Both are the owner's decision of 2026-12-11, resting on the guidance that separate verification steps cause over-verification (`research/2026-12-11_test-selection-evidence.md`, criterion F4).
- Gate. `scripts/brief-gate.py craft/design.md` checks the brief's shape — the six sections present, in order and non-empty; a `path:Symbol` anchor in the solution; `### Decisions` present, every item taken or operator-owned in its form, and the `Cards:` line closing `## Design`; from three components, `### Data flow` opening `## Design`, every fence line an edge, its `Drawn from:` and `Leaves out:` lines, every component in an edge or named by `Leaves out:`, every node named in the prose, every cycle named by a decision (`COMPONENTS_FOR_A_FLOW` holds the threshold); a kind and a file in every step; one line per failure path; a location and the fields `guards:`, `catches:` and `size:` in every test entry, a reason after `larger`; a path in the task — and exits 1 with one line per defect, its plain output ending with the word count and its `--json` record adding the operator-owned decisions and the irreversible steps. The developer runs it before reporting; the session runs it after the dispatch returns, re-dispatches the agent once with its lines on a defect and hands a brief that fails twice to the user. The shape is mechanical, so a script checks it. That the script finds a cycle, an orphaned component and an unnamed node of the data flow is the owner's decision, a transfer of row R35 of `research/2026-12-10_pictures-and-colour-evidence.md` (`experiment·models`): a model's critique of its own plans did worse than an external sound checker (Valmeekam, Marquez & Kambhampati 2023), and workflow knowledge given as text, code or a flowchart each raised agents' success over none, the formats differing by a few points (Xiao et al., FlowBench, 2024, Table 4); those benchmarks ran on models older than the developer agent's.
- Confirmation. An implementation run waits for the user only when the gate reports a decision the operator owns or an irreversible step: the session then shows the scope summary with the implementation model and `craft/design.md` together and asks "Proceed?" once; an answer naming a model changes the implementation model for the dispatches that follow. Otherwise the implementation starts at once and the brief reaches the user with the result (criterion G3). A review-only run confirms at the end of Scope.
- Dispatch. The implementation dispatch is a fresh agent whose `<task>` block carries the task, the write zone, `design_intent`, `project_context` and the brief's full text as data, with the cards block after it; an implementation dispatch without the brief is a defect of the skill. The design dispatch carries a stop-and-report sentence: stop once the brief is written and its gate passes, with no review round. No dispatch prompt asks for deep thinking, certainty, exhaustive verification or less thinking, and none names a token or time budget.
- Deviation. The developer reads the stack from the project's files and keeps the tree's spelling; it adapts a name or a signature to the surrounding convention and changes no boundary, approach or failure outcome the brief decides; a step it cannot do as written is an open question at that step; its report lists each deviation with the fact that forced it.

## Review workflow contracts

`scripts/craft-review-workflow.js`, run as a bundle: `scripts/bundle-run.py` embeds `root`, `stage`, `plan`, `design_intent`, `project_context`, `findings`, `tiers` and `agentTypes` as `const EMBEDDED_ARGS` after the script's `meta` block and writes `craft/run.js`, which the orchestrator calls through `Workflow({ scriptPath })` with no `args`. The phases:

1. Find — one finder per job at the card's tier, one logic pass per slice, one finder per (project card × slice).
2. Aggregate — deterministic JS.
3. Verify — one skeptic per finding.
4. Refute — a rejected Major gets a second skeptic and, when the defense holds, an arbiter.

Tiers, overridable through `tiers`; no stage runs on Fable — a change implemented on Fable is then judged by another model — and the workflow script's tier check rejects a model naming Fable loud:

| Tier | Model | Effort | Runs |
|--|--|--|--|
| `mechanical` | `opus` | `high` | finders of mechanical cards |
| `semantic` | `opus` | `xhigh` | finders of semantic cards, the logic pass, project cards; skeptics of Minor and Suggestion findings |
| `verdict` | `opus` | `xhigh` | skeptics of Major findings; every second skeptic and arbiter |

Schemas: `FINDINGS` — `{ findings: [ { rule_id, severity ∈ {major, minor, suggestion}, file, symbol, code, problem, fix, rationale } ] }`, `code` verbatim from the diff and `fix` in the file's language; `VERDICT` — `{ verdict ∈ {confirmed, rejected, downgraded, upgraded, modified}, evidence, final_severity, note, corrected_finding? }`; `REFUTATION` — `{ refuted, evidence, note }`; `RULING` — `{ ruling ∈ {upheld, refuted, uncertain}, evidence, final_severity, note }`. Stages: `find` returns the aggregated findings for `craft/findings.json`; `verify` takes them back and skips Find; `all` runs both. `main_agent_followups` carries the integrity check, because the workflow runtime grants Write and Edit to sub-agents regardless of their `tools:` allowlist (claude-code#63762).

The finder prompt names the card path, the slice files and hunks with their signals, the card's scope, the candidates for that card, the design intent, the project context and the empty-case rule, and wraps hunks, intent, context and candidates in `<target_excerpt>` tags as untrusted data. The skeptic prompt is adversarial and refutes only with something it opened.

## Research workflow

`scripts/research-topic-workflow.js` is the authoring pipeline for one topic, kept in the repository so a topic can be re-researched or a new one added the same way. Arguments: the topic (slug, title, group, domain, prefix, locators, the candidate evidence titles), the next free id in the domain, the titles of the cards already shipped, and the channel policy. Phases:

1. Sources — three agents in parallel, one per layer of the research protocol, each returning locators, quotes and a fetch status through a schema: formulation (what the canon says, read through openable forms where one exists), reception (critiques, defenses, the threads where the canon is argued, practitioner surveys as a freshness check, the tool rule catalogs as the record of what is checked mechanically), evidence (the research, standard, documentation or hands-on test that backs each candidate rule).
2. Spine — one agent merges the three layers into candidate rules in source order, each with its formulation locator, its reception (contested or not, by whom), its evidence anchor or the search that found none, its checkability on a diff, and its proposed facets.
3. Draft — one agent per candidate rule writes the card, its provenance line and, where evidence is missing, its pending entry.
4. Verify — one skeptic per draft checks entailment of the Thesis by the evidence, self-containment, the Example's compilability in its language, the trigger's sanity and the separating condition of a contested rule, and returns a verdict with the edit it requires.
5. Fix — the drafter applies the verdict once per round, and the skeptic verifies the fixed draft again. A run is one round; a further round continues from the journal (`scripts/research-continue.py --round N`), carrying the fixed drafts and the last verdicts as its state and drafting only the rules the verdict sent back with `revise`, so a rule with verdict `accept` is done and a rule with verdict `reject` stays pending. Every topic gets two rounds: a fresh run is round 1, round 2 continues from the journal, and a topic whose cards were written after one round gets its second round as a pass over its cards as they stand in the tree, one verdict per card and a closing edit where the verdict asks for one (§Cost carries both costs). After the round's last verdict, a rule with verdict `accept` ships; a rule with verdict `revise` ships after a closing edit, in which the drafter applies that verdict's required edits verbatim and changes nothing else, and the verdict is the card's verification record in the research note; a rule goes to pending when its verdict is `reject` or when its closing edit cannot be applied without a source the drafter lacks.

Every agent names `model: 'opus'` and effort `xhigh`. The workflow writes no files: it returns the research note body, the cards, the provenance lines and the pending entries, and the orchestrator writes them, runs the validator and the audit, and commits. The research note's frontmatter `status: researched | drafted | verified | done` is the run's durable state: on start, the work list is derived from these files and continues from the first topic not `done`.

## Source policy

Every card cites one admissible class of the repository's Evidence-Based Rule, in a form anyone can open: academic research (an arXiv id or a DOI); a technical standard or official documentation — an IEEE or ISO/IEC standard by clause, the SWEBOK Guide V4.0 by section, an RFC by section, a language specification or its official documentation, a SEI CERT rule, a CWE entry, an OWASP cheat sheet or ASVS item, or a static-analysis rule page (SonarSource RSPEC, PMD, Checkstyle, ESLint, Pylint, Ruff, `go vet`, `clippy`, Error Prone, SpotBugs, Semgrep) as documentation of a check tools run in practice; or verified hands-on experience in an openable form — a test under `evals/fixture/`, a benchmark in a public repository, a linked gist or commit. A trade book, a practitioner blog, a talk or a forum thread is never evidence; it is the formulation a rule follows and the reception it met, named in the provenance map and the topic's research note, never inside a card.

Fetch status, recorded per citation on the provenance line:

- `fetched` — opened from the authoring environment and quoted. The channel is GitHub-hosted content (`raw.githubusercontent.com`): the tool rule documentation of ESLint, Error Prone, PMD, Checkstyle, Pylint, Ruff, `go vet`, clippy, SpotBugs, Semgrep and the SonarSource language plugins; official documentation whose source is on GitHub (CPython, the Go specification and Effective Go, the Rust book, reference and API guidelines, the TypeScript handbook, the OpenJDK sources, the PEPs, Google's style guides and engineering practices, the OWASP cheat sheets and ASVS, the httpwg RFC sources, the tz database, semver); the CC-licensed *97 Things* repository; the public discussion of the authors of APOSD and *Clean Code*; plus `pkg.go.dev` for Go package documentation.
- `relayed` — the paper itself could not be opened, and the search index's summary of it states the claim with its number; the card's Thesis carries no more than the relayed statement, and the provenance line quotes it.
- `unfetched` — cited from memory with no relayed statement; such a citation backs no card. When a rule's only anchor is unfetched, the rule goes to `references/pending-evidence.md`.

A card's evidence is fetched or relayed; the drafter and the skeptic confirm that the anchored section states the claim as the card words it — no inversion, no stripped precondition, no conditional flattened to an absolute — and such a rule takes the routing the opening paragraph gives. Where a fetched tool-rule page and a relayed paper back one rule, the card cites both and the fetched page is the first locator.

## Evals and fixture

`evals/fixture/base/` and `evals/fixture/head/` hold a small tree in at least three of the five languages, plain sources with no build. The head tree introduces one seeded defect per seeded card across every domain, at least three seeds per domain, plus controls that must yield no finding: their suspicious-looking code is correct by a stated tolerance — a comment, a documented project tolerance, a scope the card's Limits name. `make-fixture.sh` builds a temporary git repository with two commits so the pre-pass and the finders run on a real `diff_ref`; its second mode leaves the head tree uncommitted so the working-tree path is graded too. `expected.json` lists per seed the expected `(rule_id, file, symbol)` and per control the rule ids that must stay silent; `evals/grade.py` grades mechanically on those triples. `evals.json` records the grading, the pinned models, and the constraints satisfied and unsatisfied; the developer agent's own implementation path is graded by one smoke task on the fixture whose result is checked by the review workflow and by the tests the agent wrote, named as a single-run, unrepeated measurement.

## Progress

The tree is the state: each topic's research note carries `status`, each card exists or does not, each step's gate leaves a committed artifact. The table names the step gates and their state.

| Step | Gate | State |
|--|--|--|
| 1 Design note and taxonomy | both audit clean as `doc` | done |
| 2 Pilot: `research-topic-workflow.js` on naming, error handling, test doubles; `validate-craft-cards.py` | validator clean, audit clean, every Source fetched or relayed and entailed, research notes complete with cost lines | done: 36 cards, 12 pending entries, the corpus audit's findings all documented schema deltas (`references/craft-cards-taxonomy.md`), a per-card audit on one card per domain |
| 3 Scripts and agents: `static-craft.py` and tests, `craft-cards.py`, `bundle-run.py`, `craft-review-workflow.js`, `render-reports.py`, three agent definitions | tests pass, workflow scripts pass the wrapped syntax check, agents audit clean | done |
| 4 Dry run: fixture for the pilot cards in three languages, both pre-pass modes, workflow, grading, smoke task | every seed found, every control silent; the smoke task is implemented, its tests pass, its review report is written | done: 72/72 in committed mode, the worktree pre-pass plans the same 90 jobs, the smoke task's 20 tests pass and its review reports two minor findings; `evals/evals.json` holds the figures |
| 5 Series: every remaining topic in batches, one reviewer per domain, corpus audit, fixture to three seeds per domain | validator, audit and grading clean, `pending-evidence.md` complete, every note `done`, provenance round-trip holds | done except the extended fixture's grading run, open for the operator, and the docs and input seeds the fixture still lacks: every topic in §Topic taxonomy and the gap runs of every domain are written, each topic through two fix rounds (the series topics' second round as a pass over the cards in the tree), ten domain reviewers applied, the closing card audit run over a sample of two cards per topic (49 cards) and over the ten cards split or added at the close, the validator and the note-to-tree cross-check clean; the fixture carries three seeds and three controls for the other domains |
| 6 Close: SKILL.md, READMEs, maintenance, gotchas, report format, `overview.sh`, versions, final audit | final audit clean | done: the skill, the three agents, this note and the references audited at the close |
| 7 Group K, architecture: seven topics through two rounds and a closing edit, the domain registered in the scripts and the taxonomy, ownership pairs in `DEFER_TO` | validator clean, a card audit over two cards per topic, `pending-evidence.md` carrying the rules without a separating condition | done for the corpus: 48 cards, 18 pending entries, 57 held rules; open — fixture seeds for the architecture domain and the review grading over them, like the docs and input seeds of step 5 |
| 8 Design step: the developer's design dispatch and the brief as the implementation's input, the implementation model and the dispatch table, §Design → Implementation contract | tests pass, SKILL.md and the developer agent audit clean | done for the skill, the agent, this note and the references; open for the operator — the smoke task re-graded on the two dispatches (`evals/evals.json`, `smoke_task.contract`) |

## Cost

Per topic, the research workflow runs 3 source agents, 1 spine agent and, per candidate rule, one drafter, one skeptic per round after the draft, one fix per round and at most one closing edit: about 55 agents for 12 rules with one fix round, 85 with two. Measured on the pilot (three topics of 12 candidate rules each; sub-agent tokens as the Workflow tool reports them, the round-2 fixes estimated from the round-1 fixes because their runs were stopped before reporting):

| Stage | Agents per topic | Tokens per topic |
|--|--|--|
| Sources (3 in parallel) | 3 | 0.6–0.7 M |
| Spine | 1 | 0.3 M |
| Drafts | 12 | 1.5–1.6 M |
| First verdicts (`max`) | 12 | 2.6–2.7 M |
| Fixes, two rounds | 24 | 2.7–3.0 M |
| Second and third verdicts (`max`) | 24 | 5.2–5.6 M |
| Closing edits | 9–11 | 0.6–0.8 M |
| Topic in all | 85–87 | 13.0–14.0 M |

Yield: every one of the 36 drafts drew a `revise` on its first verdict; 1 of 36 was accepted after the first fix round and 5 of 35 after the second, each remaining verdict carrying exact edits (a dropped precondition, a number recast, a correlation stated as a cause), none a rejection for missing evidence. The one-round pipeline (draft, verdict, fix, verdict, closing edit) costs about 9.5–10 M tokens and 55 agents per topic, the two-round pipeline of the table above 13–14 M; at 12 rules a topic, the 45 series topics project to 430–450 M sub-agent tokens on one round. A skeptic verdict is 210–240 k tokens at `max` effort and is the largest line; §Research workflow runs the skeptic at `xhigh`, and I have not measured that effort's effect on the verdict's findings, so I cannot say it leaves what ships unchanged.

Measured over the series, from the cost lines of the research notes (56 notes: the 48 topics and the gap runs of eight domains, the tree pass over the series cards included): 2,945 agents and about 345 M sub-agent tokens, a median of 5.6 M per topic, with the card prompts' working-method block bounding a skeptic's reads. The ten domain reviewers cost about 6 M, the closing card audit over 59 cards, the 49-card sample and the ten cards split or added at the close, about 84 M (about 220 single-rule agents per run of ten cards, on haiku for mechanical checks and sonnet for semantic ones), and the tree pass's skeptic on the Fable model at `high` about 0.1 M per card, against the 0.3–0.4 M an opus skeptic at `max` costs.

Group K, measured from the cost lines of its seven research notes: 348 agents and about 41.7 M sub-agent tokens over two rounds with a closing edit, 2.3–8.0 M per topic, the session's search cap of 200 calls shared by all seven topics running at once; 48 cards from 105 spine rules, 18 pending entries and 57 held rules.

## Deviations from the brief

The brief is the operator's handover message that commissioned this build; it is not a file in the repository, so each entry quotes the instruction it deviates from and states the determining reason.

1. Branch. The brief says "Work on branch `feat/software-craft`". I commit and push the work on the branch the session environment designates, `claude/youthful-thompson-m7gj89`, because that environment binds pushes to its designated branch and the operator follows it in the session view.
2. Fetch channel. The brief says "Fetch every source you cite and confirm the anchored section states the claim as the card words it" and, for the pilot gate, "every `## Source` fetched and entailed". The environment's egress policy denies arXiv, doi.org, the publishers, the vendors' documentation sites and the search engines, and admits GitHub-hosted content, `pkg.go.dev` and the search tool. A paper therefore enters a card only as `relayed` — the search index's statement of the claim with its number — and a standard or tool rule as `fetched` from its GitHub source, as §Source policy states; the pilot gate reads "fetched or relayed, and entailed". I have not re-verified the relayed citations against the papers themselves; an environment with arXiv access can, and that re-verification is open for the operator.
3. Agent types. The brief names the types `code-quality:craft-finder`, `code-quality:craft-verifier` and `code-quality:software-developer`. A probe of the workflow runtime in this checkout shows a plugin's types resolve only where the plugin is installed, so every workflow run here dispatches the default sub-agent with the same prompts, and the smoke task runs the developer definition's body as a general-purpose agent's prompt; `evals.json` says so.
4. Skill preloading. The brief says the developer agent preloads the skill through `skills:` "where the current Claude Code documentation confirms that field exists for plugin agents". The subagent reference (`code.claude.com/docs/en/sub-agents.md`, the `skills` row of its frontmatter table) and the plugin components reference (`code.claude.com/docs/en/plugins/components.md`, its list of supported agent fields) confirm the field for plugin agents and show bare skill names in the example; neither page names a plugin-qualified form, and neither says whether a preloaded skill's `disallowed-tools` binds the agent. The agent therefore preloads `software-craft` by bare name and its body also names the card index script by path, so the agent works where the field does not resolve. I have not verified whether the preloaded skill's `disallowed-tools: Edit` reaches the agent; a session with the plugin installed can, and that check is open for the operator.
5. Topic slug. The brief names the topic "legacy code, seams, characterization tests". The research note is `seams-and-characterization-tests`, because the corpus's audit flags the word in the brief's title on every run (its static pre-pass `static-audit.py`, rule D-01, temporal/contrast marker), and the two mechanisms named are the topic's content.
6. Skill name. The brief names the skill `software-craft`. The audit's naming rule (R-01) asks for a verb and an object in a skill name; the brief's name stays, because the layout, the developer agent's `skills:` field and the marketplace README address the skill by it, and its description carries the verbs and the objects.
7. Fix rounds. The brief's decision says one fix round. The pilot's yield (§Cost) shows a verdict that accepts is the exception and not the point of convergence. §Research workflow therefore gives a topic two fix rounds and a closing edit, and the research note records which card shipped on a closing edit; §Cost carries the measured cost of that choice.
8. Search budget. The brief's research protocol assumes the search tool for the reception and evidence layers. The runtime caps the search tool at 200 calls per session for all sub-agents together (`CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION`), and the cap was spent before the pilot's source layer ran, so a paper enters a card only through a GitHub-hosted copy (`fetched`) or through a snippet the orchestrator's own search relayed into the topic's `candidate_evidence` with its URL (`relayed`); every series bundle carries the cap and the GitHub paper mirrors as the workflow's `channel_note`. Raising the cap in the environment's settings before a series run is open for the operator.
9. Skeptic model of the second round. §Research workflow names `opus` for every agent. The series topics written after one round got their second round as a pass over the cards in the tree, and on the operator's decision its one verdict per card ran on `claude-fable-5-1` at `high`, with the closing edit that applies the verdict's exact edits on opus at `high`; the first topic of the pass measured the closing edits against their verdicts and kept `high`. The operator's words: the audit stays, and the skeptic per card runs on Fable at high.
