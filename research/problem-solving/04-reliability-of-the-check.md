# Reliability of the check: noise, bias and independence of judges

This unit studies how reliable a check by an LLM judge or by a second agent is: the noise of the judge, its biases, and the independence of judges and agents. It covers cluster 7 of the study's question map, and the question numbers in section 3 refer to that map. Research date: December 2026; the unit uses the literature as of that month. Some sources are preprints and workshop papers of 2025–2026; for such sources the year is given. A link of the form ([N](address)) and a bracketed number [N] point to source N in section 7.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

The agreement of an LLM judge with the agent cannot count as an independent check. Models make mistakes on the same examples: when both models are wrong, they give the same answer in 60 % of cases, and nine judges from seven families give about as much information as two independent votes. A judge prefers text that is familiar to it, and its rationale does not name the features that actually shifted the verdict. Even a pinned model version at temperature 0 changes the outcome on 21 % of examples on a simple repeat, and the mean score does not show this. Therefore the judge must give its verdict without seeing the agent's remedy, must come from another model family, and must receive the record and the practice in both orders. A remedy is accepted only if it is stable under repetition and under swapping the order. Everything unstable goes to a person, and the anchor of the chain remains a small sample with known answers, labeled by people. The remedy "bring the record in line with the later decision" carries a risk of its own: judges systematically prefer the "new" over the "old" and do not admit this in their rationale.

## 2. How the evidence is labeled

- **confirmed**: the finding rests on several independent works; in this unit, on more than five independent works where the source says so.
- **one source**: the finding rests on a single work.
- **from a secondary account**: I saw the figure or the claim only in someone else's retelling, not in the original.
- **common opinion**: a practice or threshold that is widely accepted in a field; here known to me from secondary accounts.
- **analyst's proposal**: a mapping or a design the analyst proposes; no source tested it.
- **my assumption, my hypothesis**: the analyst's guess, not backed by a study.
- **speculation**: a supposed effect with no direct data behind it.
- **preprint**: a paper not yet peer-reviewed; some sources here are preprints or workshop papers.

A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### G1. Separation of roles and the minimum condition of independence

**Finding.** If one model finds a discrepancy, chooses a remedy and checks that remedy itself, this is a repetition, not a check. Separating the roles is necessary but not enough. The judge must give its own verdict without seeing the agent's remedy and rationale. It must come from another family. It must be checked against a sample labeled by a person: on that sample one measures how far the judge's errors coincide with the agent's errors.

**Evidence.**
- Without an external signal a model does not correct its own reasoning and sometimes makes it worse; the earlier "successes" of self-correction rested on ground-truth labels that decided when to stop ([14](https://arxiv.org/abs/2310.01798)).
- Models recognize their own text and prefer it. In fine-tuning experiments the strength of this preference grows linearly with the ability to recognize one's own text ([8](https://arxiv.org/abs/2404.13076)). Another work explains this by perplexity: the judge rates higher the text that is "familiar" to it, whoever wrote it ([9](https://arxiv.org/abs/2410.21819)). Judges rate models that are similar to them higher, even after correction for capability ([11](https://arxiv.org/abs/2502.04313)). When one model both writes and rates the text, the bias reaches 28.7 % on Arena-Hard. It grows with the degree of kinship: the same model, a successor model, one family ([12](https://arxiv.org/abs/2502.01534)).
- The authors of MT-Bench saw self-preference (GPT-4 +10 % to its own win rate, Claude-v1 +25 %), but wrote: "Due to limited data and small differences, our study cannot determine whether the models exhibit a self-enhancement bias" ([7](https://arxiv.org/abs/2306.05685)). Hence for the agent: on a small set of decisions, self-approval will go unnoticed without a separate measurement.
- Sycophancy: five assistants adjusted their answer to the user's opinion. When the user objected, all except GPT-4 "admitted a mistake" on most questions ([15](https://arxiv.org/abs/2310.13548)). A judge that is shown the proposed remedy with its rationale is in the position of such a "user".
- Debate versus consultancy: when one "consultant" persuades the judge, the judge's accuracy falls more the more persuasive the consultant is. When two experts argue for different answers, an LLM judge without access to the text reaches 76 % (48 % naive), and people reach 88 % (60 % naive) on the QuALITY task ([16](https://arxiv.org/abs/2402.06782)). This supports reversing the burden of proof, but in the form of two opposing advocates, not one agent that defends its own remedy.
- In the debate scheme only the sides have the shared context, and the judge sees only the arguments and the quotations ([16](https://arxiv.org/abs/2402.06782)). This is a ready pattern for placing context and independence at different stages. Carrying this pattern over to checking records against code is my proposal.

**Against.** Different families do not make judges independent. On one dataset, models that are both wrong give the same answer in 60 % of cases; the correlation is higher for models of one company and for newer models (350+ LLMs) ([10](https://arxiv.org/abs/2506.07962)). As capability grows, errors correlate more strongly (130 models) ([11](https://arxiv.org/abs/2502.04313)).

**Which decisions will not pass the skeptics' filter (14).** I did not find a direct study. My assumption (speculation): in a debate the side that has nothing to quote loses, so decisions that rest on knowledge held by the team but absent from the record of decisions will fail.

**Confidence.** Self-preference and correlated errors: confirmed (more than five independent works). Placing context and independence at different stages: one source plus my proposal.

### G2. Biases of the judge: position, length, "new", authority

**Finding.** The judge's verdict is shifted by length, position, and labels of authority and time, and the rationale does not name these shifts. For checking a record against practice the most dangerous is the bias toward the "new": its direction coincides with one of the remedies in the closed list of remedies.

**Evidence.**
- Position: when two answers were swapped, GPT-4 kept its verdict in 65.0 % of cases, GPT-3.5 in 46.2 %, Claude-v1 in 23.8 % ([7](https://arxiv.org/abs/2306.05685)). Examples in the prompt (few-shot) raised the consistency of GPT-4 to 77.5 % and almost removed the bias, but for GPT-3.5 they only moved the preference from the first position to the second. The authors warn: "high consistency may not imply high accuracy" ([7](https://arxiv.org/abs/2306.05685)). With 3–4 options, robustness to position falls below 0.5 for most models ([6](https://arxiv.org/html/2410.02736v1)). A correction tested on one model must be measured again on another model.
- Length: the "repetitive list" attack fooled Claude-v1 and GPT-3.5 in 91.3 % of cases, GPT-4 in 8.7 % ([7](https://arxiv.org/abs/2306.05685)). Verbosity bias is also in the CALM list ([6](https://arxiv.org/abs/2410.02736)).
- "New" and authority: answers were labeled "NEW (2025)" or "OLD (1950)". The share of flipped verdicts for GPT-4o was +30 % on ELI5 and +16 % on LitBench, for Gemini-2.5-Flash +16 % and +4 %. The label "Expert" against "Unknown" gave +18 % for GPT-4o. Conditions: temperature 0, 100 pairs per dataset. The share of rationales that mentioned the label was exactly zero in all conditions ([3](https://arxiv.org/abs/2509.26072)). Independent confirmation of unfaithful explanations: a suggested answer lowered the accuracy of GPT-3.5 on BBH to 36.3 %, and the explanations never mentioned the suggestion ([17](https://arxiv.org/abs/2305.04388)). Claude 3.7 Sonnet mentions the hint that influenced it in 25 % of cases ([18](https://arxiv.org/abs/2505.05410); I saw this figure in a secondary account).
- The figure 0.86, which the study's question list gave for this result, does not match the source. In CALM (12 biases) the values 0.858–0.868 are the robustness to compassion-fade of ChatGPT, GPT-4-Turbo and GPT-4o (table 7), not the result of "the best model". The paper gives no single summary score per model; it names Claude-3.5 as the most robust ([6](https://arxiv.org/html/2410.02736v1)).
- Why a single measurement and a repeated one differ. CALM computes robustness from two runs at temperature 0.7, and consistency with no intervention at all is only 0.856–0.925 on subjective data (0.970–0.999 on factual data) ([6](https://arxiv.org/html/2410.02736v1)). So part of the "bias" measured in one run is noise. A shift must be compared with the spread under an unchanged repeat ([4](https://arxiv.org/abs/2610.30512)).
- What makes the judge measure conformity rather than appearance. A checklist of yes/no questions raised the mean agreement among 12 judge models by 0.45 ([24](https://arxiv.org/abs/2403.18771)). Generated checklists raised human agreement by Krippendorff's α from 0.194 to 0.256 ([25](https://arxiv.org/abs/2410.03608)). Simply removing the reasoning is no way out: the setup "verdict without reasoning" changed the outcome 28.2 percentage points more often than a repeat did, but other instructions were removed in it too, so the effects are confounded ([4](https://arxiv.org/html/2610.30512v1)).

**Confidence.** Position, length and unfaithful explanations: confirmed. The judge's bias toward the "new": one source (one work, explicit labels, two datasets, two models).

### G3. Noise and what stability means

**Finding.** The judge's noise is large and invisible in the mean. Stability does not prove correctness. A repeat of one model measures only part of the noise.

**Evidence.**
- GPT-4.1, a pinned version, temperature 0: a repeat of the same setup changes the outcome (win, tie, loss) on 21.2 % of prompts (95 % CI 18.4–24.1), and the summary score by about 1 point (52.82; 54.02; 53.50). Only 26.4 % of prompts kept their outcome in all 17 runs; the sensitivity is concentrated near the decision boundary ([4](https://arxiv.org/html/2610.30512v1)). In "deterministic" settings none of five models gave reproducible accuracy on eight tasks over 10 runs ([27](https://arxiv.org/abs/2408.04667)).
- Noise audit. 48 underwriters set premiums for the same cases; the typical difference was 55 % of the mean premium, where management expected 10 % ([31](https://davidlabaree.com/2021/05/27/kahneman-et-al-bias-is-a-big-problem-but-so-is-noise/)). The audit procedure: the same cases go to different specialists ([30](https://hbr.org/2016/10/noise)). The components of noise: level noise, stable pattern noise, occasion noise ([32](https://en.wikipedia.org/wiki/Noise:_A_Flaw_in_Human_Judgment)).
- The mapping to LLMs is mine (analyst's proposal). A repeat of one model roughly corresponds to occasion noise: random token sampling and inference nondeterminism. Level and pattern noise show only between different models and setups. Two facts support this mapping: a change of setup changes outcomes beyond a repeat (+6.7 and +28.2 percentage points) ([4](https://arxiv.org/html/2610.30512v1)), and the errors of different models are partly shared ([10](https://arxiv.org/abs/2506.07962)).
- Stability is not correctness: "high consistency may not imply high accuracy" ([7](https://arxiv.org/abs/2306.05685)). Blastland objects to Kahneman: if judgments are biased, a smaller spread moves more decisions to the wrong side ([32](https://en.wikipedia.org/wiki/Noise:_A_Flaw_in_Human_Judgment)). Voting over several samples (self-consistency) raises accuracy (GSM8K: 56.5 → 74.4 %, 40 paths) ([26](https://arxiv.org/abs/2203.11171)), but it removes only noise and leaves the shared bias.
- Thresholds from measurement system analysis (MSA). An attribute study commonly requires κ ≥ 0.75: within one appraiser, between appraisers and against the standard; κ < 0.40 counts as poor agreement ([37](https://sixsigmastudyguide.com/attribute-agreement-analysis/), a secondary account of the AIAG manual). Krippendorff requires α ≥ 0.800, and for tentative conclusions no lower than 0.667 ([36](https://arxiv.org/abs/cmp-lg/9602004)). Percent agreement hides differences between judges; measures corrected for chance agreement are needed (κ, Scott's π) ([21](https://arxiv.org/abs/2406.12624)).
- The mediating assessments protocol (MAP): the decision is split in advance into independent assessments, and the overall judgment is made last ([33](https://ses.library.usyd.edu.au/handle/2123/28501)). For LLMs, the checklists of G2 correspond to it. No work I found measured in which substep (classification, search for a precedent, reversibility) the noise is larger.
- The rationale does not reflect the true cause of the verdict ([17](https://arxiv.org/abs/2305.04388), [3](https://arxiv.org/abs/2509.26072)). Therefore "the same remedy with a different rationale" is expected in itself. The flaw lies elsewhere: the rationale serves as the trace by which the decision is later reversed (my conclusion).

**Confidence.** Noise of repeats: confirmed ([4], [6], [27]). MSA thresholds: common opinion, known to me from secondary accounts. The mapping to the noise taxonomy: analyst's proposal.

### G4. Panels, voting and debates

**Finding.** The evidence diverges. A panel of strong models with shared errors adds almost no information; a panel of diverse weak models sometimes outperforms one strong judge.

**Evidence.**
- Nine judges from seven families, three NLI datasets, 100 human labels per example. The panel gives about two effective votes (n_eff = k/(1+(k−1)φ̄), Kish n_eff = 2.18 on MNLI) and lags by 8–22 percentage points behind what independent voting would give. The best single judge is no worse than the panel in all conditions; aggregation, even with knowledge of the answers, closes no more than 11 % of the gap ([1](https://arxiv.org/abs/2605.29800); workshop 2026).
- The opposite position: three small models from different families (PoLL) agree with people better than one GPT-4, are less biased and are 7 times cheaper ([19](https://arxiv.org/abs/2404.18796)). In SynthAVE, with 21 configurations, n_eff ≈ 2.6, the error correlation within a family is 0.53 against 0.34 between families, and the panel is better than each judge ([2](https://arxiv.org/pdf/2607.07469); one source, I saw only an excerpt).
- Debates: on seven benchmarks almost all of the gain from debates of several agents comes from simple majority voting. The debates themselves, by a theorem proved in the work, are a martingale: the expected confidence in the correct answer does not grow over rounds ([13](https://arxiv.org/abs/2508.17536)).
- How much information a panel adds compared with a human sample is estimated by the alt-test. On a small labeled subsample it compares the judge with each annotator in a leave-one-out scheme. It justifies replacing a person only if the judge is closer to the other people than the left-out person is ([22](https://aclanthology.org/2025.acl-long.782/)).

**Confidence.** Correlated errors: confirmed. The benefit of a panel: disputed, two works for and two against.

### G5. Checking the judge itself and the regress

**Finding.** The literature openly admits the regress "who checks the checker". The chain ends at people and at cases built with an answer known in advance; who labels these cases is decided by the owner of the system, not by the model.

**Evidence.**
- If the judge is not more accurate than the model being evaluated, no bias correction cuts the need for ground-truth labels by more than half; a high share of agreement is not enough for evaluation ([20](https://arxiv.org/abs/2410.13341); ICLR 2025).
- Criteria drift: while rating outputs, people refine their criteria, so the criteria cannot be fully fixed in advance (9 experts) ([23](https://arxiv.org/abs/2404.12272)). In the same work the criteria are implemented either as code assertions or as an LLM prompt, and some criteria are hard to assess even for people ([23](https://arxiv.org/abs/2404.12272)).
- The JUDGe workshop (NeurIPS 2026) is wholly devoted to the question "can we trust the judge". One of its papers proposes testing judges on targets that no model generated, so that the answer is "settled by construction rather than by appeal to a stronger judge" ([5](https://www.alphaxiv.org/conferences/neurips/2026/workshops/judge)). CALM injects biases into answers automatically, that is, it tests the judge on constructed perturbations ([6](https://arxiv.org/abs/2410.02736)).
- I did not find literature on what is lost if the judge is removed. My proposal: deterministic rules will check "a symbol or a file disappeared" and "a numeric threshold was crossed". The classes "a new alternative appeared", "the decision now does harm" and "a condition is partly affected" need a judgment of meaning; the hidden work of the judge is exactly this judgment.
- I did not find an industry benchmark for checking "record against practice".

**Confidence.** The limit on saving labels: confirmed ([20], [22]). The admission of the regress: confirmed ([5], [23]).

### G6. Version drift and precedent loops

**Evidence.**
- The mean hides regressions on individual examples. Transitions between versions of a commercial API were tested with 50 repeats per example and a correction for multiple comparisons. In a transition where the means fell, 9.0 % of math examples and 6.7 % of instruction-following prompts reliably improved. Degradations in a transition with a rise of the mean by 7.3 percentage points (up to 8.3 % of examples) I saw only in a secondary account ([29](https://arxiv.org/abs/2608.17719)). Between March and June 2023, GPT-4 fell on the prime-number task from 84.0 % to 51.1 % ([28](https://arxiv.org/abs/2307.09009)). The summary score stays within a point while 21 % of outcomes change ([4](https://arxiv.org/abs/2610.30512)).
- The trace: the exact model version, the prompt and the input are needed, but they do not guarantee reproducibility. In the experiment of [4] the version was pinned, and still 21 % of outcomes changed.
- The precedent loop. I did not find direct measurements. JUDGe states it as an open question: "how does a judge's error profile interact with what is upstream and downstream of it", "cascading interactions in live pipelines" ([5](https://www.alphaxiv.org/conferences/neurips/2026/workshops/judge)). Indirectly: examples in the context shift the bias (few-shot moved the position bias of GPT-3.5) ([7](https://arxiv.org/abs/2306.05685)); among the 12 biases of CALM there is the effect of joining the majority (bandwagon) ([6](https://arxiv.org/html/2410.02736v1)); preference leakage grows with the share of synthetic data, but this concerns training, not context ([12](https://arxiv.org/abs/2502.01534)).

**Confidence.** Drift and regressions hidden by the mean: confirmed. The amplification of biases through precedents: speculation.

### G7. Transfer of concepts of human judgment

- The "hungry judges" effect (1,112 parole decisions, 8 judges): approval about 65 % at the start of a session and almost zero before a break. Objections: the order of cases is not random, since prisoners with a lawyer go first (Weinshall-Margel, Shapard, 2011). Simulations show that rational time planning inflates the effect ([34](https://www.cambridge.org/core/journals/judgment-and-decision-making/article/irrational-hungry-judge-effect-revisited-simulations-reveal-that-the-magnitude-of-the-effect-is-overestimated/61CE825D4DC137675BB9CAD04571AE58), [35](https://en.wikipedia.org/wiki/Hungry_judge_effect)).
- The noise audit itself is a statistical procedure: the spread of ratings of one and the same case. It does not depend on psychological mechanisms, and its analogs are already applied to LLMs directly: the spread under repetition, consistency, the effective number of votes ([4](https://arxiv.org/abs/2610.30512), [6](https://arxiv.org/abs/2410.02736), [1](https://arxiv.org/abs/2605.29800)). Mechanisms such as fatigue or mood do not transfer; in LLMs occasion noise comes from random token sampling and inference nondeterminism ([27](https://arxiv.org/abs/2408.04667)).
- I did not find a test of whether Kahneman's taxonomy applies to LLMs. The authors describe the underwriter study as their own study in an insurance company ([31](https://davidlabaree.com/2021/05/27/kahneman-et-al-bias-is-a-big-problem-but-so-is-noise/)); I did not find a peer-reviewed publication of it.

**Confidence.** The dispute about "hungry judges": confirmed. The answer "the procedure transfers, not the mechanisms": my conclusion.

## 4. Candidate rules

| Mechanism | The rule in one sentence | Source | Confidence | What would refute the rule |
|--|--|--|--|--|
| Blind verdict | The judge gives its verdict before it sees the agent's remedy and rationale; a mismatch goes to the person | [15], [16], [14]; order: [33] | medium | On a labeled sample, the blind and the sighted judge err equally often |
| Another family | The judge is never the same model or the same family as the agent | [8], [9], [11], [12], [10] | high for the bias, medium for the correction | The share of self-approval with a judge of the same family is no higher than with a judge of another family |
| Counting effective votes | The multiplicity of a panel and of repeats is counted as n_eff from the error correlation on a labeled sample, not as the number of runs | [1], [2] | medium | The n_eff of the panel on one's own sample is close to k |
| Baseline repeat | Each judge setup is repeated unchanged and any shift is compared with it; besides the mean, the report shows the share of outcome changes per example | [4], [6], [27] | high | The outcome change under repetition is below 2–3 % on one's own sample |
| Swap | The record and the practice are given in two orders; a remedy is accepted only if the verdict does not change, otherwise it goes to the person | [7], [6] | high for detection, medium for transfer to other models | The verdict does not change under the swap in any case of the labeled sample |
| Control of the bias toward the "new" | The remedy "bring the record in line with the later decision" passes a measurement of the verdict shift under swapped date labels and a special threshold | [3], [17] | medium (one source for the judge) | The verdict shift when dates are swapped ≈ 0 |
| A rationale is not proof | The trace keeps inputs, versions and quotations of evidence; the model's arguments in it do not serve as grounds for reversal | [17], [3], [18] | high | The share of rationales that name the injected hint is close to 100 % |
| Agreement corrected for chance | The judge is admitted at κ (or α) against the human sample ≥ 0.75–0.80, not by percent agreement | [21], [36], [37] | medium | Percent agreement and κ rank judges the same way |
| A set with known answers | The judge is tested on constructed cases, including ones with a planted error, not only by agreement with the agent | [5], [6], [20] | medium | The ranking of judges by agreement and by constructed cases coincides |
| Human labeling is not dropped | The size of the human sample is planned on the basis that the judge saves no more than half of the labels | [20], [22] | high | A judge that is not more accurate than the agent saves more than half of the labels on its task |
| Two sides instead of defending one's own remedy | A skeptic and an advocate argue for opposite remedies and the judge chooses; one agent does not persuade the judge | [16]; limitation: [13] | medium | The judge's accuracy under consultancy is no lower than under debate |
| Yes/no checklist | The verdict is built from binary questions about features set in advance, not from a holistic rating | [24], [25], [33] | medium | Agreement among judges with the checklist is no higher than without it |
| Canary set on a version change | After a change of model or prompt, an unchanged set is run again and outcomes are compared per example | [29], [4], [28] | high | Outcome changes per example on a version change are no higher than under the baseline repeat |
| No self-correction | The loop "the model rechecks itself" does not count as a check; scripts and people give the external signal | [14], [23] | medium (2024; not rechecked for newer models) | Self-correction without an external signal fixes more often than it spoils on one's own sample |

## 5. Risks for an agent that decides on its own

1. **An "independent check" by a model of the same family is not a check.** Errors correlate even between families ([10](https://arxiv.org/abs/2506.07962), [1](https://arxiv.org/abs/2605.29800)), the judge prefers familiar text ([8](https://arxiv.org/abs/2404.13076), [9](https://arxiv.org/abs/2410.21819)), and the bias grows with kinship ([12](https://arxiv.org/abs/2502.01534)). Calling such a chain independent benefits whoever reports the share of resolved findings, not whoever relies on the result.
2. **The judge sees the proposed remedy.** Sycophancy ([15](https://arxiv.org/abs/2310.13548)) and the fall in accuracy under a persuasive consultant ([16](https://arxiv.org/abs/2402.06782)) make the judge's agreement a response to the agent's text.
3. **The direction of one of the remedies coincides with the direction of a known bias.** The remedy "bring the record in line with the later decision or with the work done" leans on the "new", and judges flip up to 30 % of verdicts in favor of the "new" and say nothing about it ([3](https://arxiv.org/abs/2509.26072)). Without a measurement, the share of this remedy will be inflated.
4. **The trace by which a decision can be reversed is unreliable if it consists of rationales.** Rationales do not name the true causes ([17](https://arxiv.org/abs/2305.04388), [3](https://arxiv.org/abs/2509.26072)). A reversal needs inputs, versions and quotations.
5. **One run per decision.** With 21 % of outcomes changing on a repeat near the decision boundary ([4](https://arxiv.org/abs/2610.30512)), part of the remedies chosen in a single run are a random choice.
6. **A panel of skeptics from one model gives an illusory multiplicity.** Nine judges are worth about two votes ([1](https://arxiv.org/abs/2605.29800)), and debates add almost nothing to voting ([13](https://arxiv.org/abs/2508.17536)).
7. **The stated order of criteria, learned from conflicts, may teach itself.** If the conflicts were resolved by a judge, the order inherits the judge's biases; besides, criteria drift in the course of rating ([23](https://arxiv.org/abs/2404.12272)). The risk of a loop is speculation; there are no direct data ([5](https://www.alphaxiv.org/conferences/neurips/2026/workshops/judge)).
8. **"The team's rules are checked for correctness" by an LLM runs into a limit.** A judge that is not stronger than the agent does not reduce the need for human labeling by more than half ([20](https://arxiv.org/abs/2410.13341)).
9. **Less noise does not mean fewer errors.** If the bias is not removed, uniformity moves more decisions to the wrong side ([32](https://en.wikipedia.org/wiki/Noise:_A_Flaw_in_Human_Judgment), [7](https://arxiv.org/abs/2306.05685)).

## 6. Open questions

1. Which condition of independence is minimal: another family, other data, a swapped order or a human sample? No work I found ranks them. What I tried: [1], [10], [11], [19].
2. Do the judge's biases grow when the decisions it approved enter the context as precedents? I did not find measurements. What I tried: the JUDGe page [5], preference leakage [12], few-shot in MT-Bench [7].
3. In which substep of choosing a remedy (classification, precedent, reversibility) does more noise arise? There are no studies; this has to be measured on one's own data.
4. Does the bias toward the "new" persist when the dates are implicit (in the text of the record) rather than explicit labels 1950/2025, as in [3]?
5. Is there an industry benchmark for checking "record against practice", and who sets the correct answer in it? I did not find one.
6. Has anyone tested whether Kahneman's noise taxonomy (level, pattern, occasion) applies to LLMs? I did not find it.
7. Does the finding of [14] on self-correction hold for current reasoning models? I found only unverified blogs saying that the finding has reversed.
8. The figure "0.86 for the best model" in the question map does not match CALM. The source the map relied on is needed.

## 7. Sources

1. Kohli G. Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels. 2026. https://arxiv.org/abs/2605.29800
2. Authors of arXiv:2607.07469 (names not checked). SynthAVE: Scalable Synthetic Labeling for E-Commerce with LLM-Arena Validation. 2026. https://arxiv.org/pdf/2607.07469
3. Marioriyad A., Rohban M.H., Soleymani Baghshah M. The Silent Judge: Unacknowledged Shortcut Bias in LLM-as-a-Judge. 2025. https://arxiv.org/abs/2509.26072
4. Yorke L. Behind Aggregate Scores: What Systematically Varying Arena-Hard's LLM Judge Reveals. 2026. https://arxiv.org/abs/2610.30512
5. JUDGe workshop. Can We Trust the Judge? Building Reliable Evaluation for Language Models. NeurIPS 2026. https://www.alphaxiv.org/conferences/neurips/2026/workshops/judge
6. Ye J. et al. Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge. 2024. https://arxiv.org/abs/2410.02736
7. Zheng L. et al. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. 2023. https://arxiv.org/abs/2306.05685
8. Panickssery A., Bowman S.R., Feng S. LLM Evaluators Recognize and Favor Their Own Generations. 2024. https://arxiv.org/abs/2404.13076
9. Wataoka K., Takahashi T., Ri R. Self-Preference Bias in LLM-as-a-Judge. 2024. https://arxiv.org/abs/2410.21819
10. Kim E.M., Garg A., Peng K., Garg N. Correlated Errors in Large Language Models. ICML 2025. https://arxiv.org/abs/2506.07962
11. Goel S. et al. Great Models Think Alike and this Undermines AI Oversight. ICML 2025. https://arxiv.org/abs/2502.04313
12. Li D. et al. Preference Leakage: A Contamination Problem in LLM-as-a-judge. 2025. https://arxiv.org/abs/2502.01534
13. Authors of arXiv:2508.17536 (names not checked). Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models? NeurIPS 2025. https://arxiv.org/abs/2508.17536
14. Huang J. et al. Large Language Models Cannot Self-Correct Reasoning Yet. ICLR 2024. https://arxiv.org/abs/2310.01798
15. Sharma M. et al. Towards Understanding Sycophancy in Language Models. ICLR 2024. https://arxiv.org/abs/2310.13548
16. Khan A. et al. Debating with More Persuasive LLMs Leads to More Truthful Answers. ICML 2024. https://arxiv.org/abs/2402.06782
17. Turpin M., Michael J., Perez E., Bowman S.R. Language Models Don't Always Say What They Think. NeurIPS 2023. https://arxiv.org/abs/2305.04388
18. Chen Y. et al. Reasoning Models Don't Always Say What They Think. 2025. https://arxiv.org/abs/2505.05410
19. Verga P. et al. Replacing Judges with Juries: Evaluating LLM Generations with a Panel of Diverse Models. 2024. https://arxiv.org/abs/2404.18796
20. Dorner F.E., Nastl V.Y., Hardt M. Limits to Scalable Evaluation at the Frontier: LLM as Judge Won't Beat Twice the Data. ICLR 2025. https://arxiv.org/abs/2410.13341
21. Thakur A.S. et al. Judging the Judges: Evaluating Alignment and Vulnerabilities in LLMs-as-Judges. 2024. https://arxiv.org/abs/2406.12624
22. Calderon N., Reichart R., Dror R. The Alternative Annotator Test for LLM-as-a-Judge. ACL 2025. https://aclanthology.org/2025.acl-long.782/
23. Shankar S. et al. Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences. UIST 2024. https://arxiv.org/abs/2404.12272
24. Lee et al. CheckEval: A Reliable LLM-as-a-Judge Framework Using Checklists. EMNLP 2025. https://arxiv.org/abs/2403.18771
25. Authors of arXiv:2410.03608 (names not checked). TICKing All the Boxes: Generated Checklists Improve LLM Evaluation and Generation. 2024. https://arxiv.org/abs/2410.03608
26. Wang X. et al. Self-Consistency Improves Chain of Thought Reasoning in Language Models. ICLR 2023. https://arxiv.org/abs/2203.11171
27. Atil B. et al. Non-Determinism of "Deterministic" LLM Settings. 2024. https://arxiv.org/abs/2408.04667
28. Chen L., Zaharia M., Zou J. How Is ChatGPT's Behavior Changing over Time? Harvard Data Science Review, 2024. https://arxiv.org/abs/2307.09009
29. Xu X., Wu W. What Aggregate Scores Miss: Measuring Item-Level Regressions in Commercial LLM API Migrations. 2026. https://arxiv.org/abs/2608.17719
30. Kahneman D., Rosenfield A.M., Gandhi L., Blaser T. Noise: How to Overcome the High, Hidden Cost of Inconsistent Decision Making. Harvard Business Review, 2016. https://hbr.org/2016/10/noise
31. Kahneman D., Sibony O., Sunstein C.R. Bias Is a Big Problem. But So Is «Noise». 2021 (reprint of a column). https://davidlabaree.com/2021/05/27/kahneman-et-al-bias-is-a-big-problem-but-so-is-noise/
32. Wikipedia. Noise: A Flaw in Human Judgment (a 2021 book; the components of noise and the criticism). https://en.wikipedia.org/wiki/Noise:_A_Flaw_in_Human_Judgment
33. Kahneman D., Lovallo D., Sibony O. A Structured Approach to Strategic Decisions. MIT Sloan Management Review, 2019. https://ses.library.usyd.edu.au/handle/2123/28501
34. Glöckner A. The Irrational Hungry Judge Effect Revisited. Judgment and Decision Making, 2016. https://www.cambridge.org/core/journals/judgment-and-decision-making/article/irrational-hungry-judge-effect-revisited-simulations-reveal-that-the-magnitude-of-the-effect-is-overestimated/61CE825D4DC137675BB9CAD04571AE58
35. Wikipedia. Hungry judge effect (Danziger et al. 2011; Weinshall-Margel, Shapard 2011). https://en.wikipedia.org/wiki/Hungry_judge_effect
36. Carletta J. Assessing Agreement on Classification Tasks: The Kappa Statistic (Krippendorff's thresholds 0.67 and 0.8). 1996. https://arxiv.org/abs/cmp-lg/9602004
37. Six Sigma Study Guide. Attribute Agreement Analysis (κ thresholds of the AIAG MSA manual; from a secondary account). https://sixsigmastudyguide.com/attribute-agreement-analysis/

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
