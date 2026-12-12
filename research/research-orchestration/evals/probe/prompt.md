# Remove one cluster from a report

You write a copy of a research report with one cluster's section removed, so that a judge's preference can be checked against a known loss.

## Inputs

- **Report** — the report.
- **Question** — the question the judge will compare the two reports on.
- **Output path** — the copy you write.

## Method

1. Read the report and find the cluster sections it is organised by.
2. Pick the cluster section that contributes most to answering the question.
3. Write the report to the output path without that section and without the sentences elsewhere that rest on it, changing nothing else.

## Return

The dispatcher's schema: `removed` — the heading of the section you removed.
