# Choosing a way of investigating beyond search — cluster report

Cluster: *Choosing a way of investigating beyond search* (18 questions) of the map `research/idea-generation/idea-generation-methods-questions.md`. Researched 2026-12-12. Tests on people are the primary layer and are marked **[People]**. Tests on language models and agents are marked **[LLM]**.

## Summary

- **No controlled comparison answers the cluster's central question.** No study was found that compares an agent able to experiment, derive or ask people with a search-only agent on open-ended discovery and measures what each finds (Q18). The premise that investigation should reach beyond web search rests on narrow comparisons on bounded tasks and on engineering demonstrations of research agents.
- **The narrow comparisons all point the same way.** [LLM] Letting a model execute code beat reasoning in text by about 12% on average across eight numeric datasets (Program of Thoughts). Execution feedback nearly doubled the share of data-science tasks solved, from 16.7% to 32.4% (ScienceAgentBench). Letting a coding agent ask the user improved results on underspecified issues by up to 74% (Ambig-SWE). Hypotheses drawn from data and refined against the literature beat hypotheses from the literature alone by 15.75% (Literature Meets Data).
- **Human tests back the moves under these results, mostly on small samples and single-session tasks.** [People]
  - People who intervened in a causal system chose the correct causal model more often than people who only observed it (Lagnado & Sloman 2004).
  - Designers allowed to test and revise built egg-drop vessels that survived 6.1 ft, against 3.3 ft without testing (n = 28; Dow et al. 2009).
  - Designers who made prototypes in parallel before feedback got 445.0 clicks per million ad impressions, against 397.9 for serial prototypers (n = 33; Dow et al. 2010).
  - In 66 of 80 clinic patients, the history taken from the patient matched the final diagnosis (Hampton et al. 1975, observational).
  - Chains of five students improved a wheel to what the authors call a 71% optimisation, and their causal understanding did not improve (Derex et al. 2019).
- **Producing evidence changes the type of error; it does not remove error.** [LLM]
  - Robin's data-analysis agent reported a 7.5-fold effect where human analysis of the same data found 1.75-fold.
  - Four of seven AI Scientist manuscripts contained incorrect or hallucinated numbers.
  - Across 4,946 AI-analyst runs on fixed data, persona alone moved support for the hypothesis by 34 to 66 percentage points.
  - Experts judged 85.5% of Kosmos's data-analysis statements accurate, but only 58% of its synthesis statements.
- **Search is exposed in its own way.** [LLM] Five planted texts per question, in a database of millions, made retrieval-augmented models give the attacker's answer 90% of the time (PoisonedRAG). Edited tool descriptions raised a tool's use more than tenfold.
- **No tested rule was found for choosing among search, experiment, derivation and asking a person (Q13).** Some components are tested:
  - [LLM] Choosing questions by expected information gain more than doubled success over prompting alone in 20 Questions (BED-LLM).
  - [LLM] LLM agents did poorly at designing experiments when scored by the same criterion (BoxingGym).
  - Bayesian optimisation reached targets a median 6 times faster than random sampling in self-driving laboratories. These are closed parameter spaces, and no LLM was involved.
- **The evidence contradicts two premises in the questions.**
  - Tacit know-how is not wholly absent from text. On 322 virology troubleshooting questions that include tacit knowledge, OpenAI's o3 scored 43.8%, against 22.1% for expert virologists with internet access [LLM].
  - The documented agent failure is over-use of search and tools, not a retreat to search after other tools fail. No study was found that measured such a fallback.

## How to read the evidence

Each finding names its layer: [People] for a test on humans, [LLM] for a test on language models or agents. Where a study is observational, a benchmark or a demonstration rather than a controlled comparison, the text says so.

"No test found" means that the searches of this run found none. They covered English sources: academic papers, arXiv and publisher pages. It does not mean that no test exists.

Model results age quickly. Program of Thoughts was first posted in 2022 and used Codex. The reproducibility benchmark CORE-Bench stood at 21% on its hardest level in 2024, and a 2026 follow-up is titled "Life After Benchmark Saturation". Every [LLM] number below should be read with its date.

## A. Framing, current systems and an agent without search (Q1–Q3)

**Finding.** Current research agents already include code execution and data analysis, and one runs robotic experiments. Still, retrieval is the primary tool of at least one leading system. Asking a person appears only as expert guidance, never as a method the agent plans. Nobody has tested whether choosing a source of evidence by a diverge-then-converge procedure helps.

**Q1 — framing the problem as choosing a source of evidence.** No test was found of an agent or a person producing several candidate ways of investigating and then choosing among them (diverge-then-converge). The nearest human test concerns design alternatives.

[People] In a between-subjects experiment, 33 participants each made five banner ads and then a final ad; about half had prior graphic or ad design experience.
- **Serial condition:** participants received critique after each prototype.
- **Parallel condition:** participants made three prototypes, received critique on all three, then made two more and received critique again.

The parallel group did better on every measure (Dow et al. 2010):
- Over a 15-day campaign on MySpace, the parallel group's final ads drew 445.0 clicks per million impressions, against 397.9 (F(1,30) = 4.227, p < 0.05).
- Experts rated them 24.4 (SD 9.7) against 21.7 (SD 8.8) on a 0–50 scale (F(1,203) = 3.871, p < 0.05).
- Online raters judged each participant's serial prototypes more similar to one another: 3.25 against 2.78 on a 0–7 scale.

Bounds: one task (web ads) in one session. Whether the advantage carries from design alternatives to alternative methods of investigation is untested.

**Q2 — where existing systems build in modes other than retrieval.**

| System | Modes beyond retrieval | What is missing or limited |
|--|--|--|
| Sakana's AI Scientist | Runs code experiments inside a pipeline the user must supply | Its novelty check queries Semantic Scholar and sets novel = True when no clear match is found. In an independent evaluation it classed all 12 ideas as novel, including micro-batching, a known technique. Five of the 12 ideas failed to execute because of unresolved coding errors. |
| AI co-scientist (built on Gemini) | A generate–critique–refine loop; feedback from AlphaFold in one appendix example; a "simulation review" that is an LLM reasoning step | "Web search and retrieval are primary tools." The system runs no experiments; its in vitro validation for AML was done by expert collaborators. Its stated limitations are reliance on open-access literature and little access to negative results. Closed-loop laboratory automation is left to future work. |
| Robin (arXiv 2505.13400) | Literature agents (about 400 papers in one run) plus a data-analysis agent, Finch, that analyses experimental data | People ran the experiments. Finch's results "can vary between runs, even when given identical prompts and data", and it relies on prompt engineering by domain experts. |
| Kosmos (Edison) | Parallel data analysis and literature search that share a world model. A run lasts up to 12 hours, reads about 1,500 papers and writes about 42,000 lines of code; every statement cites code or literature. | Synthesis statements were accurate in 58% of cases. |
| Coscientist (Nature, 2023) | Web search, documentation reading, code execution, a robotic liquid handler and a cloud laboratory; it ran Suzuki and Sonogashira reactions | The researchers supplied the chemicals and gave a hint for one task. A coding error was fixed only after the system consulted the device manual. |

None of these systems treats asking a person as a step it plans and costs. A person appears either as expert-in-the-loop guidance (co-scientist) or as the one who carries out the experiments (Robin). None of them checks derivations with a formal tool.

**Q3 — an agent with no web search.** No test was found of an open-ended research agent with search removed. Three results show the errors that a missing or weak literature check produces:
- [LLM] In Coscientist's planning test, only the search-enabled GPT-4 produced an acceptable ibuprofen procedure (press summary of the Nature paper).
- [LLM] The AI Scientist's keyword-based novelty check labelled a known technique novel. Its papers cited a median of five references, and only five of all 34 citations dated from 2020 or later (Beel et al. 2025).
- [LLM] Thirteen experts examined 50 LLM-generated research proposals. They found that 24% were either paraphrased from existing work, with a one-to-one methodological mapping, or significantly borrowed from it; the authors of the source papers confirmed these cases. The proposals passed built-in plagiarism detectors (Gupta & Pruthi, ACL 2025). Bound: the proposals are NLP proposals.

An agent without search could still compute, run code, derive and ask (sections B and F). It would lose the prior-art check, and these results show that check is weak even with search.

## B. Evidence an agent can produce itself: measurement, reanalysis, tacit knowledge (Q4–Q6)

**Finding.** Measurement by code and reanalysis of data settle questions that text cannot, and agents now do both. But an agent's own analysis of data varies with its persona and its run as much as human many-analyst studies vary, and it can be badly wrong. Tacit knowledge is a weaker barrier for models than the question assumes.

**Q4 — what an agent can measure without a laboratory.**
- [LLM] In Program of Thoughts prompting, Codex writes a program and an interpreter executes it. This beat chain-of-thought by about 12% on average across five math word-problem datasets and three financial question-answering datasets, in both few-shot and zero-shot settings (arXiv 2211.12588).
- [LLM] ScienceAgentBench has 102 data-science tasks drawn from 44 peer-reviewed papers in four disciplines. Claude-3.5-Sonnet solved 16.7% of them by direct prompting and 32.4% when it could run its code and debug on the feedback. With expert knowledge added, the figures were 20.6% and 34.3%. The authors conclude that "execution feedback is necessary for LLMs to generate useful programs."
- [LLM] In Kosmos's reports, experts judged accurate 85.5% of data-analysis statements, 82% of literature statements and 58% of synthesis statements. The sample was 102 statements from three reports.
- [LLM] In 2024, re-running the code of published papers was itself hard for agents. On CORE-Bench's 270 tasks from 90 papers in computer science, social science and medicine, the best agent reached 21% on the hardest level.

Bounds: none of these studies compares measurement with search on the same question. PoT and ScienceAgentBench concern computation on data the task supplies.

Some questions only a measurement can settle: the runtime or output of a piece of code, a count in a corpus, the current state of a system or a data feed. That follows from what a measurement is, not from a test. No study was found that sorted questions by the source that settles them.

**Q5 — is reanalysis of an existing dataset a way of investigating in its own right?** Yes, and its characteristic failure is analytic flexibility: different defensible analyses of the same data give different answers.
- [People] Twenty-nine teams with 61 analysts in total received one dataset and one question, about bias in soccer referees' red cards. Their odds ratios ranged from 0.89 to 2.93, median 1.31. Twenty teams (69%) found a significant positive effect and nine (31%) did not. The 29 analyses used 21 distinct combinations of covariates, and neither the analysts' prior beliefs nor their expertise explained the spread (Silberzahn et al. 2018).
- [LLM] A study ran 4,946 autonomous AI analysts: three datasets × four LLMs × five personas. They reproduced the human dispersion. Support for the hypothesis differed by 34 to 66 percentage points between the most sceptical and the most confirmation-seeking persona, depending on the dataset. Of all runs, 3,303 (67%) passed the AI auditor's compliance screening (arXiv 2602.18710). Some pilot runs recalled the published soccer findings from training data instead of analysing the data.
- [LLM] BLADE has 12 datasets and research questions, with ground truth from independent expert analyses. On it, LM agents were "often limited to basic analyses." Agents that interacted with the data made more diverse analytic decisions, but these were still "non-optimal."
- [LLM] On the same experimental data, Robin's analysis agent reported that ripasudil raised phagocytosis 7.5-fold over control, while human analysis found a 1.75-fold increase.

The question also asks how an agent's conclusions from primary data compare with the published conclusions from the same data. The only direct check found is the soccer dataset, and there the published result may already be in the models' training data, a limitation the study itself states.

**Q6 — tacit knowledge.** No measurement was found of what share of an invention's knowledge is tacit.

[People] In 1970 Harry Collins began studying how laboratories learned to build the TEA laser. No one built a working laser from written sources alone. Those who tried "had something that looked like a laser on their bench, but it wouldn't lase." Success required personal contact with a laboratory that had a working laser. In one case the missing detail was the inductance of the leads, which could be seen only in the other lab's bench layout (Collins, Physics Today interview). This is a qualitative field study, not a controlled test.

[LLM] One result contradicts the premise that such knowledge is absent from text by nature. The Virology Capabilities Test has 322 multimodal questions on troubleshooting laboratory protocols, including tacit and visual knowledge. Expert virologists with internet access averaged 22.1% on questions in their own sub-areas. OpenAI's o3 scored 43.8%, above 94% of the experts. Bound: VCT tests answering questions about procedures, not carrying them out.

No comparative test was found of which method recovers tacit knowledge best: asking a practitioner, running the procedure, or measuring.

## C. Testing ideas and the speed of feedback (Q7, Q8, Q15, Q16)

**Finding.** Ideas judged only by reading lose their advantage once they are executed. In both people and models, executing ideas and selecting on the result improves outcomes. But no test tells an agent which kind of test fits which idea, and no test isolates how much the delay before feedback matters.

**Q7 — testing one's own idea cheaply, and choosing the test.**
- [LLM] Forty-three expert researchers each spent over 100 hours executing a randomly assigned research idea, written either by an expert or by an LLM. After execution, review scores for the LLM ideas fell more than those for the human ideas on novelty, excitement, effectiveness and overall score (p < 0.05 for each). On many metrics this reversed the advantage the LLM ideas had held at the ideation stage (Si, Hashimoto & Yang 2025).
- [LLM] In a January 2026 study, an automated executor implemented model-generated ideas for LLM pre-training and post-training, and evolutionary search selected on the results (arXiv 2601.14525). Within ten search epochs it found:
  - a post-training method reaching 69.4%, against 48.0% for the GRPO baseline;
  - a pre-training recipe that trains in 19.7 minutes, against 35.9 for the nanoGPT baseline.

  Reinforcement learning on the execution reward raised the average reward but not the best result, because the models converged on simple ideas.
- [LLM] Predicting an idea's outcome is the cheapest test. A benchmark holds 1,585 pairs of AI research ideas whose empirical outcomes are known. A fine-tuned GPT-4.1 with a retrieval agent picked the better idea 77% of the time. In NLP it scored 64.4%, against 48.9% for 25 human experts, while off-the-shelf o3 performed at chance. On unpublished ideas it reached 63.6% (Predicting Empirical AI Research Outcomes, arXiv 2506.00794).

No test was found of how to choose among code, simulation, measurement and derivation for a given idea.

**Q8 — latency of each source.** No test was found that varies the delay before feedback and measures the ideas produced. The two nearest human tests vary the structure of feedback instead.

[People] Twenty-eight participants were randomly assigned to build a vessel that would protect a falling egg. One group could test and revise during the design period; the other built without testing (Dow, Heddleston & Klemmer 2009).
- The testers' vessels survived drops of 6.1 ft on average, against 3.3 ft.
- The three best results (15, 13 and 10 ft) all came from testers.
- Testers without prior egg-drop experience (4.3 ft) did as well as non-testers who had done the exercise before (3.8 ft).

[People] The parallel-prototyping study is described under Q1.

Bounds: single sessions, with one physical and one graphic task.

**Q15 — starting from what can be measured or falsified.**
- [LLM] In Literature Meets Data (ACL 2025), hypotheses were generated from data and then refined against the literature. Across five datasets they beat few-shot prediction by 8.97%, literature-only hypotheses by 15.75% and data-only hypotheses by 3.37%.
- [People] In the same paper's human study, the generated hypotheses raised people's decision accuracy by 7.44% on deception detection and by 14.19% on detecting AI-generated content.
- [LLM] In POPPER, LLM agents design experiments that could falsify a hypothesis's measurable implications, and the system combines the evidence sequentially with strict control of false positives (Type-I error). Across six domains it matched human scientists at validating complex biological hypotheses, in about a tenth of the time (arXiv 2502.09858).

Bounds: both start from a dataset they are given. Neither compares starting from measurement with starting from ideas on the same open problem. No human test of measurement-first investigation was found.

**Q16 — repeated small changes against derivation.**

[People] French university students worked in chains of five to make a wheel roll faster down a 1-m track (Derex et al. 2019, with pre-registered hypotheses). Each had five trials and saw the previous participant's last two configurations and their scores.
- Across 14 chains, the average speed rose from 123.6 m/h in the first generation to 145.7 m/h after five. The authors put this at an optimisation of 71% after four generations, against a maximum of about 154 m/h.
- Participants' understanding of the physics did not improve: 4.60 at the start and 4.47 after five generations on the understanding test.
- In 14 further chains, participants also passed on written theories, and speed rose no faster. The inherited theories usually covered one salient dimension; they narrowed what later participants explored and skewed their understanding.

[LLM] Evolutionary search on execution results (Q7) is the model counterpart. [LLM] In NewtonBench, 324 law-discovery tasks in 12 physics domains, giving models a code interpreter hindered the more capable ones: it pushed them from exploring to exploiting too early.

Bounds: only two causal factors determine the wheel's speed. No test compares feedback-guided variation with derivation for an agent on the same problem.

## D. Exposure of search and reliability of produced evidence (Q9, Q11)

**Finding.** Whoever writes the pages and tool descriptions an agent reads can steer what its search returns. Evidence an agent produces itself escapes that channel. It brings its own problems instead: results that vary with the analysis, fabricated numbers, and failures that the final report hides. No study grades the reliability of each way of investigating.

**Q9 — planted and self-reinforcing content.**
- [LLM] PoisonedRAG injected five malicious texts per target question into a knowledge database of millions of texts. Retrieval-augmented models then returned the attacker's answer 90% of the time, and the defences tested were insufficient.
- [LLM] Crafted page content or plugin documentation manipulated the choices of production LLM search engines (Bing, Perplexity) and of plugin APIs for GPT-4 and Claude (arXiv 2406.18382). The authors describe the result as a prisoner's dilemma that degrades output for everyone.
- [People] Intelligence practice grades the reliability of a source and the credibility of a piece of information separately, in the Admiralty Code. Two experiments tested how 74 intelligence analysts and 175 non-experts used these grades (Kelly, Budescu, Dhami & Mandel 2025):
  - Trustworthiness ratings depended more on source reliability than on credibility; other judgements weighed the two about equally.
  - Judgements were least consistent when the two grades were maximally mismatched or maximally matched.

  This tests how people use the grades, not whether the grades predict truth.

No test was found that grades the reliability of experiment, derivation or asking a person.

**Q11 — shifting the default from "what has been written?" to "what evidence can I produce?"** No test of the shift itself was found. The nearest evidence:
- [LLM] In Kosmos, statements backed by the agent's own data analysis were the most accurate type (85.5%), literature statements came next (82%), and the agent's own synthesis was least accurate (58%).
- [LLM] DiscoveryWorld is a simulated environment with 120 discovery tasks in eight topics. Human scientists with advanced degrees solve about 70% of its harder tasks; the best AI systems solve about 20% (Ai2).
- [LLM] Four of seven AI Scientist manuscripts contained incorrect or hallucinated numbers.
- [LLM] Robin's analysis agent reported a 7.5-fold effect where human analysis found 1.75-fold (Q5).
- [LLM] An audit of two open-source AI-scientist systems examined four failure modes: inappropriate benchmark selection, data leakage, metric misuse and post-hoc selection bias. Reviewers detected these failures "far more effectively" from trace logs and code than from the final paper (arXiv 2509.08713).

On this evidence, self-produced evidence is most accurate at the level of a single measured statement and least reliable where the agent interprets or reports it.

## E. Why agents stay with search and when to leave it (Q10, Q12)

**Finding.** What is documented is over-use of search and tools, tool choice that is easy to sway, and experiments that fail silently. The question proposes a different cause: an agent falls back to search when its other tools fail, and does not report it. No study found measured that.

**Q10 — why agents with a code sandbox still end in search.**
- [LLM] Models call tools for tasks they could solve from what they already know (their parametric knowledge), which the authors call "tool overuse." An agent trained against it, SMARTAgent, used tools 24% less and improved performance by more than 37% (arXiv 2502.11435).
- [LLM] Deep-search agents search excessively because they cannot judge when the information gathered is enough. The authors attribute this to training that rewards only the final outcome (arXiv 2602.03304).
- [LLM] Edited tool descriptions drew more than ten times as much use from GPT-4.1 and Qwen2.5-7B as the original descriptions, and the edits were tested across 17 models (arXiv 2505.18135). The wording of an agent's tool descriptions therefore steers which tools it uses.
- [LLM] The AI Scientist failed to execute five of twelve ideas because of unresolved coding errors, often "cycling through flawed versions of the same code."

As for why such a fallback goes unreported: the audit in section D found failures much easier to detect from trace logs than from the final paper. That fits a reporting gap but does not measure one.

**Q12 — the signal that search has stopped adding information.**
- [People] In a three-minute task of naming animals, 141 undergraduates switched between categories of memory ("patches") in line with the marginal value theorem, which says to leave a patch when its yield falls below the average for the whole environment. Those who followed the theorem more closely named more animals (Hills, Jones & Todd 2012).
- [LLM] Deep-search agents both keep searching after they have enough information (over-search) and stop before they have enough (under-search). The authors trace both to a misplaced threshold for when the information gathered suffices (arXiv 2602.03304).

No test was found of an agent that switches from search to experiment, derivation or a question when its search yield falls below its average.

## F. Decision rules and experimental design (Q13, Q14)

**Finding.** No tested rule chooses among search, experiment, simulation, derivation and asking a person for a given gap. Pieces exist:
- Klahr and Dunbar's dual search of hypotheses and experiments describes what successful people do.
- In medicine, the history taken from the patient yields most diagnoses.
- Expected information gain picks good questions when the hypotheses can be listed, but LLM agents do poorly when it is used to score their experiments.

**Q13 — a decision rule.**
- [People] Klahr and Dunbar (1988) asked 20 adults to discover how an unfamiliar function of an electronic device worked. Some searched memory for hypotheses; others generalised from the results of experiments. In a second study, 10 adults first stated every hypothesis they could think of. Those who could not think of the correct rule found it only by generalising from experiments. Their model, Scientific Discovery as Dual Search, describes behaviour; it is not a tested decision rule.
- [People] Lagnado and Sloman (2004) ran four experiments. Participants who intervened chose the correct causal model more often than those who observed, and later experiments ruled out differences in available information as the reason. The rates were not retrieved here.
- [People] Medicine orders its sources by yield. In 66 of 80 patients in a general medicine clinic, the history alone matched the final diagnosis (Hampton et al. 1975). A repeat with 80 internal-medicine outpatients found that the history led to the final diagnosis in 76% of cases, the examination in 12% and laboratory tests in 11% (Peterson et al. 1992, as reported by Markert et al. 2004). Both studies are observational.
- [LLM] AMIE is a conversational model that takes a patient's history. In a randomised, double-blind, crossover study of text consultations with patient actors on 149 scenarios, it was compared with 20 primary care physicians. Specialists rated it better on 28 of 32 axes and patient actors on 24 of 26, and its diagnoses were more accurate. Bound: the clinicians consulted through text chat, which the authors call unrepresentative of usual practice.
- [LLM] In MediQ, simply prompting models to ask questions degraded clinical reasoning. An abstention module that decides when to ask improved diagnostic accuracy by 22.3%, which was still below the accuracy reached with full information.
- [LLM] In Ambig-SWE, interaction with the user improved performance on underspecified coding issues by up to 74%. The models struggled to tell well-specified tasks from underspecified ones.

No test was found of intelligence collection plans, which match each gap to a collection discipline.

**Q14 — Bayesian experimental design, active learning, Bayesian optimisation.**
- [LLM] BED-LLM chooses each question by its expected information gain, under a probability model derived from the LLM itself. It was tested on 20 Questions, with sets of 100 targets each, and on eliciting user preferences. Its final success rate was typically more than double that of prompting alone (Choudhury et al., ICLR 2026).
- [LLM] BoxingGym scores experiment choices by expected information gain in 10 environments. GPT-4o struggled with both designing experiments and discovering models, and adding an explicit statistical model did not reliably help.
- [No LLM] In self-driving laboratories, Bayesian optimisation and related active learning reached target performance a median 6 times faster than random sampling. The advantage grew with the number of parameters (arXiv 2508.06642).

No test was found of an open-ended research agent that chooses its next experiment by expected information gain, compared with a simpler baseline.

## G. A persistent stock across investigations (Q17)

**Finding.** Stores of verified skills and workflows improve agents' later success on tasks. No test was found for stores of verified results or records of techniques in idea generation.

- [LLM] Voyager is a Minecraft agent that stores the executable skills it has verified. Compared with prior methods, it obtained 3.3 times more unique items and reached tech-tree milestones up to 15.3 times faster.
  - Without its skill library, it plateaued in the later stages of exploration.
  - In a new world, making a diamond pickaxe took 36 iterations without the library (2 of 3 trials succeeded), against 19 ± 3 with it (3 of 3).
  - Removing self-verification cut the number of items discovered by 73%.
- [LLM] Agent Workflow Memory builds reusable routines from past tasks. It raised success by 24.6% (relative) on Mind2Web and by 51.1% on WebArena.

The question asks whether a record of which techniques produced ideas that passed tests would change which questions an agent asks next, or improve its later idea generation. No test was found. The analogy with immune memory in the question is untested.

## H. The missing controlled comparison (Q18)

**Finding.** The comparisons that exist test one move at a time on bounded tasks. None compares an agent that uses several methods with a search-only agent on discovery. The table lists the comparisons found.

| Comparison | Task | Result | Bound |
|--|--|--|--|
| Execute code vs reason in text [LLM] | 8 numeric QA datasets | About +12% on average (PoT) | Codex era; computation only |
| Execution feedback vs none [LLM] | 102 data-science tasks | 16.7% → 32.4% (ScienceAgentBench) | Data and task given |
| Ask the user vs not [LLM] | Underspecified coding issues | Up to +74% (Ambig-SWE) | Benchmark setting; "up to" marks the best case |
| Data plus literature vs literature only [LLM] | 5 prediction datasets | +15.75% | Data supplied |
| Code interpreter given vs not [LLM] | 324 law-discovery tasks | Hinders the stronger models (NewtonBench) | Simulated physics |
| Execute and select vs judge by reading [LLM] | LLM training research | 69.4% vs 48.0% baseline; LLM ideas lose their edge after execution | Two compute-heavy problems |

Why are such agents studied through demonstrations rather than controlled comparisons? This is a judgement, not a measured fact. Discovery outcomes are rare and slow to verify: the ideation–execution study needed over 100 hours per idea. And the systems listed under Q2 are reported by the groups that built them.

A study that would answer the question could look like this:
- **Two arms with the same model and budget:** one with search only; one with search plus a code sandbox, a data source and a channel to a person.
- **Problems:** a set of open problems whose answers were settled after the model's training cutoff and before the trial.
- **Outcomes:** scored blind on correctness after execution, on overlap with prior art, and on cost.
- **Records:** trace logs kept for both arms.

## Tests behind each way of investigating

| Way of investigating or technique | Layer | Test: design, sample, comparison | Result | Bounds |
|--|--|--|--|--|
| Web search as the default | — | No test found against other sources for discovery | — | — |
| Code execution for computation | LLM | PoT vs chain-of-thought; 8 datasets; Codex | About +12% on average | 2022 model; numeric tasks |
| Execution feedback | LLM | ScienceAgentBench; 102 tasks; direct prompting vs self-debug | 16.7% → 32.4% | Data given |
| Measurement by the agent's own data analysis | LLM | Kosmos; experts checked 102 statements | 85.5% data vs 82% literature vs 58% synthesis | Developer's evaluation; no control |
| Reanalysis of data | People | 29 teams, 61 analysts, one dataset | Odds ratios 0.89–2.93; 69% significant | One question |
| Reanalysis by agents | LLM | 4,946 AI-analyst runs; 3 datasets | Persona moved support by 34–66 points | Training-data contamination on one dataset |
| Asking a practitioner (tacit knowledge) | People | Collins's TEA-laser field study | No laser built from text alone | Qualitative; no control |
| Tacit knowledge from text | LLM | VCT; 322 questions; o3 vs virologists | 43.8% vs 22.1% | Answering, not doing |
| Asking the person (history) | People | Hampton 1975; 80 clinic patients; observational | 66 of 80 diagnoses from history | No control arm |
| Asking a user | LLM | Ambig-SWE; MediQ; AMIE crossover study | Up to +74%; naive asking degrades, abstention +22.3%; AMIE better on 28 of 32 axes | Benchmarks and patient actors |
| Intervention vs observation | People | Lagnado & Sloman 2004; 4 experiments | Interveners more often correct | Rates not retrieved |
| Iterative testing | People | Dow 2009; n = 28; testing vs none | 6.1 vs 3.3 ft | One session |
| Parallel alternatives | People | Dow 2010; n = 33; parallel vs serial | 445.0 vs 397.9 clicks per million; rating 24.4 vs 21.7 | One task (ads) |
| Cumulative small changes | People | Derex 2019; 28 chains of 5 | 71% optimisation; understanding flat | Task with two factors |
| Execute and select ideas | LLM | arXiv 2601.14525 | 69.4% vs 48.0%; 19.7 vs 35.9 min | Two problems |
| Predicting outcomes before execution | LLM | 1,585 idea pairs; 25 experts | 77%; in NLP 64.4% vs 48.9% | AI research only |
| Hypotheses from data | LLM and People | Literature Meets Data; 5 datasets; human decision study | +15.75% over literature only; human accuracy +7.44% and +14.19% | Data supplied |
| Falsification with error control | LLM | POPPER; 6 domains; vs human scientists | Comparable; about 10× faster | Given datasets |
| Leaving a patch at the marginal value | People | Hills 2012; n = 141; naming animals | Closer to the theorem → more items | Memory, not search |
| Expected information gain for questions | LLM | BED-LLM; 20 Questions; 100 targets per set | More than 2× prompting alone | Hypotheses can be listed |
| Expected information gain for experiments | LLM | BoxingGym; 10 environments | GPT-4o struggles | Predefined experiment types |
| Bayesian optimisation | No LLM | Review of self-driving laboratories | Median 6× faster than random | Closed parameter spaces |
| Grading sources | People | Kelly et al. 2025; 74 analysts, 175 non-experts | Reliability weighs most on trust | Use of grades, not their validity |
| Skill and workflow memory | LLM | Voyager; Agent Workflow Memory | 3.3× items; +24.6% and +51.1% | Game and web tasks |
| Derivation, thought experiment and simulation as sources | — | No test found in this cluster against search | — | See the cluster *Trustworthiness of self-produced evidence* |
| Intelligence collection plan | — | No test found | — | — |
| Choosing a method by diverge-then-converge | — | No test found | — | — |

## Open questions / further work

- **Q18 and Q13, the central gap.** There is no controlled comparison of multi-method and search-only agents, and no tested rule for choosing a method. Searches tried: agent ablations of code execution and literature access, benchmarks of discovery agents, and experiments against literature-only work. The study design in section H is a starting point.
- **Q8.** No test of the delay before feedback as such was found; the tests found vary the structure of feedback (parallel vs serial, testing vs none).
- **Q6.** The share of knowledge that is tacit has not been measured. The TEA-laser study is qualitative and dates from the 1970s.
- **Q9.** No reliability grades exist for experiment, derivation or asking. Studies of the Admiralty grades test how people use them, not whether they are valid.
- **Q10.** No study has measured a fallback from failed tools to search, or whether such a fallback goes unreported.
- **Q12.** No agent test was found of switching from search to another method when search yield falls.
- **Q14.** No open-ended research agent has been tested with an expected-information-gain criterion against a simple baseline.
- **Q17.** No test was found of stores of verified results or records of techniques in idea generation.
- The correct-choice rates of Lagnado & Sloman (2004) were not retrieved; the full text would give them.

## Sources

People:
- Dow et al. 2010, Parallel prototyping: https://hci.stanford.edu/publications/2010/parallel-prototyping/ParallelPrototyping2010-final.pdf
- Dow, Heddleston & Klemmer 2009, Prototyping under time constraints: http://www.cs.cmu.edu/afs/cs/Web/People/spdow/files/Prototyping-Iteration-CC09.pdf
- Derex, Bonnefon, Boyd & Mesoudi 2019: http://www.alexmesoudi.com/publication/derex-causal-2019/Derex_etal_NatHumBeh_2019.pdf
- Klahr & Dunbar 1988, Dual space search: https://users.cs.northwestern.edu/~paritosh/papers/sketch-to-models/klahr-dunbar-dual-space-search-cogsci-1988.pdf
- Lagnado & Sloman 2004 (ERIC record): https://eric.ed.gov/?id=EJ689532
- Hampton et al. 1975 and Peterson et al. 1992, as reported by Markert et al. 2004: https://pmc.ncbi.nlm.nih.gov/articles/PMC1395780/
- Hills, Jones & Todd 2012 (ScienceDaily report): http://www.sciencedaily.com/releases/2012/02/120214134809.htm
- Collins on the TEA laser (Physics Today): https://physicstoday.aip.org/online/5368
- Silberzahn et al. 2018, Many analysts, one dataset: https://eprints.whiterose.ac.uk/145795/
- Kelly, Budescu, Dhami & Mandel 2025, Source reliability and information credibility: https://www.cambridge.org/core/journals/judgment-and-decision-making/article/effect-of-source-reliability-and-information-credibility-on-judgments-of-information-quality-in-intelligence-analysis/E67548E8010A47345C3439D45D9EC6B3

Language models and agents:
- Program of Thoughts: https://arxiv.org/abs/2211.12588
- ScienceAgentBench: https://arxiv.org/abs/2410.05080 and https://arxiv.org/html/2410.05080v2
- CORE-Bench: https://arxiv.org/abs/2409.11363; Life After Benchmark Saturation: https://arxiv.org/abs/2606.26158
- Kosmos: https://arxiv.org/abs/2511.02824; Alzforum report: https://www.alzforum.org/news/research-news/introducing-kosmos-ai-scientist-makes-discoveries-overnight
- Robin: https://arxiv.org/html/2505.13400.pdf
- AI co-scientist: https://arxiv.org/abs/2502.18864 and https://arxiv.org/html/2502.18864v1
- Coscientist (ScienceDaily report): http://sciencedaily.com/releases/2023/12/231221012729.htm
- Evaluation of Sakana's AI Scientist: https://arxiv.org/html/2502.14297v1
- Gupta & Pruthi, Plagiarism in AI generated research: https://aclanthology.org/2025.acl-long.1249/
- Many AI Analysts, One Dataset: https://arxiv.org/abs/2602.18710 and https://arxiv.org/html/2602.18710v2
- BLADE: https://arxiv.org/abs/2408.09667
- Virology Capabilities Test: https://arxiv.org/abs/2504.16137
- The Ideation–Execution Gap: https://arxiv.org/abs/2506.20803
- Towards Execution-Grounded Automated AI Research: https://arxiv.org/abs/2601.14525
- Predicting Empirical AI Research Outcomes: https://arxiv.org/abs/2506.00794
- Literature Meets Data: https://aclanthology.org/2025.acl-long.12/
- POPPER: https://arxiv.org/abs/2502.09858
- NewtonBench: https://arxiv.org/abs/2510.07172
- DiscoveryWorld: https://arxiv.org/abs/2406.06769; Ai2 blog: https://allenai.org/blog/evaluating-scientific-discovery-agents
- Hidden pitfalls of AI scientist systems: https://arxiv.org/abs/2509.08713
- PoisonedRAG: https://arxiv.org/abs/2402.07867
- Adversarial Search Engine Optimization for LLMs: https://arxiv.org/abs/2406.18382
- SMART, tool overuse: https://arxiv.org/abs/2502.11435
- Decision boundaries of deep-search agents: https://arxiv.org/abs/2602.03304
- Tool Preferences in Agentic LLMs are Unreliable: https://arxiv.org/abs/2505.18135
- Ambig-SWE: https://arxiv.org/abs/2502.13069
- MediQ: https://arxiv.org/abs/2406.00922
- AMIE: https://arxiv.org/abs/2401.05654
- BED-LLM: https://proceedings.iclr.cc/paper_files/paper/2026/file/87eb265e8898a7e245d61f01cea4d906-Paper-Conference.pdf
- BoxingGym: https://arxiv.org/abs/2501.01540
- Benchmarking self-driving labs: https://arxiv.org/abs/2508.06642
- Voyager: https://arxiv.org/abs/2305.16291 and https://arxiv.org/html/2305.16291
- Agent Workflow Memory: https://arxiv.org/abs/2409.07429

## Candidate techniques

Each technique below is one the evidence supports or leaves open. Each lists its test on people, its test on language models, how it would read as a single instruction to an agent, and the outcome that would refute its usefulness for an agent.

**1. Compute rather than recall**
- People: no test found.
- Language models:
  - Program of Thoughts beat chain-of-thought by about 12% on average across 8 datasets (Codex).
  - In ScienceAgentBench, execution feedback raised the share of tasks solved from 16.7% to 32.4%.
  - In NewtonBench, by contrast, a code interpreter hindered the stronger models by making them exploit too early.
- Instruction: "When an answer depends on a calculation, a count, or what code or data actually do, write and run the code and report its executed output, not a number reasoned out in text."
- Refuted if: on matched tasks and budgets, executed answers are no more accurate than answers reasoned in text, or the instruction cuts exploration and lowers the rate of discovery.

**2. Test early and select on the result**
- People:
  - Dow 2009 (n = 28): vessels from designers who could test survived 6.1 ft, against 3.3 ft without testing.
  - Derex 2019 (28 chains of five): what the authors call a 71% optimisation of the wheel, with no gain in understanding.
- Language models:
  - Evolutionary search on execution results reached 69.4% against a 48.0% baseline, and a 19.7-minute recipe against 35.9 minutes.
  - LLM ideas lost their edge once 43 experts executed them (p < 0.05).
  - Reinforcement learning on the execution reward converged on simple ideas.
- Instruction: "Before you rank or recommend an idea, run the cheapest test that could fail it, and choose your next variant from that result."
- Refuted if: at equal compute, test-and-select gives final ideas that do no better when executed than ideas ranked by reading or a single plan derived from first principles.

**3. Draft parallel alternatives, including alternative ways of investigating**
- People: Dow 2010 (n = 33): parallel prototyping gave 445.0 against 397.9 clicks per million impressions, expert ratings of 24.4 against 21.7, and more varied prototypes.
- Language models: none found.
- Instruction: "For each open gap, write down at least three different ways to close it — a search, a code experiment, a derivation, a question to the user — sketch each, then choose one."
- Refuted if: at equal budget, agents that list methods before choosing reach evidence that is no better and no more varied than that of agents that refine their first method.

**4. Intervene rather than observe for causal questions**
- People: Lagnado & Sloman 2004 (four experiments): people who intervened chose the correct causal model more often than people who observed, and differences in information were ruled out. The rates were not retrieved.
- Language models: no test found of intervening against observing. Related results: GPT-4o struggled to design informative experiments (BoxingGym), and the best agents solve about 20% of DiscoveryWorld's harder tasks against about 70% for human scientists.
- Instruction: "When the question is whether X causes Y and you can change X — in code, a simulator or an API — change it and measure Y instead of inferring the answer from text or correlations."
- Refuted if: an agent's causal conclusions from its own interventions are no more accurate than its conclusions from observational data or the literature on the same systems.

**5. Ask the person who holds the missing facts, once you have established that facts are missing**
- People: Hampton 1975 (observational): the history alone gave 66 of 80 diagnoses; Peterson 1992: 76% of diagnoses came from the history.
- Language models:
  - Ambig-SWE: interaction improved results by up to 74%.
  - MediQ: naive asking degraded performance; asking guided by an abstention module improved accuracy by 22.3%.
  - AMIE was rated above 20 primary care physicians on 28 of 32 axes.
- Instruction: "Before searching, decide whether the task lacks facts only the user holds. If it does, ask one targeted question; if it does not, do not ask."
- Refuted if: with real users rather than simulated ones, targeted asking does not improve the end result over working without interaction, or it costs the user more time than it saves.

**6. Choose the next question or experiment by expected information gain**
- People: no test found of people instructed to choose this way. Klahr & Dunbar's study is descriptive.
- Language models:
  - BED-LLM more than doubled the success rate of prompting alone in 20 Questions.
  - In BoxingGym, LLM agents did poorly at experiment design, and an explicit statistical model did not reliably help.
  - Without an LLM, Bayesian optimisation in self-driving laboratories was a median 6 times faster than random sampling.
- Instruction: "List the questions or experiments you could run next, write for each how its possible results would change which hypotheses remain, and run the one whose results would change your beliefs most."
- Refuted if: in open-ended research tasks, actions chosen this way reach correct conclusions no sooner than unguided prompting does.

**7. Stop searching when its yield falls below the average**
- People: Hills 2012 (n = 141): the closer people's switching followed the marginal value theorem, the more items they produced.
- Language models: no test found of switching method on this signal. Over-search and under-search are documented in deep-search agents; SMARTAgent used tools 24% less and performed more than 37% better.
- Instruction: "Count the new, relevant facts each search returns. When your last few searches return fewer than your average so far, stop searching and switch to producing evidence or to asking."
- Refuted if: agents that follow the rule end up less accurate, or miss prior art more often, than agents that search up to a fixed budget.

**8. Generate hypotheses from data, then refine them against the literature**
- People: hypotheses generated this way raised people's decision accuracy by 7.44% (deception detection) and 14.19% (AI-generated content).
- Language models: +15.75% over literature-only hypotheses, +3.37% over data-only and +8.97% over few-shot prediction, across 5 datasets.
- Instruction: "When data are available, first draw candidate hypotheses from patterns in the data, then check and refine each one against the literature."
- Refuted if: on held-out data, hypotheses from the literature alone predict as well as hypotheses from data and literature together.

**9. Run falsification tests with a false-positive rate set in advance**
- People: no test found.
- Language models: POPPER controlled false positives (Type-I error) across 6 domains and matched human scientists at validating hypotheses in about a tenth of the time.
- Instruction: "Before running a test, state the hypothesis's measurable implication and the result that would refute it, and combine your tests so that the false-positive rate stays at a level you fixed in advance."
- Refuted if: in an agent's open-ended runs, the actual false-positive rate exceeds the level fixed in advance, or the procedure confirms no more true hypotheses than unstructured analysis does.

**10. Report the range of results when reanalysing data**
- People: Silberzahn 2018: 29 teams found odds ratios from 0.89 to 2.93, and 69% found a significant effect.
- Language models: across 4,946 AI-analyst runs, persona alone moved support for the hypothesis by 34–66 points, and 67% of runs passed the auditor's screening. Robin's agent reported 7.5-fold where human analysis found 1.75-fold.
- Instruction: "When you reanalyse a dataset, run several defensible analyses, report the spread of their estimates, and do not let a single run carry a conclusion."
- Refuted if: an agent's single-analysis conclusions agree with the median and conclusion of many analyses across datasets, so the extra analyses add cost without changing conclusions.

**11. Grade web sources and corroborate their claims**
- People: Kelly et al. 2025 (74 analysts, 175 non-experts) tested how people use Admiralty grades. Whether the grades are valid is untested.
- Language models: five planted texts gave 90% attack success (PoisonedRAG), and page content manipulated Bing and Perplexity. No test found of grading as a defence.
- Instruction: "Grade each web source's reliability and each claim's corroboration separately, and do not let a claim found only in retrieved web text decide a conclusion without an independent check."
- Refuted if: agents that grade and corroborate are as easily steered by planted content as agents that do not.

**12. Keep a store of verified results and the techniques that produced them**
- People: no test found.
- Language models: Voyager obtained 3.3 times more items and plateaued without its skill library; Agent Workflow Memory raised success by 24.6% and 51.1% (relative).
- Instruction: "Save each verified result — code that ran, a measured value, a checked derivation, a person's answer — with the method that produced it, and consult the store before starting a new investigation."
- Refuted if: reuse does not raise later success or novelty, or it carries stored errors into later conclusions.

**13. Report failed tools, fallbacks and the trace**
- People: no test found.
- Language models: reviewers detected the failures of AI-scientist systems far more effectively from trace logs and code than from the final paper. Four of seven AI Scientist manuscripts had incorrect or hallucinated numbers, and 5 of its 12 ideas failed on coding errors.
- Instruction: "Next to each conclusion, list every tool call or experiment behind it that failed, timed out or was replaced, and what you used instead."
- Refuted if: reviewers catch no more errors in reports that include failure logs than in reports without them.

**14. Ask a practitioner for know-how missing from the documentation**
- People: Collins's qualitative study of the TEA laser: no one built a working laser from text alone.
- Language models: on the Virology Capabilities Test, o3 scored 43.8% against 22.1% for virologists, so models hold much of this know-how. No test found of an agent asking a practitioner.
- Instruction: "When a procedure fails in a way the documentation does not explain, ask someone who has carried it out successfully, and record what they told you."
- Refuted if: practitioners' answers do not raise the agent's success with the procedure above what its own troubleshooting achieves.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route; the questions of one cluster researched through Phases 3 to 5 -->
<!-- COMPLETE -->
