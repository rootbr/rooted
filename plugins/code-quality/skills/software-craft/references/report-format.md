# Report format

The two documents `scripts/render-reports.py` writes from `craft/verdicts.json`, the `not_run` and `raw` entries of `craft/findings.json` and `craft/plan.json`. Paths are relative to the repository under review.

### Document 1: Craft Review Report

Saved to the config's `review_output` (with `{TICKET_ID}` substituted) or `craft/craft-review-<task>.md`, where `<task>` is the ticket id, the branch, or `worktree` for an uncommitted diff. It holds confirmed, upgraded, modified and restored findings, plus downgraded findings at their new severity; findings an arbiter left `uncertain` sit in a separate section for the author. A finding with a `not_run` mark or without a verdict is unsettled: its skeptic, second skeptic or arbiter returned nothing after a retry, so it sits under Unsettled findings, outside the finding counts and every verdict count, and a finder job that returned nothing after a retry sits under Not reviewed. A build run adds the developer agent's report under "What was built". Critical and major findings are shown in full, critical first; minor findings and suggestions sit in the table, and below it each one's code and fix stand as fenced blocks under its id. A Location reads `path:line` · `symbol`, the line being the added line of the plan's inventory that holds the first line of the finding's code; where no added line holds it, the Location reads `path` · `symbol`. Every line of the executive summary stands in every report, a count of zero included, so each line keeps its place from one report to the next. The Not searched line counts the files the pre-pass skipped from the change, by deny-list reason, and the finder jobs the job cap dropped (`dropped_jobs` of `craft/plan.json`); the review's own output and `config.md`, which the `meta` cards audit, are not counted. The gravest severity shown sets the recommendation of a complete review, and the line names that severity's count as its basis: Block for a critical finding, Fix before merge for a major one, Merge with fixes for a minor one, Merge otherwise. Bold marks the recommendation's verdict and nothing else in either document. An incomplete review — a finder job not reviewed or a finding unsettled — keeps Block or Fix before merge when a critical or major finding is shown, names No merge verdict otherwise, and adds the note of what to run:

```markdown
- Recommendation: **No merge verdict** — review incomplete: J finder job(s) not reviewed, S finding(s) unsettled; run the jobs again with `scripts/bundle-run.py <the run's options> --stage find --only '<label>' …` and verify what they find; settle the findings with `scripts/bundle-run.py <the run's options> --stage verify --findings craft/findings.json --only '<id>' …`
- Recommendation: **Fix before merge** — 2 major finding(s); review incomplete: …
```

The note names the jobs' call when J is above 0 and the findings' call when S is above 0, joined by `; `.

```markdown
# <task> Craft Review

## Executive Summary
- Reviewed: <diff_ref> (<committed | worktree>) — N files (SIZE); languages: <language counts>
- Passes: N card jobs, M logic slices, K project invariants (fallback, if used)
- Not searched: F file(s) skipped (<count> <reason>, …); D finder job(s) dropped by the job cap
- Findings: N (X critical, Y major, Z minor, W suggestion)
- Verification: N raw → M confirmed, D downgraded, K rejected, U flagged for the author, S unsettled
- Not reviewed: J finder job(s); S finding(s) unsettled
- Fix round: <F fixed, L left with their reason | none>
- Recommendation: **Block** — N critical finding(s) / **Fix before merge** — N major finding(s) / **Merge with fixes** — N minor finding(s) / **Merge** — no critical, major or minor finding, or **No merge verdict**, with the incomplete-review note above

## What was built
(the developer agent's report: what changed by path:Symbol, cards applied, what was verified and how, what could not be verified, deviations from the design brief, open questions)

## Critical & Major Findings

### <RULE>.<n>: <title>
- Severity: Critical | Major
- Rule: `<rule_id>` — <one-line source>
- Location: `path:line` · `symbol`
- Code: the flagged snippet, fenced in the file's language
- Problem: what is wrong and why it matters
- Suggested fix: corrected code in the file's language
- Rationale: the mechanism

## Minor & Suggestions

| # | Severity | Rule | Location | Finding |
|---|---|---|---|---|

### <RULE>.<n>
- Code: the flagged snippet, fenced in the file's language
- Suggested fix: corrected code in the file's language

## Needs the author's decision
(only when an arbiter ruled uncertain: both sides' evidence)

## Unsettled findings
(only when a finding is unsettled)

### <RULE>.<n>: <title>
- Severity as found, Rule, Location, Problem
- Not answered: the skeptic (verify) | the second skeptic (defend) | the arbiter (arbiter)
- Rejection, Defense: the evidence each gave, where it exists

## Not reviewed
(only when a finder job returned nothing after a retry)

- `<label>` — `<rule_id>` · <card or invariant title | logic and correctness pass>
```

### Document 2: Rejection Report

Saved next to the review report with the `-rejections` suffix. Contents: every finding rejected or downgraded during verification, with the evidence the skeptic opened; a rejection an arbiter upheld carries the arbiter's evidence too. The unsettled findings and the finder jobs not reviewed, as Document 1 defines them, stand here under their own headings too, and so do what the Not searched line counts, each file with its reason and each dropped job by label, and the finder jobs that ran clean, those whose `raw` entry in `craft/findings.json` holds an empty findings array.

```markdown
# <task> — Rejection Report

## Summary
- Raw findings submitted to verification: N
- Confirmed (in review report): M
- Rejected: K · Downgraded: D · Modified: X · Flagged for the author: U
- Unsettled (not judged): S · Finder jobs not reviewed: J · Finder jobs that ran clean: C

## Rejected Findings

### ~~<RULE>.<n>: <title>~~
- Original severity, Rule, Location, Original finding
- Verdict: Rejected
- Evidence: what was opened — a comment, a git log line, a project-context sentence, surrounding code

## Downgraded Findings

### <RULE>.<n>: <title> _(<original> → <new>)_
- Verdict: Downgraded
- Evidence: why the severity was too high

## Unsettled Findings
(only when a finding is unsettled)

### <RULE>.<n>: <title>
- Rule, Location
- Not answered: the side that returned nothing
- Rejection: the first skeptic's evidence, where it rejected

## Not Reviewed
(only when a finder job returned nothing after a retry)

- `<label>` — `<rule_id>` · <card or invariant title | logic and correctness pass>

## Not Searched
(only when a file was skipped or a job dropped)

- `<path>` — skipped: <deny-list reason>
- `<label>` — dropped by the job cap (<severity>, <N> lines)

## Ran Clean
(only when a finder job returned no finding)

- `<label>` — `<rule_id>` · <card or invariant title | logic and correctness pass>
```
