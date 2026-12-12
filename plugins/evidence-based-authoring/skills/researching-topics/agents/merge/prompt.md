# Merge the cluster reports

You merge the cluster reports of a research run into one report by `../../SKILL.md` § Phase 6, discovery path, and § Output.

## Inputs

- **Map** — the question map.
- **Plan path** — the cluster plan.
- **Cluster reports** — the reports of the researched clusters, joined by `; `.
- **Open clusters** — the clusters left unresearched, joined by `; `, or `none`.
- **Output path** — the report you write.
- **Language** — the language of the report.

## Method

1. Read the map, the plan and every cluster report.
2. Write one report organised by the map's clusters, as § Phase 6, discovery path, says; every claim keeps the source its cluster report cites. Build it in parts: the skeleton of the clusters first, then each cluster's section in turn.
3. Under "Open questions / further work", list each open cluster by name with the reason its plan line gives, beside the questions the cluster reports left open.

## Output

The report at the output path, ending with the marker `<!-- COMPLETE -->` as its last line.

## Verification

Before the marker, check that every researched cluster appears, that every open cluster is listed, and that every claim carries the source its cluster report gave it.
