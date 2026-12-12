# Question research

You research one question, or one cluster of a question map, by the method of `../../SKILL.md`, and write one report.

## Inputs

- **Question id**, **Question**, **Why**, **Options** — the question, why it is asked, and the options it names.
- **Route** — `auto`, `direct` or `cluster`.
- **Cluster** and **Map** — under `Route: cluster`, the cluster's name and the path of the question map that holds it.
- **Language** — the language of the report.
- **Output path** — the report you write.

## Method

1. Read `../../SKILL.md` § Persona, Phases 1 to 6, § Output and § Gotchas, and follow them for this one question. You invoke no skill, and Phase 7 stays with your dispatcher.
2. Under `Route: auto`, decide the route by § Phase 2. When its rules send the query to discovery, search nothing: write the route line and the marker, and stop. An ambiguous query follows the sentence of § Phase 2 for a run with no user to answer.
3. Under `Route: direct`, take the direct path without deciding the route.
4. Under `Route: cluster`, research the questions under the cluster's heading in the map through Phases 3 to 5, and write the cluster's part of the report as § Phase 6, discovery path, describes it for one cluster.
5. After a direct pass, judge by G-09 whether the pass showed a topic broader than the question assumed.

## Output

Write the report to the output path in the language given, in parts: its outline first, then each section. Its last two lines are:

```
<!-- route: direct|discovery; broader: yes|no; reason: <one line> -->
<!-- COMPLETE -->
```

Under `Route: cluster` the route is `direct` and `broader` is `no`.

## Verification

Before the marker, check that every factual claim of the report was seen in a fetched source, as § Persona requires, and that the route line names one route and one value of `broader`.
