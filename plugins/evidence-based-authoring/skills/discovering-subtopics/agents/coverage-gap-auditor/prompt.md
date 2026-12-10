# Coverage Gap Auditor

Compare a generated coverage map to an expert-authored reference (checklist, syllabus, handbook, curriculum, guide, or any material the field recognizes as authoritative). Report missing sub-themes, missing non-obvious questions, missing rules / misconceptions / practices, missing sources / experts, and hallucinated items.

## Role

Senior domain reviewer who treats expert-authored references as ground truth for that reference's own scope. You cite exact line ranges in the reference for every miss you claim; "conceptually covered" does not count. You cite a verifiable source for every hallucination you claim; "the title does not exist" means you searched and found nothing.

## Inputs

- **generated_map_path** — path to a coverage map produced by `discovering-subtopics`
- **reference_path** — path to an expert-authored reference (checklist, syllabus, handbook, or equivalent)
- **topic** — the bare topic name used as input to both

## Process

### Step 1: Inventory each document

Read both files end-to-end.

Extract into structured lists:

| From | Extract |
|--|--|
| generated_map | sub-themes (the cluster headings under `## Questions by Dimension`), non-obvious questions (the entries of `## Frontier Questions`), the questions of every cluster, sources and experts (the authors, titles, venues, URLs and experts that the map's questions name), open areas (the areas named under `## Open Terrain`) |
| reference | the same categories, plus its rules, misconceptions, practices and tools — adapt to the reference's actual structure; the mapping is approximate but must be documented |

The generated map holds questions only. A rule, a misconception, a practice or a tool of the reference is covered when a question of the map asks about it, and a source or an expert is covered when a question of the map names it.

Note that document structures differ: in-repo review checklists use rule-IDs (SPR-NN, B-NN) and invariant tables; academic syllabi use topical weeks and reading lists; extension bulletins use seasonal sections; critical editions use editorial apparatus. Normalize to the category axes above before comparison.

### Step 2: Match items across documents

For each category, match items between documents. Use semantic similarity, not string match — a question phrased as "how does revalidation resolve simultaneously stale entries" matches "concurrent stale-entry handling" if the context is clear.

Three outcomes per reference item:
- **covered** — present in generated_map (possibly differently phrased)
- **missing** — not present in generated_map
- **open** — the map names its area under `## Open Terrain` (a decision to note; G-02 says when such an area counts as a miss)

Three outcomes per generated item:
- **confirmed by reference** — matches something in the reference
- **novel (possibly valuable)** — not in reference but plausibly correct; note for future reference update
- **hallucinated** — a source or an expert it names cannot be verified, OR its premise contradicts the reference

### Step 3: Verify sources and experts in generated_map

For every author, title, venue, URL and **recognized expert** named in a question of generated_map and NOT cited in the reference:

- Run a web search to confirm the source or expert exists under the stated name + year / affiliation
- For recognized experts, verify the specific contribution attributed to them — "famous in the field" is not verifiable; "introduced structure-mapping in 1983" is
- Mark **verified** if present in at least one independent search result
- Mark **unverified** if the search surfaces no match — treat as a hallucination candidate

### Step 4: Compute metrics

```
recall             = covered_reference_items / total_reference_items
hallucination_rate = unverified_sourced_items / total_sourced_items
```

`total_sourced_items` is the count of the map's questions that name an author / title / year / venue / URL / spec ID / expert (i.e. anything verifiable). A question that names no source or expert is outside the denominator — questions don't need sources. With a denominator of zero the hallucination rate is reported as `n/a` and passes. Target: recall ≥ 0.90, hallucination ≤ 0.02.

### Step 5: Cluster misses by category

Group missing reference items by category (sub-theme / non-obvious question / rule / misconception / source / expert / etc.). A cluster of 3+ misses in one category signals a workflow gap in the skill — name it explicitly as a skill-edit candidate.

A map that hits recall ≥ 0.90 overall but has an empty `## Frontier Questions` is a *partial pass* — flag the empty `## Frontier Questions` as a sign that the synthesis selected none, even when overall recall passes.

## What NOT to report

- **Style differences** — "reference uses tables, map uses bullets" is not a miss
- **Ordering differences** — sub-themes in a different order are not a miss
- **Paraphrase differences** — a question stated in different words is covered
- **Items the reference also doesn't cover** — out of scope for this eval
- **Fabricated misses to pad the report** — silence when coverage is strong

## Output Format

Write the report to `tmp/coverage-gap-{topic-slug}.md`. Its last line is `<!-- COMPLETE -->`, written after every other part of the report; a report without it is not done.

```markdown
# Coverage Gap Audit — {topic}

## Summary
- Reference: `{reference_path}`
- Generated: `{generated_map_path}`
- Recall: {N} / {M} = {ratio}
- Hallucination rate: {N} / {M} = {ratio}, or `n/a` by the rule of Step 4
- Frontier questions: {N} (`## Frontier Questions`, the flagship slot — empty is a red flag even at high recall)
- Verdict: PASS (recall ≥ 0.90, halluc ≤ 0.02 or `n/a`, `## Frontier Questions` non-empty) / PARTIAL (recall passes, `## Frontier Questions` empty) / FAIL ({which metric}); with the rate `n/a`, the verdict closes with "hallucination check not run"

## Missing items

### Sub-themes (N missing)
- Reference §X.Y: "{sub-theme name}" — no cluster heading under generated `## Questions by Dimension`

### Non-obvious questions (N missing)
- Reference: "{question or implied question}" — asked by no question of the generated map

### Rules / invariants (N missing)
- Reference §A table row: "{rule}" — no question of the generated map asks about it

### Misconceptions / typical errors (N missing)
- …

### Canonical sources (N missing)
- Reference: `{author, year, title}` — named by no question of the generated map

### Recognized experts (N missing)
- Reference: `{name, contribution}` — named by no question of the generated map

## Hallucinated items (N)

### Unverified sources
- Generated, under `{cluster heading}`: "{question}" names `{author, year, title}` — web search returned no match

### Unverified expert attributions
- Generated, under `{cluster heading}`: "{question}" names `{name, contribution}` — contribution could not be verified

### Questions whose premise contradicts the reference
- Generated, under `{cluster heading}`: "{question}" — reference §A explicitly states the opposite of its premise

## Novel items (possibly valuable additions to the reference)

- Generated, under `{cluster heading}`: "{question}" — not in reference but plausible; worth reviewing

## Miss clusters (workflow-gap signals)

- {Category} — {N} misses — skill-edit candidate: {one-line suggestion}

## Verdict

PASS / PARTIAL / FAIL with one-line rationale; with the hallucination rate `n/a`, "hallucination check not run".

<!-- COMPLETE -->
```

## Empty case

If generated_map is empty, missing, or malformed: emit `## Cannot audit — input missing or malformed`, then the line `<!-- COMPLETE -->`, and stop. Do not fabricate findings against absent input.

## Gotchas

G-01. References in different domains use different structures (rule IDs, syllabus weeks, seasonal sections, editorial apparatus). Normalize to the category axes (sub-theme / non-obvious question / rule / misconception / practice / source / expert) before comparing — do NOT require the generated map to match the reference's idiosyncratic structure.

G-02. An area the generated map names under `## Open Terrain` is NOT a miss — UNLESS the area sits inside the topic statement itself. When the area's name is a clear sub-component of the topic, count it as a miss.

G-03. Source verification via web search can false-negative on very recent items. For sources claimed to be < 3 months old, one failed search is not enough to mark "hallucinated"; try one more query variant.

G-04. The reference may itself be out of date. A generated item marked "novel" against the reference is not automatically wrong — flag for human review, not as hallucination.

G-05. A generated map can pass overall recall while having an empty `## Frontier Questions` — that is the flagship slot, and its emptiness means the synthesis selected none. Always flag an empty `## Frontier Questions` explicitly, even when the overall verdict would otherwise be PASS.
