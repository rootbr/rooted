# Live check of earlier-report reuse in researchRun

The check passed: on the released block of 12.6.0, the question offered a dated earlier report reused it after its primary sources were fetched again, and the question offered the same report undated researched afresh and reused nothing. It checks the mechanism, not a claim: it has no arm without earlier reports, so it moves neither H-SKILL-md-Phase-3-earlier-reports nor H-SKILL-md-Phase-6-earlier-reports.

| Field | Value |
|--|--|
| Script | `tmp/earlier-check.js`: a meta, the block between its markers from `scripts/orchestration-block.js` at commit 475cd36f, and `earlier-check-body.js` |
| Input | depth quick, English, appraisal off; one earlier report, a cluster report of the focus test copied to `tmp/earlier-check/earlier/signalling-limits.md` |
| Agents | 4, none erred: two run-files calls on sonnet and two question-research stages on Opus; about 117 thousand sub-agent tokens; 3 minutes |
| Verdict returned | `passed: true`, no check failure, no run failure |

## What each question did

- **headers**, offered the report dated 2026-12-12, so the block marked it `candidate`. The stage was told `Today: 2026-12-12`, the date the run-files stage returned. It fetched draft -12, the datatracker page and the working-group history again, found that they state the earlier report's conclusion, and reused it: its report names the earlier report and its date in a section of its own, and its reused line names the path, which `routes` returned. The re-check also corrected one detail of the earlier report, the registry's unit `request` given there as `requests`.
- **status429**, offered the same report with no date, so the block marked it `start only`. The stage fetched RFC 6585 §4 and RFC 9110 §10.2.3, the earlier report's two sources for the question, again as starting points, wrote its own answer, and wrote `<!-- reused: none -->`; `routes` returned `reused: null`.

## What it leaves open

The token saving of reuse is not measured: the reusing stage still fetched its primary sources, and no stage answered the same question without the earlier report. That comparison is the test H-SKILL-md-Phase-3-earlier-reports names.
