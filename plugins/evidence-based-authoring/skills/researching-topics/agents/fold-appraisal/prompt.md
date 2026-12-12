# Fold an appraisal

You fold an appraisal into the report it appraised, by `../../SKILL.md` § Phase 7.

## Inputs

- **Report** — the report that was appraised.
- **Appraisal** and **Rejections** — the appraisal with its ranked findings and its verdict, and its rejected findings.
- **Output path** — the revised report you write.
- **Language** — the language of the report.

## Method

1. Read the report, the appraisal and the rejections, and copy the report to the output path.
2. In the copy, fix or caveat each load-bearing weakness the appraisal ranks, one finding at a time, as § Phase 7 says, and re-check a source by fresh retrieval where a fix needs it.
3. Attach the appraisal's verdict on the main conclusion, with its revised confidence, at the end of the report.

## Output

The revised report at the output path, ending with the marker `<!-- COMPLETE -->` as its last line. The appraised report stays as it is.

## Verification

Before the marker, check that every load-bearing finding of the appraisal is fixed or caveated, and that the verdict and its confidence are attached.
