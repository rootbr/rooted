# Q4: reasoning effort and thinking length — price and gain on coding and agentic tasks

## Answer

On current Claude models, coding quality rises steeply from `low` to `high` effort and gains little above `high`, while cost and latency keep rising: Anthropic's own sweep of Claude Opus 5.5 on a 478-problem SWE-bench Pro subset gives 87.4 / 92.8 / 95.3 / 96.7% solved at `low` / `medium` / `high` / `xhigh` for $0.11 / $0.21 / $0.29 / $0.74 per task, so `xhigh` bought 1.4 points for 2.5 times the cost of `high` (F1). Above `high` the sign of the gain depends on the benchmark: Claude Fable 5.2 peaks at `xhigh` on FrontierCode 2.0 (+3.8 points over `high` for 2.1 times the cost) but not on CursorBench, Opus 5.5 scores best at `medium` on FrontierCode 1.1 because higher effort makes out-of-scope changes the grader penalises, and `max` costs 1.5–3.2 times more than `xhigh` for between −3.4 and +3.7 points (F4, F5, F8, F9, F13). The only preregistered paired experiment on Claude coding effort (25 hard SWE-bench Verified tasks in Claude Code) found no gain from `xhigh` over `low` for Claude Opus 5 (16 vs 17 resolved) at 4.8 times the cost per resolved task, a significant gain from `high` over `low` for Claude Sonnet 5, and every timeout and empty patch at `high` or `xhigh` (F6). The latency price is large: in one practitioner's relay of Terminal-Bench 4.0 runs, Opus 5.5's median wait before its answer starts was 31.8 s at `high`, 132 s at `xhigh` and 693 s at `max` (F13), the same order as the thinking pauses of the developer agent's design dispatch. The overthinking literature shows that more thinking can lower accuracy (an inverted U in chain length, constructed inverse-scaling tasks, forced extra thinking past a point), but almost all of it measures math or synthetic tasks, and on SWE-bench Verified o1 at `high` effort resolved more issues and overthought less than at `low` (F14–F20). No source I opened measured effort per phase of one coding agent, design against implementation; the nearest evidence is mixed — architect/editor splits helped some model pairs on Aider's benchmarks and lost to the strong model alone in others, Anthropic's advisor pairing "bought about what more effort does", and Anthropic's own example plans at `medium` and raises effort for the long unattended part (F27–F29). The best-measured saving without loss on checkable work is to run at a lower effort and re-run only the failures at `high`: about 97% solved for about $0.17 per task against 95.3% for $0.29 with everything at `high` (F2). Prompt wording is a second lever with measured size: asking an agent to develop several approaches and compare them multiplied reasoning tokens 2.4–7.4 times with no success gain, while Anthropic reports that instructions to think less do not reliably reduce thinking on Fable 5.2, so the effort parameter, not prose, is the thinking control (F7, F23).

## Findings

### F1. On Claude Opus 5.5, effort buys coding accuracy up to `high`; `xhigh` adds about 1.4 points for 2.5 times the cost of `high`.
- **Source**: Anthropic, "Optimizing for cost and intelligence", Claude Platform Docs, 2026, https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence — § "Tune effort" (table) and reference 3 "SWE-bench Pro".
- **Quote**: "Measured against `high`, Claude Opus 5.5 scored about 2.5 points lower at its default, `medium`, for about 70% of the cost per task, and about 8 points lower at `low` for about a third of the cost; `xhigh` scored about 1.4 points higher for 2.5 times the cost of `high`."
- **Kind**: industrial measurement (vendor, own model).
- **Numbers**: SWE-bench Pro subset, 478 problems, harness-internal (not comparable with the public leaderboard), 16,384-token cap per turn (cut 2 `xhigh` attempts); two runs pooled at `low`/`medium`/`high`, one run at `xhigh`; Opus 5.5 `low` 87.4% $0.11, `medium` 92.8% $0.21, `high` 95.3% $0.29, `xhigh` 96.7% $0.74 per task; no interval given. On 463 of the problems, Claude Fable 5.2 solved 94.6% at `low` for $0.39 and 96.3% at `high` for $1.39 per solved task (one run each). Claude Sonnet 5.5 at `medium` scored about 7 points below its default `high` for about 59% of the cost. Task dependence: on an internal defect-search benchmark (10 runs per setting) Opus 5.5 scored 34 points lower at `low` than at `medium`; Fable 5.2 scored 4.3 points lower at `low` than at `high` for 37% less.
- **Strength**: moderate — large task set and real billing, but one or two runs, no intervals, a single `xhigh` run, and the vendor measures its own product.
- **Contradicted by**: F6 (no effort gain for Claude Opus 5 on hard SWE-bench Verified tasks); F4 (Opus 5.5 FrontierCode 1.1 best at `medium`).

### F2. Running at a lower effort and re-running only failed tasks at `high` matches or beats everything-at-`high` for about 60% of its cost, given a reliable failure signal.
- **Source**: Anthropic, "Optimizing for cost and intelligence", 2026, same URL — § "Re-run failures at higher effort" and reference 3 "Escalation figures".
- **Quote**: "When a task’s outcome is checkable, the cheapest policy on the effort curve is not a fixed setting: run every task at a low setting and re-run only the failures at a higher one."
- **Kind**: industrial measurement (policy computed task by task from the F1 runs, not run prospectively).
- **Numbers**: Opus 5.5, same 478 problems: `low` then `high` on failures 96.4–97.5% for about $0.17 per task; `medium` then `high` 96.0–97.1% for about $0.24; `high` re-run on its own failures 96.9% for $0.31; everything at `high` 94.8–95.8% for $0.29. At `low`, 13% of tasks failed. The page states two conditions: a failure signal (here the benchmark's own tests) and two runs' wall-clock time on every first-pass failure; it also states "Most of the small lift is the second attempt".
- **Strength**: moderate — computed retrospectively from two runs per setting; the failure signal is the hidden test suite, which a project's own tests may not match.
- **Contradicted by**: F6 — an evidence-triggered escalation rule (simulated on static runs, triggered by in-run evidence rather than final test failure) activated on 64–68% of tasks and did not improve the cost–success frontier.

### F3. Anthropic's guide for Claude Fable 5.2 places most of the capability gain at `high` and calls the `xhigh` gain on its coding evaluations slight.
- **Source**: Anthropic, "Prompting Claude Fable 5.2", Claude Platform Docs, 2026, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 — § "Calibrate effort"; and "Effort", https://platform.claude.com/docs/en/build-with-claude/effort — § "Recommended effort levels".
- **Quote**: "`xhigh` is for your hardest long-running coding and agentic work where you’ve measured a gain. It raised scores slightly on Anthropic’s internal coding evaluations and used many more tokens."
- **Kind**: vendor documentation (unpublished internal testing).
- **Numbers**: none published on the page. Further statements: "The step from `medium` to `high` raised scores on most of the coding and knowledge-work evaluations that Anthropic tracks"; "Above `high`, gains are uneven and task-dependent"; at `high` and above the model "thinks before almost every reply, including a reply to a greeting". The effort page's level table gives the typical `xhigh` use case as "Long-running agentic and coding tasks (over 30 minutes) with token budgets in the millions".
- **Strength**: weak — vendor guidance without published numbers, though consistent with F1 and F5.
- **Contradicted by**: F5 (Fable 5.2 on FrontierCode 2.0 gains 3.8 points from `high` to `xhigh`); F10 (whole-repository generation gains through `xhigh`).

### F4. Claude Opus 5.5 at `medium` matches Claude Opus 5 at `high` on Anthropic's coding evaluations, thinks more per turn than Opus 5 at `xhigh` and `max`, and on FrontierCode 1.1 scores best at `medium`.
- **Source**: Anthropic, "Claude Opus 5.5 System Card", 2026, https://www-cdn.anthropic.com/fc1b44717c85dc068bc6ba5024219938094694bd/Claude%20Opus%205.5%20System%20Card.pdf — § 8.4 FrontierCode (pp. 175–176), § 8.5 Terminal-Bench 4.0 (pp. 177–178), § 8.8 CursorBench 4.0 (pp. 179–180); and "Prompting Claude Opus 5.5", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5 — § "Calibrate effort".
- **Quote**: "Note: There is a decline in model performance on FrontierCode (Main and Extended) above medium effort. The evaluation is designed around writing mergeable code diffs without requiring human edits, so its grading penalizes out-of-scope changes that may be unnecessary, even if they are high quality or helpful."
- **Kind**: industrial measurement (benchmarks run by Cognition and Cursor, reported by the vendor) plus vendor documentation.
- **Numbers**: FrontierCode v1.1 (150 tasks, mean@5, Claude Code harness): `medium` 54.6% Main / 65.3% Extended, `max` 54.4% / 63.6%; no intervals. CursorBench 4.0: `medium` 52.5% (about $3 per task), `high` 56.0% (about $4), `xhigh` 56.0%, `max` 57.8%; single results, no intervals. Terminal-Bench 4.0 (66 tasks, 5 trials, SE ±2.6): `xhigh` 66.4%, `max` 64.8%, "within noise". Prompting guide: "At a given level, Claude Opus 5.5 tends to think more per turn than Claude Opus 5, especially at `xhigh` and `max`."
- **Strength**: moderate — third-party harnesses, but single results without intervals on two of three benchmarks.
- **Contradicted by**: F5 (Fable 5.2 on FrontierCode 2.0, whose scope grading was loosened, rises to `xhigh`).

### F5. Claude Fable 5.2 peaks at `xhigh` on FrontierCode 2.0 and at `max` on CursorBench; `max` costs about 3 times `xhigh` and about 3.6 times the output tokens of `high`.
- **Source**: Anthropic, "System Card: Claude Fable 5.2 & Claude Mythos 5.2", 9 November 2026, https://www.anthropic.com/document/claude-fable-5-2-mythos-5-2-system-card — § 8.4 FrontierCode (p. 209), § 8.8 CursorBench 4.0 (pp. 213–214), § 2.3.3 (p. 34).
- **Quote**: "Across the five effort settings, Fable 5.2 scored 34.2% at low, 37.6% at medium, 45.3% at high, 49.1% at xhigh, and 45.7% at max (Figure 8.4.A). Its score peaked at xhigh, compared with top scores of 45.5% for Opus 5.5 (at max), 42.8% for GPT-6 Astra (at max), and 32.4% for Fable 5.1 (at xhigh)."
- **Kind**: industrial measurement (Cognition and Cursor runs reported by the vendor).
- **Numbers**: FrontierCode 2.0, 132 tasks, mean@5: cost per task $2.10 / $2.48 / $6.72 / $14.19 / $44.70 from `low` to `max`; 22 of 660 `max` attempts timed out, none at lower levels; single result, no interval. CursorBench 4.0: 53.2 / 54.8 / 56.9 / 56.3 / 60.0% from `low` to `max`; about 99,000 output tokens per task at `high` against about 353,000 at `max`; single result, no interval. § 2.3.3: Claude Mythos 5.2 (same model) "left doable, requested work undone in 6–13% of sessions at medium to xhigh effort, compared with 4% for Claude Fable 5.1".
- **Strength**: moderate — independent harnesses, single results.
- **Contradicted by**: F3 (internal coding gains at `xhigh` described as slight); CursorBench in the same card (`xhigh` 0.6 points below `high`).

### F6. In a preregistered paired experiment on hard SWE-bench Verified tasks in Claude Code, `xhigh` did not beat `low` for Claude Opus 5, and `xhigh` was dominated by `high` for Claude Sonnet 5.
- **Source**: Weinberger, S.; Hozez, A., "Prompt-Induced Waste in Coding Agents: Reasoning, Effort, Harness Design, and End-to-End Cost", arXiv:2608.01347v6, 2026, https://arxiv.org/abs/2608.01347 — Appendix N "SWE-Effort Campaign" (pp. 33–34) and Appendix M.
- **Quote**: "For Opus 5, resolved counts were 17/25 at low, 18/25 at high, and 16/25 at xhigh (McNemar xhigh vs. low, p = 1.0), with cost per resolved task of $0.75, $1.89, and $3.62, respectively."
- **Kind**: controlled experiment (preregistered, paired by task).
- **Numbers**: 25 SWE-bench Verified instances whose gold patches touch at least 2 files and 40 lines; Claude Code 2.1.220 at `low`, `high`, `xhigh`; 150 cells; official SWE-bench Docker evaluator. Sonnet 5: 12/25, 19/25, 17/25; cost per resolved task $1.76, $2.32, $3.00; `high` vs `low` 7 rescues, 0 regressions, p = 0.016; `xhigh` vs `low` p = 0.125, not significant after Holm correction. `xhigh` vs `low` added 12–16k thinking tokens and 23–30 turns and multiplied billed cost 2.4–4.5 times; all six timeouts and all four empty patches occurred at `high` or `xhigh`; the two Opus `xhigh` regressions were a scope-expanding edit that broke passing tests and a timeout with an empty diff. Three of six `xhigh` rescues reproduced on a second repetition. Appendix M (8 tasks, 320 runs, all solved at `low`): static maximum effort raised cost per success 1.5–2.8 times, gained no success and lost one.
- **Strength**: moderate — preregistered and paired, but small n, previous-generation models, and substantial run-to-run variance (six of ten discordant tasks were solved by both settings on rerun).
- **Contradicted by**: F1 (effort buys accuracy on SWE-bench Pro for Opus 5.5); F10 (whole-repository generation gains through `xhigh`).

### F7. Instructions that ask a coding agent for several approaches, deep thinking or high certainty multiply reasoning or verification cost without raising success.
- **Source**: Weinberger & Hozez, arXiv:2608.01347v6, 2026 — § 3 "Prompt wording changes agent work and cost", § 4–5, Table 1 and Table 2 (pp. 3–5).
- **Quote**: "The instruction to develop several approaches, compare their trade-offs, and implement the best one increased reasoning tokens by 2.4–7.4× across all six open models at comparable success, with the effect reproduced on the frozen holdout."
- **Kind**: controlled experiment (preregistered, 4,644 runs, condition-blind trace annotation).
- **Numbers**: forced branching, 878 runs in 225 paired blocks: success 96.5% baseline vs 95.2% branching; on easy cells 98.8% vs 96.4% with about 3 times the scope violations; an exploratory +4.8-point gain on hard cells fell to +0.4 on cross-fitted validation. Deep-thinking wording raised reasoning 1.6–2.2 times; certainty wording 1.3–1.9 times and +1.75 post-success tool calls. Runs at redundant-verification level 3+ cost 18.25 times the clean-run median, made 15 vs 6 tool calls and took about 3 times the wall-clock, with no success gradient. A bounded-efficiency template (scope, smallest sufficient change, stopping rule) had no measurable cost penalty, but on an ambiguous specification its stop-early framing produced 3/5 hidden-test failures vs 0/5 because the requirements file went unread (Appendix M).
- **Strength**: moderate — large preregistered sample; the reasoning ratios come from six open models served by Together, the tasks are mostly well specified, and the authors state that architecture-dependent tasks are few.
- **Contradicted by**: none found.

### F8. On a 53-task production-engineering benchmark, Claude Opus 5 gains 13 points from `low` to `high` and about 2 from `high` to `max` for 76% more cost.
- **Source**: Williams, J.; Farris, D.; Farris, J.; Jiao, J., "SWE-Serve: Benchmarking Agentic Engineering for Production Inference Serving", arXiv:2609.26777v1, 2026, https://arxiv.org/abs/2609.26777 — § 5 effort paragraph and Appendix Table 9.
- **Quote**: "For Claude Opus 5, moving from high to max effort raises pass@1 only modestly, from 74% to 75%, while increasing mean cost by 76% ($9.89 to $17.40 per task)."
- **Kind**: controlled experiment (effort sweep on a benchmark, no significance test).
- **Numbers**: 53 SGLang tasks, K = 3 runs. Opus 5 mean pass@1: `low` 60.4%, `medium` 68.6%, `high` 73.6%, `xhigh` 72.3%, `max` 75.5% (leaderboard interval ±4%). Sonnet 5: `high` 57.9%, `xhigh` 64.2%, `max` 61.0%. Opus 5 at `max` took 57.5 min and 122k output tokens per task.
- **Strength**: moderate — three runs per configuration, intervals of about ±4 points that cover the `high`/`xhigh`/`max` differences for Opus 5.
- **Contradicted by**: F6 (Opus 5 gains nothing from effort on hard SWE-bench Verified tasks).

### F9. Whole-repository generation from a specification gains pass@1 steadily from `low` to `xhigh` and saturates from `xhigh` to `max`; reasoning concentrates in one early planning peak.
- **Source**: Ding, H. et al., "E2E-SWE: Benchmarking LLMs on Building Working Codebases from Scratch", arXiv:2609.38335v1, Meta, 2026, https://arxiv.org/abs/2609.38335 — § "Impact of reasoning effort", Figure 5, § 4.3 "Reasoning Distribution".
- **Quote**: "From low through xhigh, both models use progressively more output tokens and consistently achieve higher pass@1, indicating that whole-repository generation benefits strongly from longer reasoning. The gains eventually saturate: moving Opus 4.8 from xhigh to max consumes considerably more tokens without further improving pass@1."
- **Kind**: controlled experiment (effort sweep on a benchmark) plus observational trajectory analysis.
- **Numbers**: 186 tasks in 11 languages; sweep on Claude Opus 4.8 and GPT-5.5, per-level values given only in Figure 5; Opus 4.8 at `xhigh` 51.9% pass@1 with 208.5k output tokens per rollout. For 11 of 13 models the longest reasoning turn falls within the first 12 agent turns, for six within the first four; the largest P90 peak exceeds 100k tokens.
- **Strength**: moderate — one benchmark, values for the sweep only in a figure, no intervals in the text; the task type (build from an empty workspace) is planning-heavy.
- **Contradicted by**: F4 and F6 (no or negative gain above `medium`/`low` on scoped changes to existing code).

### F10. On Aider's 225-exercise polyglot benchmark, more effort or a thinking budget raised the pass rate by 1.3–11 points in every listed pair, mostly at 1.6–2.8 times the cost and 1.6–3.7 times the time per case.
- **Source**: Aider, "Aider LLM Leaderboards" and `polyglot_leaderboard.yml`, 2025, https://aider.chat/docs/leaderboards/ and https://github.com/Aider-AI/aider/blob/main/aider/website/_data/polyglot_leaderboard.yml — entries named below.
- **Quote**: "tests LLMs on 225 challenging Exercism coding exercises across C++, Go, Java, JavaScript, Python, and Rust."
- **Kind**: industrial measurement (practitioner benchmark, single runs).
- **Numbers** (pass rate 2, total cost, seconds per case): GPT-5 `low` 81.3%, $10.37, 62.4 s; `medium` 86.7%, $17.69, 118.7 s; `high` 88.0%, $29.08, 194.0 s. o3-mini `medium` 53.8%, $8.86, 47.2 s; `high` 60.4%, $18.16, 124.6 s. Claude 3.7 Sonnet without thinking 60.4%, $17.72, 28.3 s; with 32k thinking tokens 64.9%, $36.83, 105.2 s. Claude Sonnet 4: 56.4% → 61.3%, 29.8 → 79.9 s. Claude Opus 4: 70.7% → 72.0%, $68.63 → $65.75, 42.5 → 44.1 s (the exception to the cost range). Gemini 2.5 Flash (05-20): 44.0% without thinking → 55.1% with 24k, $1.14 → $8.56, 12.2 → 53.9 s (the other exception).
- **Strength**: weak — one run per entry, small self-contained exercises, no intervals.
- **Contradicted by**: none found.

### F11. With GPT-5.4 on SWE-bench Lite, `high` effort helped in Codex CLI but not in a different harness; `low` and `medium` were nearly equal.
- **Source**: O'Connor, L. J., "Self-Programmed Execution for Language Model Agents", arXiv:2605.06898, 2026, https://arxiv.org/abs/2605.06898 — "Observation 4" and Appendix C table.
- **Quote**: "The S PELL agent resolved 171/300 tasks at medium effort, nearly matching Codex (172/300) on accuracy at lower total cost; however, high effort benefited the Codex agent (185/300 resolved) but not the S PELL agent (171/300)."
- **Kind**: controlled experiment (single author, one run per setting).
- **Numbers**: Codex CLI, 300 tasks: `low` 170 resolved, $136.79, 134.09M tokens; `medium` 172, $161.82, 155.96M; `high` 185, $236.73, 220.67M.
- **Strength**: weak — one run, one model, no interval; it shows that the effort gain depends on the harness, as F7's authors also report.
- **Contradicted by**: none found.

### F12. Effort lowers output tokens even without thinking: Claude Opus 4.5 at `medium` matched Sonnet 4.5's best SWE-bench Verified score with 76% fewer output tokens.
- **Source**: Anthropic, "Introducing Claude Opus 4.5", 2025, https://www.anthropic.com/news/claude-opus-4-5 — body text and methodology footnote.
- **Quote**: "Set to a medium effort level, Opus 4.5 matches Sonnet 4.5’s best score on SWE-bench Verified, but uses 76% fewer output tokens."
- **Kind**: industrial measurement (vendor announcement).
- **Numbers**: at its highest effort Opus 4.5 exceeded Sonnet 4.5 by 4.3 points with 48% fewer tokens; footnote: "Exceptions: SWE-bench Verified (no thinking budget)". No n or interval stated.
- **Strength**: weak — announcement figures without method detail; an earlier model.
- **Contradicted by**: none found.

### F13. The latency price of high effort is steep: on Terminal-Bench 4.0 runs, Opus 5.5's median wait before the answer starts rises from 31.8 s at `high` to 132 s at `xhigh` and 693 s at `max`, for equal scores at `xhigh` and `max`.
- **Source**: Smaje, H., "Reasoning effort in Claude Code and Codex: where max stops paying", blog, 2026, https://smaje.net/blog/reasoning-effort — relaying Artificial Analysis Terminal-Bench 4.0 runs (end of September 2026) and a latency measurement of 28 September 2026.
- **Quote**: "On Opus 5.5 it takes more than five times as long as xhigh to start and scores the same on Terminal-Bench."
- **Kind**: practitioner guidance relaying a third-party measurement.
- **Numbers**: Terminal-Bench 4.0 score, Opus 5.5 `low` 31.3%, `medium` 52.5%, `high` 56.6%, `xhigh` 59.6%, `max` 59.6%; Fable 5.1 40.4 / 44.9 / 52.0 / 55.1 / 52.0%. Median wait before the answer starts (about 10,000 input tokens, 72-hour medians, provider API, thinking included): Opus 5.5 7.8 / 17.8 / 31.8 / 132 / 693 s; Fable 5.1 4.7 / 6.1 / 12.7 / 103 / 254 s. Per-attempt cost for Opus 5.5 relayed as $1.29 / $2.94 / $3.88 / $7.35 / $11.24, attributed to Anthropic's runs. Task count and trials not stated.
- **Strength**: weak — secondary relay, harness-dependent, n not stated; I did not find the cost figures in the Opus 5.5 system card text.
- **Contradicted by**: F4 (Anthropic's own Terminal-Bench 4.0 run: `xhigh` 66.4%, `max` 64.8%, within noise — consistent on the score, different absolute level).

### F14. On SWE-bench Verified, o1 at `high` effort resolved more issues and overthought less than at `low`; overthinking, not reasoning length, predicted failure.
- **Source**: Cuadron, A. et al., "The Danger of Overthinking: Examining the Reasoning-Action Dilemma in Agentic Tasks", arXiv:2502.08235v1, 2025, https://arxiv.org/abs/2502.08235 — § 1, § 5.4 "Overthinking and Token Usage", § 5.6, Figure 1, Figure 3, Table 4.
- **Quote**: "Running o1 with high reasoning effort achieves 29.1% issue resolution but costs $1,400, while the low reasoning variant reaches 21.0% at 3.5× lower cost ($400)."
- **Kind**: observational study with a small selection intervention.
- **Numbers**: 4,018 trajectories, OpenHands CodeAct; overthinking score (LLM judge validated against experts) vs resolution rate R² = 0.892 for reasoning models; o1 `low` overthinking 2.774 ± 3.081 vs `high` 2.426 ± 2.880 ("35% higher overthinking scores" at `low`, statistically significant). Choosing the lower-overthinking of two `low` runs: 27.3% at $800; of three: 30.3%. Native function calling raised o1 from 29.1% to 47.7%.
- **Strength**: moderate for the correlation; weak for causation (a judge-scored behaviour, selection among samples).
- **Contradicted by**: F15–F17 report accuracy falling with more thinking, on non-agentic tasks.

### F15. On constructed tasks, longer reasoning lowers accuracy for frontier reasoning models, and Claude models grow more distracted by irrelevant content, including misleading code snippets.
- **Source**: Gema, A. P. et al. (Anthropic Fellows Program), "Inverse Scaling in Test-Time Compute", Transactions on Machine Learning Research 12/2025, arXiv:2507.14417v2, https://arxiv.org/abs/2507.14417 — Abstract, § 1, § 3, § 4.1.
- **Quote**: "We construct evaluation tasks where extending the reasoning length of Large Reasoning Models (LRMs) deteriorates performance, exhibiting an inverse scaling relationship between test-time compute and accuracy."
- **Kind**: controlled experiment on tasks designed to elicit the effect.
- **Numbers**: budgets set by prompt keywords plus token counts ("0", "1,024", "2,048", "4,096" …) for Claude and open models and `low`/`medium`/`high` for o-series; three repetitions per budget (controlled), five samples per question (natural); 2,500 questions each for Misleading Math and Misleading Python; Claude Opus 4 drops from near-perfect accuracy with Python-code distractors as traces lengthen.
- **Strength**: moderate for the existence of the effect; weak for transfer to coding agents, since the tasks were built to show it.
- **Contradicted by**: F14 (more effort, less overthinking on SWE-bench).

### F16. Reasoning models spend most of their tokens after the first correct answer on easy problems, and self-training can cut tokens by about half without accuracy loss on math.
- **Source**: Chen, X. et al. (Tencent), "Do NOT Think That Much for 2+3=? On the Overthinking of o1-Like LLMs", arXiv:2412.21187v2, 2025, https://arxiv.org/abs/2412.21187 — § 1, § 2 (Figure 5).
- **Quote**: "On average, o1-like models consumed 1,953% more tokens than conventional models to reach the same answer."
- **Kind**: observational study plus controlled training experiment.
- **Numbers**: the first solution round is correct in more than 92% of cases and generally holds less than 60% of the tokens (QwQ-32B-Preview on ASDIV: 287 tokens, 38.7%); self-training cut QwQ-32B-Preview output tokens by 48.6% on MATH500 at maintained accuracy. Tasks: GSM8K, MATH500, GPQA, AIME.
- **Strength**: moderate for math; weak for agentic coding (not tested).
- **Contradicted by**: F14.

### F17. Accuracy follows an inverted U in chain-of-thought length; the optimal length shrinks as models grow stronger and grows with task difficulty.
- **Source**: Wu, Y.; Wang, Y.; Ye, Z.; Du, T.; Jegelka, S.; Wang, Y., "When More is Less: Understanding Chain-of-Thought Length in LLMs", arXiv:2502.07266v3, 2025, https://arxiv.org/abs/2502.07266 — Abstract, § 2.1.
- **Quote**: "we demonstrate that task accuracy typically follows an inverted U-shaped curve with CoT length, where performance initially improves but eventually decreases as the number of CoT steps increases."
- **Kind**: controlled experiment (synthetic) plus observational study (real models) plus theory.
- **Numbers**: Qwen2.5 Instruct 1.5B–72B on MATH Level 5, 60 sampled solutions per question, 30 questions per model; optimal length 14 steps at 1.5B, 4 steps at 72B; at 72B the optimal-vs-longest gap reaches 40% accuracy; difficulty vs optimal length p = 1×10⁻⁸ (100 questions).
- **Strength**: weak for this question — non-reasoning instruct models, length induced by sampling and prompting, math only.
- **Contradicted by**: F9 (gains up to `xhigh` on planning-heavy coding).

### F18. Forcing a reasoning model to keep thinking raises accuracy at first and lowers it later; spending the same tokens on parallel samples does better.
- **Source**: Ghosal, S. S. et al., "Does Thinking More Always Help? Mirage of Test-Time Scaling in Reasoning Models", NeurIPS 2025, arXiv:2506.04210v3, https://arxiv.org/abs/2506.04210 — Abstract, § 2, § 4.
- **Quote**: "For example, in Figure 7(a), when evaluating the DeepSeek-R1-Distill-Qwen-1.5B model on GSM-8K, increasing the thinking budget from 385 tokens (standard thinking) to 16000 tokens using the “Wait & Think More” approach results in a 11.8% performance drop."
- **Kind**: controlled experiment.
- **Numbers**: DeepSeek-R1-Distill Qwen-1.5B, Qwen-7B, Llama-8B on GSM8K, MATH-500, AIME 2024; budgets 256–16,384; parallel thinking at the same budget +10.1% in the quoted case, up to 20% over extended thinking overall.
- **Strength**: moderate within scope; weak for frontier models with adaptive thinking.
- **Contradicted by**: F19 (budget forcing first raises AIME accuracy).

### F19. Budget forcing (cutting thinking off, or appending "Wait") controls thinking length; extending it raised AIME24 accuracy from 50% to 57% and then flattened.
- **Source**: Muennighoff, N. et al., "s1: Simple test-time scaling", arXiv:2501.19393v3, 2025, https://arxiv.org/abs/2501.19393 — Abstract, § 4.2.
- **Quote**: "In Figure 4 (left), we expand the plot from Figure 1 (middle) showing that while we can improve AIME24 performance using our budget forcing technique (§3) and more test-time compute it does eventually flatten out at six times. Suppressing the end-of-thinking token delimiter too often can lead the model into repetitive loops instead of continued reasoning."
- **Kind**: controlled experiment.
- **Numbers**: s1-32B (Qwen2.5-32B fine-tuned on 1,000 traces); AIME24 50% → 57% with forcing.
- **Strength**: moderate within scope (one open model, math); the technique needs control of the decoding loop, which the Claude API does not expose.
- **Contradicted by**: F18.

### F20. Among several samples of the same question, the shortest reasoning chain is most often correct; stopping at the first finished chains saves tokens and wall time.
- **Source**: Hassid, M.; Synnaeve, G.; Adi, Y.; Schwartz, R., "Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning", arXiv:2505.17813v2, 2026, https://arxiv.org/abs/2505.17813 — Abstract, § 1.
- **Quote**: "We first demonstrate that shorter reasoning chains within individual questions are significantly more likely to yield correct answers—up to 34.5% more accurate than the longest chain sampled for the same question."
- **Kind**: controlled experiment.
- **Numbers**: four reasoning LLMs; AIME 2024, AIME 2025, HMMT February 2025, GPQA-Diamond (198 questions); short-1@k up to 40% fewer thinking tokens than majority voting; short-3@k up to 33% less wall time.
- **Strength**: moderate within scope — it selects among parallel samples; it does not show that capping one chain helps.
- **Contradicted by**: F14 (high effort beat low on SWE-bench).

### F21. With thinking skipped, reasoning models match thinking on math at low token budgets, but on code generation (LiveCodeBench) thinking stays better.
- **Source**: Ma, W. et al., "Reasoning Models Can Be Effective Without Thinking", arXiv:2504.09858v1, 2025, https://arxiv.org/abs/2504.09858 — Abstract, § 4.
- **Quote**: "LiveCodeBench is an exception, where Thinking outperforms NoThinking even in the low-budget regime at pass@1."
- **Kind**: controlled experiment.
- **Numbers**: DeepSeek-R1-Distill-Qwen; seven datasets; AMC 2023 at 700 tokens: NoThinking 51.3 vs Thinking 28.9; NoThinking matches Thinking at the largest k with 2.0–5.1 times fewer tokens on non-code tasks.
- **Strength**: moderate within scope; for code it supports keeping thinking.
- **Contradicted by**: none found for the code result.

### F22. Concise "draft" prompting cuts reasoning tokens by about 80% with few-shot examples at a 4-point loss on GSM8K, and loses 25 points without examples.
- **Source**: Xu, S. et al. (Zoom), "Chain of Draft: Thinking Faster by Writing Less", arXiv:2502.18600v2, 2025, https://arxiv.org/abs/2502.18600 — Abstract, Table 1, Table 5, § "Limitations".
- **Quote**: "CoD matches or surpasses CoT in accuracy while using as little as only 7.6% of the tokens, significantly reducing cost and latency across various reasoning tasks."
- **Kind**: controlled experiment.
- **Numbers**: GSM8K few-shot, Claude 3.5 Sonnet: CoT 95.8% / 190.0 tokens / 3.1 s, CoD 91.4% / 39.8 / 1.6 s; GPT-4o: 95.4% vs 91.1%. Zero-shot, Claude 3.5 Sonnet: CoT 90.4% vs CoD 65.5%; GPT-4o 94.8% vs 84.4%. Models under 3B lose more.
- **Strength**: weak for this question — visible chain-of-thought on non-reasoning models, arithmetic and commonsense tasks.
- **Contradicted by**: its own Table 1 and Table 5 against the abstract's "matches or surpasses".

### F23. On current Claude models, prompt instructions to think less do not reliably reduce thinking; Anthropic names the effort level as the calibrated lever.
- **Source**: Anthropic, "Steering thinking", Claude Platform Docs, 2026, https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost — § "Per-message steering", Note under "Steering how often Claude thinks", Warning; also "Prompting Claude Opus 5.5" § "Thinking instructions in chat system prompts".
- **Quote**: "On Claude Haiku 5.5 and Claude Fable 5.2, the discouraging phrase doesn’t reliably reduce thinking. In Anthropic’s testing, it didn’t stop Claude Fable 5.2 from thinking at `medium` effort and above."
- **Kind**: vendor documentation (internal testing, no numbers).
- **Numbers**: none. Related statements: "Lowering the effort level is usually the better first lever, because it is a calibrated control rather than a wording-sensitive instruction"; for Opus 5.5 in a chat product, removing an instruction to think carefully "made replies start sooner, with no clear decline in the quality of the reply"; in a tool loop, "the first request after new user input typically carries most of the reasoning".
- **Strength**: weak — vendor statements without published data, but they concern the exact models in use.
- **Contradicted by**: F24 (a token budget in the prompt does compress reasoning on GPT-4o-mini).

### F24. A token budget written into the prompt compresses reasoning on a non-reasoning model, but a budget set too small raises token use; on Fable 5.2 a large budget shown in the prompt raised cost.
- **Source**: Han, T. et al., "Token-Budget-Aware LLM Reasoning" (TALE), arXiv:2412.18547v6, https://arxiv.org/abs/2412.18547 — Abstract, § 1, § 3; and Anthropic, "Prompting Claude Fable 5.2", § "Review prompts and harnesses designed for earlier models"; "Task budgets", https://platform.claude.com/docs/en/build-with-claude/task-budgets — Warning under "Task budgets are advisory".
- **Quote**: "In Anthropic’s testing on coding tasks at `high` and `xhigh` effort, removing a large budget lowered cost, with equivalent performance." (Fable 5.2 guide)
- **Kind**: controlled experiment (TALE) plus vendor documentation.
- **Numbers**: TALE on GPT-4o-mini: "On average, TALE-EP achieves a 67% reduction in token usage while maintaining accuracy with less than a 3% decrease", with per-dataset drops up to 8 points (MathBench-College 78.0% → 70.0%); a 10-token budget produced 157 output tokens, nearly twice the output at a 50-token budget ("token elasticity"). Anthropic gives no numbers; the task-budget page warns that a budget too small for the work can make the model decline, scope down or stop early.
- **Strength**: weak — TALE uses an old non-reasoning model on math; Anthropic's statement has no data.
- **Contradicted by**: F23 (prompt instructions do not reliably steer thinking on current Claude models); F33 (prompt steering inconsistent on small open models).

### F25. At `xhigh` and `max`, current Claude models start self-review rounds and reviewer subagents; one stop-and-report sentence cut session cost by about a third at unchanged quality.
- **Source**: Anthropic, "Prompting Claude Sonnet 5.5", Claude Platform Docs, 2026, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5 — § "Steer initiative and scope", "Thoroughness at `xhigh` and `max` effort"; "Prompting Claude Fable 5.2" § "Set expectations for subagents".
- **Quote**: "In testing on coding tasks at `max` effort, this stopped the model from launching reviewer subagents and cut session cost by about a third, with no change in quality. It makes self-started review rounds by the main agent less frequent but doesn’t remove them entirely."
- **Kind**: vendor documentation (internal testing).
- **Numbers**: cost about −33% at `max` (Sonnet 5.5); no n. Fable 5.2 guide: "At higher effort levels such as `xhigh` and `max`, Anthropic saw Claude Fable 5.2 use subagents in an agentic coding product to review its own work"; a longer subagent-tool description "roughly halved the number of subagents" at `high`.
- **Strength**: weak — vendor test without n or interval.
- **Contradicted by**: none found.

### F26. Lower effort makes current Claude models stop early or skip checks; the vendor's mitigating prompts halve unfinished sessions but add about 30% output tokens.
- **Source**: Anthropic, "Prompting Claude Fable 5.2", § "Finish the whole task"; "Prompting Claude Sonnet 5.5", § "Verification on coding tasks".
- **Quote**: "In testing, Anthropic replayed recorded sessions from an agentic coding product at `medium`. With a version of this text, about half as many sessions ended with unfinished work that could have been continued."
- **Kind**: vendor documentation (internal replay testing).
- **Numbers**: output tokens rose by about 30 percent with the finishing text (Fable 5.2, `medium`). Sonnet 5.5 at `low` "sometimes reports a change as done without running a check that exercises it"; the verification paragraph makes skipped checks rare "with no measurable change in task quality and only a slightly higher cost per task". Fable 5.2 card (F5): requested work left undone in 6–13% of replayed sessions at `medium` to `xhigh`.
- **Strength**: weak — vendor replay without n or interval.
- **Contradicted by**: none found.

### F27. Splitting a coding task into a reasoning "architect" and a separate "editor" model helped some model pairs on Aider's benchmarks and lost to the strong reasoning model alone in others.
- **Source**: Gauthier, P. (Aider), "Separating code reasoning and editing", 2024, https://aider.chat/2024/09/26/architect.html; "R1+Sonnet set SOTA on aider's polyglot benchmark", 2025, https://aider.chat/2025/01/24/r1-sonnet.html; `polyglot_leaderboard.yml` (entry `2025-06-27-23-53-57--o3-mini-high-diff-arch`).
- **Quote**: "o1 paired with Sonnet didn't produce better results than just using o1 alone." (R1+Sonnet post)
- **Kind**: industrial measurement (practitioner benchmark, single runs).
- **Numbers**: 2024, aider's code editing benchmark (size not stated on the page): o1-preview alone 79.7%, with o1-mini or DeepSeek as editor 85.0%; Claude 3.5 Sonnet alone 77.4%, Sonnet + Sonnet 80.5%; o1-mini alone 61.1%, with DeepSeek editor 71.4%. 2025 polyglot (225 exercises): R1 architect + Sonnet editor 64.0% for $13.29; R1 alone 56.9% for $5.42; Sonnet alone 51.6% for $14.41; o1 (`high`) alone 61.7% for $186.5 (the post notes R1's thinking tokens were not passed to the editor). o3 (`high`) + gpt-4.1 editor 78.2%, $17.55, 121.8 s per case (224 cases) against o3 (`high`) alone 81.3%, $21.23, 197.3 s, and gpt-4.1 alone 52.4%.
- **Strength**: weak — one run per configuration, small exercises; the gain appears where the editor fixes a reasoning model's poor edit formatting.
- **Contradicted by**: F28 (an advisor pairing bought about what more effort buys).

### F28. In Anthropic's measurements, a frontier "advisor" for a coding executor bought about what more effort buys, and delegation to cheaper subagents paid only for routine long-tail work or work larger than one context.
- **Source**: Anthropic, "Optimizing for cost and intelligence", 2026 — § "Combine models", "Advisor strategy: escalate hard decisions", "Orchestrator strategy: delegate bulk work", references 10 and 11.
- **Quote**: "On the coding benchmark, the pairing’s gain is at the edge of run-to-run noise, and it lands about on Claude Opus 5.5’s own effort curve, so the advisor bought about what more effort does."
- **Kind**: industrial measurement.
- **Numbers**: internal agentic-coding benchmark, 370 repository tasks graded by the repositories' tests, one run per configuration: Opus 5.5 at `high` with a Fable 5.1 advisor 90.1% (+1.7 points over the executor alone) for $2.92 per attempt, about 2.1 times the executor alone; consulted about 1.4 times per attempt; Opus 5.5 at `medium` alone 86.6% for $0.84. Claude Haiku 5.5 subagents under Opus 5.5 at `medium` on a coding benchmark: −32% cost per attempt, −4 points pass rate (95% interval 1.3–7.1), "about what a mix of `low` and `medium` without subagents would give at that cost". On DeepSWE (113 tasks) a low-effort Claude Sonnet 5 executor with an advisor scored 23 points above the executor alone. When the work is one dependent chain, "the orchestrator’s model alone at lower effort came out ahead in every case measured on earlier models".
- **Strength**: moderate — vendor measurements with stated method, mostly one or two runs.
- **Contradicted by**: F27 (several architect/editor pairs beat their architect alone); the DeepSWE advisor result in the same source (+23 points for a weak low-effort executor).

### F29. Anthropic's own example of mixing effort levels across phases plans at `medium` and raises effort for the long unattended part; no published measurement backs either allocation.
- **Source**: Anthropic, "Prompting Claude Fable 5.2", § "Calibrate effort"; "Steering thinking", § "Per-message steering".
- **Quote**: "You can also mix levels in one workflow. For example, you might plan and iterate with the model at `medium`, then raise effort for the long, unattended part."
- **Kind**: vendor documentation (suggestion, no data).
- **Numbers**: none. The steering page suggests a harness "can append the encouraging phrase on planning steps and the discouraging phrase on routine confirmations"; a per-message effort change keeps the prompt cache, while a changed top-level effort can invalidate it.
- **Strength**: weak — untested suggestion; the only phase-related measurement found is F9's observation that reasoning peaks early in a trajectory.
- **Contradicted by**: none found; it runs opposite to a design-at-`xhigh`, implement-at-default allocation, which no source measured either.

### F30. OpenAI's reasoning guide reserves `xhigh` for workloads whose evals show a gain worth its latency and cost, and calls effort a tuning knob rather than the main quality lever.
- **Source**: OpenAI, "Reasoning models", OpenAI API docs, 2026, https://developers.openai.com/api/docs/guides/reasoning — § reasoning effort; OpenAI, "Introducing GPT‑5 for developers", 2025, https://openai.com/index/introducing-gpt-5-for-developers/.
- **Quote**: "Only use when your evals show a clear benefit that justifies the extra latency and cost."
- **Kind**: vendor documentation.
- **Numbers**: the guide gives none; it also says to treat effort as "a tuning knob, not the primary way to recover quality". The GPT-5 post reports only `high`-effort scores (SWE-bench Verified 74.9%) and that "relative to o3 at high reasoning effort, GPT‑5 uses 22% fewer output tokens and 45% fewer tool calls"; per-effort results appear in F10.
- **Strength**: weak — guidance without data.
- **Contradicted by**: none found.

### F31. Anthropic offers a "commit to an approach" instruction for models that think extensively, without published numbers.
- **Source**: Anthropic, "Prompting best practices", Claude Platform Docs, 2026, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices — § "Overthinking and excessive thoroughness".
- **Quote**: "When you're deciding how to approach a problem, choose an approach and commit to it. Avoid revisiting decisions unless you encounter new information that directly contradicts your reasoning."
- **Kind**: vendor documentation (sample prompt written for Claude Opus 4.6).
- **Numbers**: none.
- **Strength**: weak — no measurement; F23 reports that wording-based steering is unreliable on current models.
- **Contradicted by**: F23.

### F32. Thinking models overthink simple queries and underthink hard ones; no evaluated model allocates thinking optimally (abstract only).
- **Source**: Aggarwal, P. et al., "OptimalThinkingBench: Evaluating Over and Underthinking in LLMs", arXiv:2508.13141v2, 2025, https://arxiv.org/abs/2508.13141 — Abstract; Su, J.; Healey, J.; Nakov, P.; Cardie, C., "Between Underthinking and Overthinking", arXiv:2505.00127, 2025, https://arxiv.org/abs/2505.00127 — Abstract.
- **Quote**: "Thinking models often overthink for hundreds of tokens on the simplest user queries without improving performance." (OptimalThinkingBench)
- **Kind**: controlled experiment (benchmark of 33 models) — abstract only.
- **Numbers**: 33 thinking and non-thinking models; overthinking set of simple queries in 72 domains; underthinking set of 11 hard reasoning tasks; mitigations "often improve on one sub-benchmark at the expense of the other". Su et al.: models "underthink harder ones, failing to extend their reasoning when it is most needed".
- **Strength**: weak — abstract only.
- **Contradicted by**: none found.

### F33. On small open-weight reasoning models, reasoning can exhaust a 32k output budget on harder code benchmarks; prompt steering reduces this only for some models (abstract only).
- **Source**: Twist, L.; Yannakoudakis, H.; Zhang, J. M., "Reasoning-Trace Overflow in Code Generation: An Empirical Study of Explicit Reasoning Models", arXiv:2611.06095v1, 2026, https://arxiv.org/abs/2611.06095 — Abstract.
- **Quote**: "Finally, prompt steering can substantially reduce overflow for some models but is inconsistent, while budgeted transitions provide more direct control and can improve both performance and token efficiency for overflow-prone models."
- **Kind**: controlled experiment — abstract only.
- **Numbers**: seven models, six code benchmark settings, fixed 32k budget; on several model–benchmark pairs more than half of generations hit the limit while still reasoning; "reasoning remains valuable for stronger models on harder algorithmic and code-understanding tasks".
- **Strength**: weak — abstract only; small open models.
- **Contradicted by**: none found.

## Candidate rules

1. The implementation dispatch of a confirmed brief runs at the model's default effort (`medium` on Claude Opus 5.5, `high` on Claude Fable 5.2), and a higher level for it needs a recorded gain on the project's own fixtures (rests on F1, F3, F4, F6, F8).
2. No dispatch, design or implementation, runs at `max` effort (rests on F4, F5, F8, F9, F13).
3. When the project's tests check the implementation, a run that fails them is re-dispatched once at `high` effort instead of raising the first run's effort, and the report records both runs' effort, test outcome and output tokens (rests on F2; bounded by F6's escalation result).
4. A dispatch prompt asks for one chosen approach with its reason and asks for a comparison of alternatives only for a decision the brief names as architecture-dependent (rests on F7, F31).
5. A dispatch prompt carries no wording that asks the agent to think deeply, to be certain, or to verify exhaustively, and no wording that asks it to think less; thinking is set by the effort parameter alone (rests on F7, F23, F33).
6. A dispatch prompt shows the agent no token budget, token countdown or remaining-token figure (rests on F24).
7. A dispatch at `xhigh` tells the agent to stop and report once its brief or change is written and its checks pass, and its transcript shows no review round or reviewer subagent that the skill did not request (rests on F25).
8. A dispatch prompt that carries an efficiency or stop rule also tells the agent to read the repository's requirement and specification files when the request is ambiguous (rests on F7).
9. An implementation dispatch at `low` or `medium` carries a finish-the-whole-task clause and a clause requiring a real test or build run before a change is reported done, and its transcript shows that test or build output before the report (rests on F26).
10. Each dispatch's report records its model, effort, output tokens, thinking tokens, wall time and longest thinking pause, so that any later effort change is decided on the project's own sweep (rests on F1, F3, F13, F30).
11. A phase moves to a second, cheaper model (an architect/editor or advisor split) only after a recorded comparison on the project's fixtures shows it beats the same model alone at a lower effort (rests on F27, F28).

## Not opened

Tried or downloaded, but not read in this run:
- Dan, S. et al., "SWE-Bench Pro V2: A Cleaner, Harder-to-Game Coding Benchmark", arXiv:2610.24206 — PDF downloaded, not read; the search summary says it reports resolve rates per model and effort.
- Huang, W. et al., "DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks", arXiv:2607.07946 — only § 6.2 read (cost, tokens and time do not correlate strongly with pass rate across agents; effort was not swept); not used as a finding.
- Aggarwal, P.; Welleck, S., "L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning", arXiv:2503.04697 — abstract read; not used, because the method needs training.
- The Opus 5.5 Terminal-Bench 4.0 per-attempt costs by effort ($1.29–$11.24) attributed to Anthropic: not found in the Opus 5.5 system card text (possibly in a figure); they appear here only through F13's relay.
- Anthropic's Claude Fable 5.2 announcement page and OpenAI's GPT-5 system card: not attempted.

Seen only in search results; nothing in this file rests on them:
- GrowthCab, "Claude Effort Level: Which One to Use on Opus 5.5"; ravoid.com, "xhigh vs high vs max"; vanja.io, "Reasoning Effort Explained"; apidog, "Claude Sonnet 5.5 Benchmarks"; codersera, morphllm, vals.ai, computingforgeeks, llm-stats and atomicagent pages on Opus 5.5 and Fable 5.2; Zvi Mowshowitz, "Fable and Mythos 5.2: The System Card"; codex.danielvaughan.com posts on Codex effort tuning.
- arXiv:2504.01943 (OpenCodeReasoning), arXiv:2611.26172 (Budget Internalization), arXiv:2604.01161 (Reasoning Shift), arXiv:2505.05315 (Elastic Reasoning), arXiv:2601.07036 (Mid-Think), arXiv:2504.21370 (ShorterBetter), arXiv:2409.16299 (HyperAgent), arXiv:2503.07832 (RefactorBench).
