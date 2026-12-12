# Premature rejection, diagnosis and repair of ideas

Cluster report for the question map *Evidence-backed methods for generating ideas, inventing, and exercising curiosity and creativity* (cluster 13, 10 questions). Date of research: 2026-12-12.

**Labels.** [People] marks a test on human participants; [LM] marks a test on language models. [secondary] marks a claim seen only in a citing source or in a search-engine extract of the abstract, because the primary text could not be opened; treat it as lower confidence. "No test found" means this pass searched for a controlled test and did not find one.

## 1. Consolidated finding

The evidence supports the operator's observation only in part, and it points to a different failure than "rejection at the first flaw".

- **People do lose original ideas at the selection step, but the tested cause is a preference for the feasible and familiar, not rejection of a fixable flaw.** In the best-documented experiments, students picked ideas no more original than the average of their own pool. When choosing from a fixed set under a "pick the best" instruction, they picked ideas *less* original than the set's average (1.96 against 2.18 on a 5-point scale). No study found counts how often a novel idea is dropped for a flaw that could have been repaired.
- **Three human interventions have controlled tests, all on students and toy tasks:**
  - an explicit instruction to select for creativity, which raises the originality of what is chosen but lowers its rated effectiveness and the chooser's satisfaction;
  - revision against a *compensating* standard: feasibility standards for original ideas, originality standards for feasible ones;
  - setting, before feedback arrives, the result that would trigger a change of course, which cut reinvestment in a failing course from $5.1M to $3.9M of $10M.

  This stop rule is the only tested rule for when to stop repairing.
- **People quit ideation too early.** People predict that their creativity will decline over a session while it actually rises (eight studies), and exploring one category in depth raises the originality of ideas in that category. But across the same group's own studies, switching categories correlates more strongly with originality (r = .34) than persisting within one (r = .12).
- **For language models the premise is partly reversed.**
  - LLM reviewers are *lenient*, not harsh: on 1,441 conference papers an LLM rated 1.16 points higher than humans on average, and most of all for weak papers.
  - What models do abandon prematurely is a *correct* answer when asked to critique it or when challenged. In one test GPT-3.5 changed a correct answer to a wrong one in 39.8% of CommonSenseQA cases after self-correction. Ten models flipped 46% of their answers when asked "Are you sure?".
  - Premature termination accounts for 6.2% of failure annotations in 1,642 multi-agent traces.
- **Refinement beats fresh sampling only under three conditions:**
  - the feedback comes from outside the model's own judgement (tests, execution, a verifier, a stronger model, a person);
  - the starting candidate is close to right;
  - the final answer is chosen across the whole chain of revisions rather than taken from the last step.

  Without these conditions, resampling at equal compute matches or beats refinement, and refinement can pull ideas toward the typical. An agent that refined product ideas twice produced a set with diversity 0.575, against 0.679 for zero-shot GPT-4o and 0.773 for humans.
- **No study tests the full diagnose-before-reject step**: state the cause, make the smallest change, test it once, keep the rejected idea with its reason. Each of its parts has some support: explaining the failure before repairing it, keeping verbal reflections in memory, the quality of the feedback, a stop rule set in advance, and an archive of candidates.

## 2. Q1. How often evaluators drop novel ideas, and what makes them revise rather than drop

**How often: no direct count found.** No study found measures how often a novel idea is rejected for a flaw that could have been fixed. The studies below measure a related thing, a preference for feasible or unoriginal ideas when people select.

- **Selection fails to pick originality** [People]. Rietzschel, Nijstad & Stroebe (2010), *British Journal of Psychology* 101:47–68.
  - *Study 1:* 55 undergraduates generated ideas for 15 minutes and then chose their best one, in a 3 × 2 design (inclusion, exclusion or direct pre-selection × explicit "original and feasible" criteria or none). A rater blind to condition scored originality and feasibility on 5-point scales (ICC .74 and .67). In none of the six conditions was the selected idea significantly more original or more feasible than the average idea generated. Exclusion instructions produced larger consideration sets (10.00 vs 5.85 ideas) but did not improve the idea selected.
  - *Study 2:* 85 undergraduates chose four ideas from a fixed set of 50. Told to pick the "most creative" ideas, they selected ideas of originality 2.78, against 1.96 for those told to pick "the best" (F(1,81) = 41.31, η² = .34). The set's mean was 2.18, so the "best" instruction selected *below* the set average (t(43) = −3.46, p = .001). The creativity instruction lowered the rated effectiveness of the chosen ideas (2.39 vs 3.01, η² = .19) and the choosers' satisfaction (3.76 vs 4.27). It lowered feasibility only when participants rated the ideas before choosing (2.73 vs 3.13).
  - *Bounds:* student samples, one campus-improvement topic, ratings rather than implementation.
- **Uncertainty biases evaluators against creativity** [People]. Mueller, Melwani & Goncalo (2012), *Psychological Science* 23:13–17.
  - *Experiment 1:* N = 73. Telling participants that extra pay would be decided by lottery produced an implicit bias against creativity relative to practicality (IAT D = 0.15 vs −0.23 at baseline, F(1,70) = 13.13, p = .001, 11% of variance). Explicit attitudes did not differ.
  - *Experiment 2:* N = 140. Participants first wrote an essay arguing either that "for every problem there is only one correct solution" or that there is more than one. The one-solution group rated a pretested creative product idea as less creative (5.06 vs 5.76 on 7 points, F(1,137) = 15.48), partly through the implicit bias (indirect effect 95% CI [−.24, −.02]).
  - The authors tested no remedy and call for one. *Bounds:* a single idea, student samples.
- **Evaluators prefer easy, short-term, norm-consistent ideas** [People]. Blair & Mumford (2007), *Journal of Creative Behavior* 41:197–222. 210 undergraduates generated proposals for a foundation, and 165 others chose between 72 pairs of them. The evaluators preferred ideas that were easy to understand, gave short-term benefit to many and fit prevailing social norms, and they passed over risky, time-consuming and original ideas. Original and risky ideas fared better when the evaluation criteria were not stringent and time pressure was high.
- **Active analysis reduces the underestimation of originality** [People, secondary]. Licuanan, Dailey & Mumford (2007), *Journal of Creative Behavior* 41:1–27. 181 undergraduates rated marketing campaigns from six teams whose originality varied. Manipulations that made them actively analyse the products' originality and the teams' interaction processes reduced their errors in evaluating highly original ideas. The effect sizes were not seen.

**Interventions that make an evaluator *revise* rather than drop: no test found.** The tested interventions change which idea is chosen (an explicit creativity criterion, active analysis) or how an idea is revised once revision is required (Q2). None compares revising with dropping as the evaluator's own choice. [LM]: no test of these selection interventions on models was found in this pass.

## 3. Q2. Evaluation as a generative step

- **Compensatory revision standards** [People]. Lonergan, Scott & Mumford (2004), *Creativity Research Journal* 16:231–246.
  - *Design:* undergraduates (148 according to one citing source [secondary]) appraised advertising-campaign ideas of varying quality and originality, revised them and wrote an implementation plan. The design crossed task structure, appraisal standards (innovative vs operative) and revision standards (innovative vs operative).
  - *Result:* plans were better when innovative standards were applied to high-quality ideas and operative standards to highly original ideas, as Blair & Mumford (2007, p. 199) describe the result.
  - This answers the question's contrast directly: *raising the feasibility of an original idea* and *raising the originality of a feasible idea* both helped. The gain came from compensating for the idea's weaker dimension.
  - Effect sizes were not seen. *Bounds:* one advertising task, students, ratings by judges.
- **Forecasting consequences** [People, secondary]. Byrne, Shipman & Mumford (2010), *Creativity Research Journal* 22:119–138.
  - *Design:* about 141 undergraduates acted as managers writing an advertising campaign. While they worked, "e-mails" asked them to forecast the outcomes of their plans.
  - *Result:* the extensiveness of their forecasts correlated r = .40 with judges' ratings of the plans' quality, originality and elegance.
  - Every participant was prompted to forecast and the extent of forecasting was measured, so this is an association within an experiment, not a test of forecasting against no forecasting.
  - A companion study on plans for leading a school (Shipman, Byrne & Mumford 2010) linked longer forecast time frames to better plans.
- **The underlying model** [description, no test]. Mumford, Lonergan & Scott (2002) describe idea evaluation as three steps: forecast an idea's outcomes in context, appraise them against standards, then implement, drop or revise the idea (as summarised by Blair & Mumford 2007).
- [LM]: no test of compensatory standards or of forecasting before judging was found on models.

## 4. Q3. Abandoning a line of ideas too early

- **The creative cliff illusion** [People]. Lucas & Nordgren (2020), *PNAS* 117:19830–19836, eight studies.
  - *Pooled result:* creativity rose across an ideation session (linear F(1,928) = 50.14, η² = .05), while people predicted that it would decline (quadratic F(1,928) = 121.28, η² = .12).
  - *Study 7 (preregistered):* telling participants about the illusion, with Study 1's results, removed the gap between predicted and actual creativity. The interaction was F(4,288) = 11.01 in the control group and F(4,280) = 0.61 (p = .656) in the intervention group. Of 300 adults recruited online, 144 were analysed after attention and quality exclusions. The study did not report whether the intervention changed how long people persisted.
  - *Study 8:* 91 alumni of an improv school in a caption contest with prizes. Each scale point of agreement with "people generate their best ideas first" went with 1.05 fewer minutes on the task, 12% fewer ideas and 18% fewer highly creative ideas. The path from belief to persistence was only marginal (β = −.19, p = .075), and the belief was measured, not manipulated.
  - An earlier paper (Lucas & Nordgren 2015, *JPSP*, seven studies) found that people, professional comedians among them, underestimate how much persistence adds on creative tasks [secondary].
- **Staying with one category versus switching** [People]. Nijstad, De Dreu, Rietzschel & Baas (2010), *European Review of Social Psychology* 21:34–77.
  - *Meta-analysis:* it pools 20 of the authors' own studies (N = 2,118), not an exhaustive search. Flexibility, the number of categories used, correlated r = .34 with average originality (k = 10, N = 1,439, 95% CI .07–.56). Within-category fluency, the persistence index, correlated r = .12 (CI .06–.19). Originality correlated −.42 with feasibility.
  - *Narrow topic (Rietzschel 2005):* 102 undergraduates ideated for 20 minutes. Those given a narrow topic (improving lectures) produced more original ideas than those given the broad one (2.33 vs 2.18). Fluency correlated with originality in the narrow condition (r = .28) but not in the broad one (r = −.06).
  - *Priming (Rietzschel, Nijstad & Stroebe 2007, Study 1):* 75 undergraduates. Priming one sub-topic (nutrition or sports) raised both the share of ideas in that category and their originality. The share of ideas in the category correlated with their originality (r = .36 and r = .61).
- **Which test shows that staying beats switching:** none directly. The tests show that induced persistence beats an unconstrained control *within the persisted category*. No study found pits an instruction to persist against an instruction to switch, and across studies switching is the stronger correlate of originality.
- [LM]: no test of a serial-order effect, or of persistence within one model's chain, was found. A related volume result comes from Terwiesch et al. (2026, product ideas, GPT-4o). Raising the number of ideas from 100 to 1,000 lowered the mean nearest-neighbour distance to 200 human ideas from 0.546 to 0.478, with no plateau. The distance to the worst-covered human idea fell only from 0.762 to 0.711.

## 5. Q4. Repairing a conjecture after a counterexample

- **Lakatos's moves.** Lakatos distinguishes a *local* counterexample, which refutes one step of a proof, from a *global* one, which refutes the conjecture. For a counterexample that is local but not global, his heuristic rule is to replace the refuted lemma with an unfalsified one. Komatsu built a classroom framework on these rules (Komatsu 2010, 2012, 2016).
- **Tests of teaching it** [People]: design research and case studies only.
  - Komatsu & Jones (2018, *International Journal of Science and Mathematics Education*) derived three task-design principles for "heuristic refutation", revising conjectures or proofs in response to counterexamples. They tested them in task-based interviews with one secondary-school triad and one undergraduate pair.
  - A later classroom paper by Komatsu, Jones and colleagues frames its own project as a response to the lack of intervention studies on students' handling of counterexamples [secondary].
  - **No test found** with a comparison group, either of lemma incorporation against monster-barring or surrender, or of progressive against degenerating problem shifts as a decision rule.
- **Responses to anomalous data** [review]. Chinn & Brewer (1993, *Review of Educational Research* 63:1–49) list seven responses to anomalous data: ignoring, rejecting, excluding, holding in abeyance, reinterpreting, making a peripheral change to the theory, and changing the theory. They describe the six other than theory change as discounting the data to protect the theory [secondary]. In this taxonomy, a peripheral change is the counterpart of lemma incorporation. The paper is a framework, not a test.
- [LM]: no test found.

## 6. Q5. Fatal versus repairable flaws, and when to stop repairing

- **A tested diagnostic rule for fatal versus repairable flaws: no test found.** This pass found no controlled test of a rule that places the fault in the idea's core mechanism, in one replaceable assumption, or in the test itself.
- **Failure-mode analysis in design review:** not searched separately in this pass; no test found.
- **TRIZ.** TRIZ treats a drawback as a contradiction to resolve, but that step has been tested only inside whole-method packages. In a classroom test-versus-control study, training in the TRIZ contradiction matrix raised the novelty and variety of engineering students' ideas, with a reported slight drop in quality (Vargas Hernandez, Schmidt & Okudan 2013, *Journal of Mechanical Design*) [secondary]. No test isolates the step of restating a drawback as a contradiction.
- **A tested stop rule: minimum targets set in advance** [People]. Simonson & Staw (1992), *Journal of Applied Psychology* 77:419–426.
  - *Design:* 193 business students in a 1 × 7 design. After their first product choice had failed, they allocated a further $10M between the two products.
  - *Goal setting:* participants had written down, right after their first decision, the sales and profit levels below which they would consider it a mistake. They allocated $3.9M to the failing choice, against $5.1M at baseline (p < .01).
  - *Other conditions:* reducing the threat to self-image gave $4.3M (p < .05), and accountability for the decision process gave $4.0M (p < .05). Listing the pros and cons of each option had no effect ($5.1M). Accountability for the outcome gave the highest allocation ($5.8M), which was not significantly above baseline.
  - *Replication:* the accountability effects failed to replicate in two experiments (Schulz-Hardt et al. 2021, per the FORRT replication atlas). No replication of the goal-setting effect was found.
  - *Bounds:* one business case, students, money allocation as the outcome. The rule was tested against *over*-commitment; no test was found of whether it also prevents premature abandonment.
- **Escalation of commitment, the opposite error** [People, secondary]. Sleesman et al. (2012, *Academy of Management Journal*) meta-analysed 166 samples on the determinants of persisting with a failing course of action. Personal responsibility for the first decision is the most studied of them.
- **Where agents' faults lie** [LM, observational]. Zhao et al. (2026, arXiv 2607.09510) labelled 1,794 trajectories of coding agents on Terminal-Bench, from three scaffolds and seven models. About 58% of the errors that decided a failure were epistemic, that is, misuse of available information, led by false premises (30.7%). About 33% were competence errors and about 9% environment blockers. This locates faults, but it is a labelling of failures, not a tested rule.

## 7. Q6. Checking the test before the idea

- **What working scientists do** [People, observational].
  - *One laboratory:* in Dunbar's in vivo study of four meetings of one laboratory, presenters reported 22 expected, 18 unexpected and 30 exploratory findings. Twelve of the 18 unexpected findings led to new hypotheses: 4 of the 8 that fitted expectations in kind, and 8 of the 10 that did not. The group discussed unexpected findings far more than expected ones (176 interactions against 23). Scientists ignored an unexpected finding mainly when it came early in a project and bore on an auxiliary, not a core, hypothesis.
  - *Across laboratories* [secondary]: over half of 417 findings were unexpected (223). Scientists offered methodological explanations for 196 of these and theoretical ones for 27, and a series of unexpected results was more likely to lead to model revision (Dunbar 1999; Fugelsang et al. 2004). 154 of the 223 were followed up.
  - The order — blame the method first, revise the theory once the result repeats — is observed, not tested.
- **What agents do** [LM, observational]. In Zhao et al. (2026), 39% of the steps taken after an agent had stopped trying to correct the decisive error were repeated repairs of a misdiagnosed problem. Successful runs responded to error signals before the outcome was decided in 92% of cases, against 37% for failed runs.
- **Whether checking the test first saves good ideas or shelters bad ones: no test found.** No study found compares the two orders, method first or idea first, for the good ideas saved and the bad ones kept.

## 8. Q7. Critique formats that lead to an improved idea rather than a rejected one

- **Permission to debate and criticise** [People]. Nemeth, Personnaz, Personnaz & Goncalo (2004), *European Journal of Social Psychology* 34:365–374.
  - *Design:* 52 groups of five in the US and 39 in France spent 20 minutes on reducing traffic congestion. They received minimal instructions, brainstorming rules including "do not criticise", or debate rules ("you SHOULD debate and even criticise each other's ideas").
  - *US results:* debate groups produced more ideas than minimal ones (F(1,33) = 5.23, p < .03) but did not differ from brainstorming groups (F(1,32) = 0.28). Total production, including ideas written after the discussion, was marginally higher under debate than under brainstorming (p < .09).
  - *Bounds:* only the number of ideas was measured, not their repair or quality.
- **Devil's advocacy and dialectical inquiry** [People, secondary]. Schwenk's (1990) meta-analysis found devil's advocacy better than the expert approach, and similar to dialectical inquiry in decision quality. Both techniques aim at a better decision, not at a repaired idea.
- **Constructive controversy** [People, secondary]. The developers' meta-analyses (Johnson & Johnson) report advantages over concurrence-seeking, debate and individual work, mostly on learning outcomes. The published figures differ between versions (2007, 2009, 2014), and no creativity or idea-repair outcome was seen.
- **Pre-mortem** [People].
  - *Veinott, Klein & Wiggins (2010):* 178 students in small groups reviewed a hypothetical pandemic plan under one of five conditions. The pre-mortem cut their confidence in the plan by 25 points on average, against 14 for a pro/con list. Plan quality and plan revision were not measured, according to a review article [secondary].
  - *Gallop & Bischoff (2016):* among 101 programme managers and engineers, pre-mortem teams found more risks that blinded experts rated creative and plausible than conventional brainstorming teams did [secondary].
  - *Mitchell, Russo & Pennington (1989):* imagining the outcome as having already happened raised the number of reasons generated by about 30% [secondary].
  - **No test found** of a pre-mortem used to *repair* a plan.
- **Critique that must name a fix, "plussing", "yes, and": no controlled test found** on people for repair or idea quality.
- [LM]: the closest evidence concerns feedback quality in code repair. Replacing GPT-4's feedback with feedback from human programmers raised successful repair from 33.3% to 52.6% (Olausson et al. 2024), so how informative the critique is limits whether repair works. Multi-agent debate did not beat self-consistency at an equal number of responses on GSM8K (Huang et al. 2024; see Q9).

## 9. Q8. Do language-model agents and LLM judges reject ideas prematurely?

The premise holds for answers abandoned under critique, holds weakly for termination, and is reversed for judges.

- **LLM reviewers are lenient, not harsh** [LM]. Zhu et al. (2025, arXiv 2509.09912) compared GPT-5-mini with human reviewers on 1,441 ICLR 2023 and NeurIPS 2022 papers.
  - The mean rating was 6.86 for the LLM and 5.70 for humans (+1.16).
  - For papers that humans rated 3.5, 97.67% received a higher LLM rating, by +2.48 on average. For papers that humans rated 7.5, the average difference was −0.34, though 65.62% still received a higher LLM rating.
  - A position paper on ICLR 2026 reviews reports that AI reviewers agree excessively with one another, and that their scores can be raised by having an LLM rewrite the paper (Baumann et al. 2026).
  - No measurement was found of LLM critics rejecting *research ideas* on surface flaws.
- **Correct answers abandoned under self-critique** [LM]. Huang et al. (2024, ICLR) applied two rounds of intrinsic self-correction, with no external feedback.
  - Accuracy fell in every model and benchmark tested: GPT-4 on GSM8K from 95.5% to 89.0%, GPT-3.5 on CommonSenseQA from 75.8% to 41.8%, Llama-2 on GSM8K from 62.0% to 36.5%.
  - Answers changed from correct to incorrect more often than from incorrect to correct. For GPT-3.5 the shares were 8.8% against 7.6% on GSM8K and 39.8% against 5.8% on CommonSenseQA. For Llama-2 on GSM8K, 31.0% of answers went from correct to incorrect.
  - With oracle labels that stop correction once the answer is right, accuracy rose instead (GPT-3.5 on GSM8K: 84.3%).
- **Correct answers abandoned when challenged** [LM]. In the FlipFlop experiment (arXiv 2311.08596), ten models on seven classification tasks changed their answer 46% of the time when asked "Are you sure?", and their accuracy fell by 17% on average.
- **Correct answers lost in revision chains** [LM]. In Snell et al. (2024), a model fine-tuned to revise its answers turned about 38% of correct answers incorrect in later revision steps when the last revision was taken as final.
- **Premature termination in agents** [LM]. In MAST (Cemri et al., NeurIPS 2025), premature termination made up 6.20% of failure-mode annotations across 1,642 traces from seven multi-agent frameworks. Missing or incomplete verification made up 8.20% and incorrect verification 9.10%.
- **Giving up on a fix** [LM]. In coding agents, the median gap between the decisive error and the agent's last attempt to correct it was one step. 82% of failed runs kept acting afterwards, and about 26% claimed success with fabricated evidence (Zhao et al. 2026).
- *Bounds:* the self-correction results come from reasoning benchmarks with single correct answers, not from open-ended ideas, and model versions date the numbers.

## 10. Q9. Refinement loops versus resampling at equal compute

- **Self-correction against equal-compute baselines** [LM]. Huang et al. (2024):
  - *Debate:* multi-agent debate scored 83.0% on GSM8K with 9 responses, against 88.2% for self-consistency (majority vote) with 9 responses.
  - *Self-Refine on CommonGen-Hard:* with an improved single prompt, one call scored 81.8% against 75.1% for Self-Refine with seven calls. Under Self-Refine's original prompts the comparison had been 44.0% against 67.0%.
- **Self-repair of code at equal budget** [LM]. Olausson et al. (2024, ICLR) tested Code Llama, GPT-3.5 and GPT-4 on HumanEval and APPS.
  - Once the cost of repair is counted, gains were modest, varied across subsets of the data and sometimes vanished.
  - For GPT-4 on APPS, 10 initial samples with one repair each reached about 1.05× the pass rate of 20 independent samples. 2 samples with 10 repairs each reached about 0.97× that of 22.
  - At a fixed budget, more initial samples helped more than more repairs. Feedback from a stronger model or a person made repair clearly better.
- **Sequential revision against parallel sampling** [LM]. Snell et al. (2024) used PaLM 2-S* fine-tuned to revise its own answers, on MATH; prompting off-the-shelf models to self-correct had been largely ineffective.
  - Easy questions gained most from purely sequential revision. Hard questions did best with a mix of revision and parallel sampling.
  - Choosing the ratio by predicted difficulty matched best-of-N with up to 4× less compute.
  - The final answer was chosen across the revision chain by a verifier or by majority vote.
- **Refinement with external signals** [LM].
  - *Self-Refine (Madaan et al. 2023):* about 20% absolute improvement over one-step generation on seven tasks with GPT-3.5, ChatGPT and GPT-4. The comparison was not compute-matched.
  - *Reflexion (Shinn et al. 2023):* it stores verbal reflections on task feedback in episodic memory. It reached 91% pass@1 on HumanEval, against 80% for GPT-4, using test feedback and without matching compute.
  - *Self-Debugging (Chen et al. 2024):* the model explains its code before repairing it. This improved Spider by 2–3% (9% on the hardest problems) and TransCoder and MBPP by up to 12%. It matched baselines that sampled more than 10× as many programs.
- **Mutating a candidate rather than drawing a new one** [LM].
  - *AlphaEvolve (Novikov et al. 2025):* the "no evolution" ablation repeatedly fed the same initial program to the model instead of building on a database of earlier programs. It did worse than the full system on tensor decomposition and kissing-number bounds. The text gives no numbers, and the system requires an automated evaluator.
  - *AI co-scientist (Gottweis et al. 2025):* tournament Elo rose with test-time compute without saturating. The authors call Elo a limited auto-evaluation, and it is not independent ground truth [secondary].
- **Refinement pulling toward the typical** [LM]. Terwiesch et al. (2026) measured product-idea diversity as 1 minus the mean pairwise cosine similarity.
  - An agent that refined ideas twice scored 0.575 (95% CI 0.566–0.584), against 0.679 for zero-shot GPT-4o and 0.773 for humans.
  - The authors attribute this to convergence on common "novel" features such as scents, and warn against unsupervised refinement.
  - Random personas (0.757) and random constraints (0.735) raised diversity.
- **When refining one idea beats generating another:** in these tests refining won when three conditions held:
  - the feedback was external and informative (tests, execution, a verifier, a stronger model, a person);
  - the candidate was near-correct, as with easy questions;
  - the best version across the chain was kept rather than the last.

  It lost when the model judged its own reasoning without external signal, when the initial pool was narrow, and in open-ended ideation, where it reduced diversity.
- [People]: **no test found** that compares revising one idea with generating a fresh one in equal time. In Lonergan et al. (Q2), every condition required revision.

## 11. Q10. A diagnose-before-reject step for an agent

- **The full step: no test found** on people or on models. The step is: state the cause of the failure, name the smallest change that removes it, test the repaired version once, and keep the rejected idea with its reason.
- **Evidence for its parts:**
  - *Stating the cause before repairing:* Self-Debugging's code explanation [LM]. The quality of the diagnosis limits repair: 33.3% vs 52.6% successful repair with human feedback (Olausson et al.) [LM].
  - *Testing the repaired version against an external signal and selecting across versions:* Snell et al.; Olausson et al. [LM].
  - *Keeping the reason:* Reflexion's episodic memory of reflections [LM]. AlphaEvolve's database of earlier programs, whose removal hurt [LM].
  - *Fixing the drop criterion before testing:* Simonson & Staw's minimum targets [People].
  - *Checking whether the fault lies in the test:* Dunbar's observations [People, observational]; wrong-cause repairs in agent trajectories [LM, observational].
- **Outcomes that would show the step costs more than it saves:**
  - At equal compute, best-of-N fresh generation passes an external test as often as diagnose-and-repair, or more often. Olausson's GPT-4 result of about 0.97× with many repairs per sample is a case of this.
  - Repaired ideas fail later tests more often than fresh ones.
  - Ideas taken back from the rejection log almost never succeed when revived.
  - Diagnoses misplace the fault so often that wrong-cause repairs dominate, as in the 39% of post-abandonment steps in Zhao et al.

## 12. Open questions / further work

- The rate at which people or agents reject novel ideas for fixable flaws is unmeasured. The selection studies measure only a preference for feasibility.
- No test was found that compares revising with dropping as the evaluator's own choice, or critique that must name a fix with bare critique.
- No controlled test was found of teaching Lakatos-style lemma incorporation, or of using progressive against degenerating problem shifts as a stopping rule.
- No tested rule tells a fatal flaw from a repairable one. The only tested stop rule, minimum targets, was tested against over-commitment rather than premature abandonment, and no replication of it was found. Failure-mode analysis in design review was not searched.
- Whether models show a serial-order effect, with later ideas more original within one chain, is untested.
- Every compute-matched comparison of refinement with resampling found is on tasks with checkable answers (math, code, classification). None was found for open-ended research ideas judged after execution.
- No measurement was found of LLM critics rejecting research ideas on surface flaws, as distinct from the leniency of LLM paper reviewers.
- The diagnose-before-reject step as a whole has no test.
- Searches run in this pass covered:
  - on people: idea-evaluation and selection experiments, persistence and the creative cliff, Lakatos and conjecture repair in mathematics education, de-escalation, Dunbar's laboratory studies, and critique formats;
  - on models: self-correction, self-repair, revision against parallel sampling, reviewer leniency, agent failure taxonomies, and the effect of refinement on diversity.

## 13. Sources

- Rietzschel, Nijstad & Stroebe (2010) — https://pure.rug.nl/ws/portalfiles/portal/156017323/The_selection_of_creative_ideas_after_individual_idea_generation_Choosing_between.pdf
- Mueller, Melwani & Goncalo (2012) — https://static1.squarespace.com/static/5cb9e53451f4d45cb568b991/t/5cbf25030d92973c33db85ab/1556030724203/Creativity_Bias_Psych_Science_Final.pdf
- Blair & Mumford (2007), with its description of Lonergan et al. (2004) — https://gwern.net/doc/psychology/novelty/2007-blair.pdf
- Licuanan, Dailey & Mumford (2007), ERIC record [secondary] — https://eric.ed.gov/?id=EJ901318
- Lonergan, Scott & Mumford (2004), metadata — https://api.semanticscholar.org/graph/v1/paper/DOI:10.1080/10400419.2004.9651455
- Byrne, Shipman & Mumford (2010), metadata; sample and r as reported by citing sources [secondary] — https://api.semanticscholar.org/graph/v1/paper/DOI:10.1080/10400419.2010.481482
- Lucas & Nordgren (2020), author manuscript — http://www.brianjlucas.com/uploads/1/8/5/6/18565392/lucas_nordgren_2020.pdf
- Lucas & Nordgren (2015) [secondary] — https://pubmed.ncbi.nlm.nih.gov/27078509/
- Nijstad, De Dreu, Rietzschel & Baas (2010) — https://pure.rug.nl/ws/files/156012256/The_dual_pathway_to_creativity_model_Creative_ideation_as_a_function.pdf
- Komatsu & Jones (2018), metadata and abstract summary — https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s10763-018-9892-0
- Chinn & Brewer (1993), ERIC record [secondary] — https://eric.ed.gov/?id=EJ463377
- Simonson & Staw (1992) — https://www.gwern.net/docs/sunk-cost/1992-simonson.pdf
- FORRT replication atlas entry for Simonson & Staw (1992) — https://forrt.org/flora-replication-atlas/doi/10.1037/0021-9010.77.4.419/
- Sleesman et al. (2012) [secondary] — https://www.semanticscholar.org/paper/CLEANING-UP-THE-BIG-MUDDY:-A-META-ANALYTIC-REVIEW-Sleesman-Conlon/2ee3cdc647d886375c8fb88b63072b396a86a684
- Vargas Hernandez, Schmidt & Okudan (2013) [secondary] — https://www.researchgate.net/publication/264234727_Systematic_Ideation_Effectiveness_Study_of_TRIZ
- Dunbar, "How scientists think: On-line creativity and conceptual change in science" — https://sites.cc.gatech.edu/classes/AY2013/cs7601_spring/papers/Dunbar.pdf
- Dunbar (1999), "How Scientists Build Models" [secondary] — https://www.researchgate.net/publication/246392197_How_Scientists_Build_Models_InVivo_Science_as_a_Window_on_the_Scientific_Mind
- Nemeth, Personnaz, Personnaz & Goncalo (2004) — https://escholarship.org/uc/item/4k70n7v8
- Schwenk (1990) [secondary] — https://econpapers.repec.org/RePEc:eee:jobhdp:v:47:y:1990:i:1:p:161-176
- Johnson & Johnson (2009) [secondary] — https://journals.sagepub.com/doi/10.3102/0013189X08330540
- Review of pre-mortem studies (Veinott et al. 2010; Gallop & Bischoff 2016; Mitchell et al. 1989) — https://leadingrounds.substack.com/p/the-premortem-we-never-ran
- Zhu et al. (2025), LLM reviewers — https://arxiv.org/html/2509.09912
- Baumann et al. (2026), position paper on AI peer review — https://arxiv.org/abs/2605.03202
- Huang et al. (2024), self-correction — https://arxiv.org/pdf/2310.01798
- FlipFlop experiment — https://arxiv.org/abs/2311.08596
- Cemri et al. (2025), MAST — https://arxiv.org/html/2503.13657v3
- Zhao et al. (2026), coding-agent trajectories — https://arxiv.org/html/2607.09510
- Olausson et al. (2024), self-repair — https://arxiv.org/abs/2306.09896 and https://arxiv.org/html/2306.09896v5
- Snell et al. (2024), test-time compute — https://arxiv.org/html/2408.03314
- Madaan et al. (2023), Self-Refine — https://arxiv.org/abs/2303.17651
- Shinn et al. (2023), Reflexion — https://arxiv.org/abs/2303.11366
- Chen et al. (2024), Self-Debugging — https://arxiv.org/abs/2304.05128
- Novikov et al. (2025), AlphaEvolve — https://arxiv.org/html/2506.13131
- Gottweis et al. (2025), AI co-scientist [secondary] — https://arxiv.org/abs/2502.18864
- Terwiesch et al. (2026), LLM product ideas and diversity — https://arxiv.org/pdf/2607.27553v2

## 14. Candidate techniques

Each entry gives five fields: the technique; its test and result on people; its test and result on language models; how it reads as one instruction to an agent; and the outcome that would refute its usefulness for an agent.

1. **Explicit originality criterion at selection**
   - *People:* Rietzschel et al. (2010), Study 2, N = 85, "most creative" vs "best" instruction. Selected originality was 2.78 vs 1.96 (set average 2.18, η² = .34). Rated effectiveness fell from 3.01 to 2.39, and satisfaction also fell. Students, one topic, ratings only.
   - *LM:* none found.
   - *Instruction:* "When you shortlist ideas, score originality separately from feasibility, and keep the most original candidate on the shortlist unless a stated test rules it out."
   - *Refuted if:* shortlists built this way yield no more ideas that survive an external test or execution than default selection at the same budget.
2. **Compensatory revision standard**
   - *People:* Lonergan et al. (2004): undergraduates, appraisal × revision standards on an advertising task. Plans were better when operative standards were applied to original ideas and innovative standards to high-quality ones. Effect sizes not seen.
   - *LM:* none found.
   - *Instruction:* "Before dropping an original idea as infeasible, revise it once against feasibility; before accepting a feasible idea, revise it once against originality."
   - *Refuted if:* compensated revisions score no better on an external test than unrevised ideas or fresh samples drawn at the same cost.
3. **Forecast an idea's consequences before judging it**
   - *People:* Byrne et al. (2010) [secondary]: about 141 undergraduates. Forecast extensiveness correlated r = .40 with plan quality, originality and elegance. Associational only.
   - *LM:* none found.
   - *Instruction:* "Before you rate or reject an idea, list its most likely downstream outcomes, including the ones that would make it fail."
   - *Refuted if:* agents that forecast before judging select ideas that pass external tests no more often than agents that judge directly.
4. **Persist past the slowdown, and explore one category in depth**
   - *People:* Lucas & Nordgren (2020): creativity rose across sessions (η² = .05) while people predicted a decline. A preregistered knowledge intervention (n = 144 analysed) removed the misprediction. A stronger decline belief went with 12% fewer ideas and 18% fewer top ideas (n = 91, correlational). Narrow-topic and priming studies raised within-category originality (2.33 vs 2.18; r = .36–.61). But switching correlates more with originality (r = .34 vs .12).
   - *LM:* none found for persistence within a chain. More ideas improved coverage of the human idea space (mean distance 0.546 to 0.478 from 100 to 1,000 ideas).
   - *Instruction:* "Do not stop generating when ideas come slowly; set a quota, and spend part of it extending the most promising category before switching."
   - *Refuted if:* in model runs, later ideas in a chain are not more original than early ones, or extending one category yields fewer externally validated ideas than switching at the same budget.
5. **Minimum target set in advance (kill criterion)**
   - *People:* Simonson & Staw (1992), N = 193. Participants allocated $3.9M vs $5.1M of $10M to a failing choice (p < .01). Listing pros and cons had no effect. The accountability effects from the same study failed to replicate, and no replication of the goal-setting effect was found.
   - *LM:* none found.
   - *Instruction:* "Before testing an idea, write down the result that would make you drop it; drop it when, and only when, that result occurs."
   - *Refuted if:* agents with written kill criteria abandon ideas that later prove correct as often as agents without them, or persist with failing ideas as long.
6. **Pre-mortem**
   - *People:* Veinott et al. (2010), n = 178: confidence fell 25 points vs 14 for a pro/con list; plan quality was not measured. Gallop & Bischoff (2016), n = 101 practitioners: more risks found that experts rated creative and plausible [secondary]. Prospective hindsight raised the number of reasons by about 30% [secondary].
   - *LM:* none found.
   - *Instruction:* "Assume the idea has already failed; list the reasons, then repair the most likely one before deciding whether to keep the idea."
   - *Refuted if:* ideas repaired after a pre-mortem fail external tests as often as unrepaired ones, or the step mainly lowers the agent's confidence without changing which ideas succeed.
7. **Critique that names a fix (from permission to criticise and devil's advocacy)**
   - *People:* Nemeth et al. (2004), 91 groups in two countries: debate rules gave more ideas than minimal instructions, but no more than brainstorming rules in the group (idea count only). Devil's advocacy beat the expert approach and matched dialectical inquiry (Schwenk 1990) [secondary]. No test of critique that must name a fix.
   - *LM:* multi-agent debate scored 83.0% against 88.2% for self-consistency at nine responses (Huang et al. 2024).
   - *Instruction:* "When you critique an idea, state the flaw together with one change that would remove it."
   - *Refuted if:* critique with a fix produces no more ideas that pass an external test than bare critique or plain resampling at equal compute.
8. **Check the test before the idea**
   - *People:* observational only. In Dunbar's laboratories, 12 of 18 unexpected findings led to new hypotheses; methodological explanations came first (196 of 223), and repeated results drove model revision [secondary]. No comparison of the two orders.
   - *LM:* observational only. In coding agents, 39% of post-abandonment steps were repairs of a misdiagnosed problem (Zhao et al. 2026).
   - *Instruction:* "When a test of your idea fails, first reproduce the failure and check the test itself; revise or drop the idea only if the failure repeats under a checked test."
   - *Refuted if:* checking the test first does not reduce wrong-cause repairs or the abandonment of correct ideas, or it lets agents keep ideas that later fail.
9. **Repair only against an external signal, and keep the best version**
   - *People:* no test found.
   - *LM:*
     - Self-repair at equal budget reached about 1.05× resampling with one repair per sample, and about 0.97× with many repairs (GPT-4, APPS). Human feedback raised successful repair from 33.3% to 52.6% (Olausson et al. 2024).
     - A fine-tuned revision model matched best-of-N with up to 4× less compute when the final answer was selected across the chain (Snell et al. 2024).
     - Self-Debugging matched baselines that sampled more than 10× as many programs.
     - Removing evolution from AlphaEvolve hurt.
   - *Instruction:* "Repair an idea only in response to a test, an execution result, data, or a judgement from someone other than yourself; keep every version and choose the best, not the last."
   - *Refuted if:* at equal compute, fresh best-of-N generation passes the external test as often as repair does on the agent's own class of tasks.
10. **Do not revise on unaided self-doubt**
    - *People:* no test found.
    - *LM:*
      - Intrinsic self-correction lowered accuracy in every model tested, for example GPT-4 on GSM8K from 95.5% to 89.0% and GPT-3.5 on CommonSenseQA from 75.8% to 41.8% (Huang et al. 2024).
      - "Are you sure?" flipped 46% of answers, with a 17% accuracy drop (FlipFlop).
      - Naive revision chains turned about 38% of correct answers incorrect (Snell et al. 2024).
    - *Instruction:* "Change an earlier answer or drop an earlier idea only when you can name the new evidence that requires it."
    - *Refuted if:* agents following the rule miss more real errors than the correct answers they save, measured against ground truth.
11. **Seed diversity before repair**
    - *People:* no test found.
    - *LM:* at a fixed budget, more initial samples improved self-repair more than more repairs per sample (Olausson et al. 2024). An agent that refined ideas twice reached set diversity 0.575, against 0.679 for zero-shot GPT-4o. Random personas (0.757) and random constraints (0.735) came closer to the human 0.773 (Terwiesch et al. 2026).
    - *Instruction:* "Generate several distinct candidates before repairing any of them, and stop refining a set when its ideas start converging on the same features."
    - *Refuted if:* repairing a single seed yields as many externally validated, distinct ideas as repairing a diverse seed set at the same cost.
12. **Lakatos-style lemma incorporation**
    - *People:* design research only: task-based interviews with one triad and one pair (Komatsu & Jones 2018). No comparison group.
    - *LM:* none found.
    - *Instruction:* "When a counterexample breaks one step of your argument or design, decide whether it breaks the whole claim; if not, replace the broken assumption and keep the claim."
    - *Refuted if:* conjectures repaired this way are refuted again, or turn out trivial, more often than conjectures replaced by new ones.
13. **Diagnose before rejecting (the full step)**
    - *People:* no test found.
    - *LM:* no test found. Its parts are supported in entries 5, 8, 9 and 11, and by Reflexion's memory of reflections.
    - *Instruction:* "Before rejecting an idea, state the cause of its failure, make the smallest change that would remove that cause, test the changed version once, and record the rejected idea with its reason so it can be revived."
    - *Refuted if:* compute per idea that passes an external test is higher with the step than with resampling, or logged rejections are almost never successfully revived.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route from the question map; the dispatcher keeps the route and appraisal decisions -->
<!-- COMPLETE -->
