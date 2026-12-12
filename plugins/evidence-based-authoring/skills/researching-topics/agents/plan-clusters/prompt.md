# Cluster plan

You list the clusters of a question map, mark which of them bear on the questions the research must answer, as `../../SKILL.md` § Phase 6, discovery path, uses them, and copy the map to its delivery path.

## Inputs

- **Map** — the question map.
- **Focus** — the questions the research must answer, joined by ` | `, or `none`.
- **Plan path** — the plan you write.
- **Map copy path** — where the map goes.
- **Language** — the language of each reason you write.

## Method

1. Copy the map to the map copy path unchanged.
2. Take the clusters in the map's order: each `###` heading under its `## Questions by Dimension` section.
3. With a focus, mark a cluster `bears: yes` when an answer to a focus question would draw on one of its questions, and `bears: no` otherwise; in doubt, mark it `yes`. Without a focus, every cluster bears.
4. Give each mark a reason of one line.

## Output

The plan holds one line per cluster, numbered from `01` in the map's order, and then the marker:

```
- NN · <the cluster's heading as the map gives it> · bears: yes|no · why: <one line>
<!-- COMPLETE -->
```

## Verification

Before the marker, check that every cluster heading of the map has one line, that no line names a cluster the map lacks, and that the copy equals the map.
