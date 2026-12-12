# Curiosity, question asking and consulting people (cluster 05, questions 1–15)

## 1. Scope and method

- **Cluster:** "Curiosity, question asking and consulting people", questions 1–15 of the question map at `research/idea-generation/idea-generation-methods-questions.md`.
- **Purpose:** to support a report on which techniques of idea generation, invention and curiosity to teach an AI agent. Tests on people are the primary layer. Tests on language models are included where they exist, and each is marked **[LLM]**.
- **Sources:** primary papers read in full text, as an abstract page, or as an abstract retrieved from Europe PMC or OpenAlex. Where a figure was seen only in a search-result excerpt, the text says "(search excerpt only)". Where a sentence is this report's own inference rather than a source's finding, it says "Inference".
- **Date:** 2026-12-12. Findings about language models hold for the models named in each study. A newer model may behave differently.

## 2. Consolidated finding

Curiosity research on people offers an agent two things it can use: measurable signals that can be computed explicitly, and a few tested procedures. Curiosity as a felt state is not something it can use. The procedures with the best evidence on both people and models concern how to ask questions, not how to feel curious.

1. **A falsification move outperforms confirmation, in people and in models.** People trained to "think in opposites" found the hidden rule of Wason's 2-4-6 task 78 % of the time, against 37 % of untrained controls (n = 120, randomised). [LLM] The same instruction, given as a prompt, raised rule discovery for every one of eleven model configurations, and the mean rose from 42 % to 56 %.
2. **A question's informativeness can be scored before it is asked, and scoring helps models more than it helps the best people.** [LLM] Raw LLM questions in Battleship were often uninformative: 33–40 % carried zero expected information, often because they asked about what was already visible. Sampling ten questions and keeping the one with the highest expected information gain (EIG) raised the mean above the human mean, though it stayed below the best human questions. In a collaborative version, Bayesian question and move selection took a small model's win rate against people from 8 % to 82 %. Asking high-EIG questions alone did not secure good play.
3. **Models under-ask because of their behaviour policy, not only because they misjudge their own knowledge.** [LLM] Asked directly, ten models judged ambiguity well above chance on at least one class of question. Yet in question answering they asked a clarifying question in at most about 5 % of responses. Retrieved context lowered that rate further. In people, by contrast, some knowledge raises curiosity. Deep-search agents stop early at measured rates of up to 75 % of tasks (GPT-5-mini on XBench-DS).
4. **Asking a person improves the outcome only when the question is good.** On people, high-quality clarifying questions improved search performance and satisfaction, while low- and mid-quality ones harmed both. [LLM] LM-generated questions elicited preferences as well as or better than user-written prompts in most settings (388 participants). On underspecified coding tasks, interaction raised performance by up to 74 %, against a simulated user.
5. **The human evidence on curiosity itself is mostly correlational, and it favours learning progress over raw uncertainty as the signal that keeps exploration productive.** People who chose tasks by learning progress avoided an unlearnable task more and mastered more tasks: 64 % against 35 % mastered all three learnable tasks. That grouping was post hoc. Curiosity follows perceived knowledge rather than actual knowledge, so a confidently wrong learner stops asking.
6. **Unguided discovery loses to guided inquiry.** Unassisted discovery is worse than explicit instruction (d = −0.38, 580 comparisons). Guidance improves inquiry activities (d = 0.66) and learning outcomes (d = 0.50). By analogy, an agent's investigation needs explicit structure and feedback, not an instruction to "explore".

The theory shifts the question asks about rest less on decisive experiments than on reviews and psychometrics. The test of Loewenstein's reinterpretation found here, with neural and behavioural data, came in 2009, fifteen years after the theory was published. Litman's split into interest-type and deprivation-type curiosity rests on factor analyses of questionnaires. No source in this pass tested the three kinds of question to an expert (goal, tacit know-how, challenge) against one another. No source tested an agent's cost rule for asking a person, or its behaviour when a person's answer contradicts its sources.

## 3. Q1 From Berlyne to Loewenstein and Litman; one construct or several

**Finding.** In the sources found, each theory shift was driven more by reinterpretation and questionnaire factor analysis than by a decisive experiment. The current consensus treats curiosity as several related constructs. An investigating agent maps best onto the specific, gap-closing kind: deprivation-type curiosity. Idea generation maps onto the broad, interest-type kind.

- **Berlyne's line.** Oudeyer (2018) places Berlyne's "intermediate novelty" (1960) in a family of ideas with Hunt's optimal incongruity and Csikszentmihalyi's optimal challenge. All of them hold that interest is engaged by what lies just beyond current knowledge ([Oudeyer 2018](https://arxiv.org/abs/1802.10546), p. 2).
- **Loewenstein's information gap (1994).** Curiosity arises from a gap between what one knows and what one wants to know. The theory assumes that the aspired level of knowledge rises sharply with a small gain in knowledge, so the gap grows at first. When one knows enough, the gap shrinks and curiosity falls. A small "priming dose" of information raises the hunger ([Kang et al. 2009](https://neuroecon.berkeley.edu/public/papers/Psychol%20Sci%202009%20Kang.pdf), introduction, summarising Loewenstein).
- **A test of those predictions came fifteen years later.** In Kang et al. (2009), 19 Caltech students rated their curiosity about 40 trivia questions while being scanned (fMRI).
  - Curiosity was an inverted-U function of confidence, peaking near P = .50.
  - Curiosity correlated with uncertainty P(1−P) at r = .44, p < .0005. Three quarters of subjects peaked between .45 and .55.
  - Curiosity activated the left caudate, a region linked to anticipated reward.
  - Bounds: small student samples, trivia only, curiosity measured rather than manipulated ([Kang et al. 2009](https://neuroecon.berkeley.edu/public/papers/Psychol%20Sci%202009%20Kang.pdf), Exp. 1, Fig. 1c).
- **The interest/deprivation split.** Kashdan et al. state the disagreement in the field: some theorists place the reward of curiosity in resolving uncertainty, others in the pleasure of exploring ([Kashdan et al. 2018](https://d101vc9winf8ln.cloudfront.net/documents/28889/original/Curiosity_study_Todd_Kashdan.pdf), abstract). Litman's evidence for the split is psychometric, not experimental ([Litman 2008](https://drjlitman.net/papers/Litman-2008.pdf), abstract):
  - Studies 1 (N = 725) and 2 (N = 658): exploratory factor analyses yielded two factors.
  - Study 3 (N = 762): a two-factor model fit best.
  - Study 4 (N = 515): I-type curiosity correlated with mastery-oriented learning, and D-type with failure avoidance and success orientation.
  - Litman describes I-type as the pleasure of discovering new ideas and diversive exploration. D-type is the reduction of uncertainty: specific exploration that acquires information missing from an existing body of knowledge.
- **One construct or several.** Kashdan et al. found five factors across a community survey (508), an MTurk sample (403) and a nationally representative household survey (3,000): Joyous Exploration, Deprivation Sensitivity, Stress Tolerance, Social Curiosity and Thrill Seeking. They identified four subgroups: Fascinated 28 %, Problem Solvers 28 %, Empathizers 25 % and Avoiders 19 %. They reject the assumption that one dimension runs from incurious to very curious ([Kashdan et al. 2018](https://d101vc9winf8ln.cloudfront.net/documents/28889/original/Curiosity_study_Todd_Kashdan.pdf), abstract).
- **[LLM] Questionnaire profile of models.** Nine models answered the revised Five-Dimensional Curiosity Scale 100 times each, on a 1–7 scale ([Why Did Apple Fall 2025](https://arxiv.org/abs/2510.20635)).
  - Most scored at or above human norms on information seeking: GPT-4o 6.39 and DeepSeek-V3.1 6.47, against 4.79 for humans.
  - All scored below humans on thrill seeking: Gemini-2.5-Flash 1.58, against 4.93 for humans.
  - Bound: these are self-reports by models, and the authors report sensitivity to small prompt changes.
- **[LLM] Behaviour differs from people's.** In a self-directed learning task taken from cognitive science, five models (GPT-5, Gemini 2.5 Pro, Claude Sonnet 4.5, Qwen3 32B, Centaur) diverged substantially from people ([Molinaro et al. 2026](https://arxiv.org/abs/2603.03295), abstract).
  - Most either exploited one solution they had found or performed poorly.
  - Instances of the same model varied little.
  - Chain-of-thought and persona steering improved this only slightly.
- **Which kind an agent needs. Inference:** investigation that closes a known gap matches deprivation-type curiosity, and the generation of new directions matches interest-type curiosity. The model evidence suggests that models already *describe* themselves as information-seeking. What they lack is the varied, gradual exploration people show.

## 4. Q2 The signal that controls curiosity, and what an agent can imitate

**Finding.** Three signals have experimental or model-fitting support in people:
- uncertainty about an answer;
- perceived, not actual, prior knowledge;
- learning progress.

Each can be computed or estimated explicitly by an agent. The reward of resolution and the feeling of deprivation cannot be, so they stay metaphors.

- **Uncertainty.** Curiosity peaked at intermediate confidence. People spent more scarce resources to see answers they were curious about ([Kang et al. 2009](https://neuroecon.berkeley.edu/public/papers/Psychol%20Sci%202009%20Kang.pdf), Exp. 3):
  - spending tokens (n = 10) or waiting time (n = 20) was strongly correlated with curiosity;
  - the correlation was significant for 28 of 30 subjects;
  - subjects waited 3.7 s longer per standard deviation of curiosity.
- **Perceived knowledge.** In a trivia task, curiosity was explained better by what people believed they knew than by an objective measure of their knowledge. Learning was predicted by both curiosity and objective knowledge, and curiosity added only a small boost ([Wade & Kidd 2019](https://doi.org/10.3758/s13423-019-01598-6), abstract via Europe PMC).
- **Learning progress (LP).** In Ten et al. (2021), 382 MTurk participants freely chose among four activities for 250 trials. One activity was unlearnable ([Ten et al. 2021](https://europepmc.org/articles/PMC8514490), full text).
  - A model combining percent correct and LP fit best for 70.74 % of participants given an external learning goal and 74.01 % of those given none.
  - Participants classed as LP-driven mastered at least two activities in 90.48 % of cases, against 70.59 % for those driven by percent correct. All three were mastered in 64.29 % against 34.98 %.
  - Bounds: the LP/percent-correct grouping is post hoc, the mastery percentages carry no inferential test, LP was inferred by model fitting and never manipulated, and the activity set is small.
- **[LLM] LP as an explicit signal in an agent.** MAGELLAN lets an LLM agent predict its own competence and learning progress and choose goals by predicted progress. The authors report that it was the only method tested that let the agent master a large, evolving goal space ([Gaven et al. 2025](https://arxiv.org/abs/2502.07709), ICML 2025, abstract). This is a trained method, not a prompt, and the abstract gives no figures.
- **What instructions alone can imitate. Inference from the sources above:**
  - An agent can state its confidence in a candidate answer.
  - It can estimate a question's expected information gain (§ 14).
  - It can log whether its error rate or uncertainty is falling across attempts, which is learning progress.
  - Caudate reward, pupil dilation and the felt itch of deprivation have no counterpart in a prompt-only agent. Once curiosity is a behavioural policy, they describe nothing it can act on.

## 5. Q3 Does curiosity switch itself off; premature closure

**Finding.** Curiosity falls as subjective certainty rises. Kang's curve shows the lowest curiosity at full confidence, and Wade and Kidd tie curiosity to *perceived* knowledge. The switch-off therefore tracks felt certainty, not correctness, and a person who is confident and wrong stops asking. In agents, early stopping is measured, frequent and model-dependent. Among the sources found, rollback of commitments is the one intervention with a tested effect.

- **People.**
  - In Kang et al., normalised curiosity was lowest at confidence 1 ([Kang et al. 2009](https://neuroecon.berkeley.edu/public/papers/Psychol%20Sci%202009%20Kang.pdf), Fig. 1c).
  - Need for cognitive closure has two motives: urgency, the push to reach an answer quickly, and permanence, the push to keep it. It can be a lasting trait or a state set off by the situation ([Kruglanski & Webster 1996](https://doi.org/10.1037/0033-295X.103.2.263), abstract via Europe PMC).
  - No intervention against closure was tested in the sources of this pass, apart from the falsification training of § 8.
- **[LLM] Agents.**
  - **Early stopping.** In an error analysis of deep-search agents restricted to search and fetch tools, GPT-5-mini stopped prematurely on 20 % of BrowseComp tasks, 38 % of BrowseComp-zh, 40 % of GAIA and 75 % of XBench-DS. MiroThinker-30B stopped prematurely on 1–12 % ([Yu et al. 2026](https://arxiv.org/abs/2610.29346), Table of error counts). Bounds: subsampled benchmarks, GPT-5 as the only judge, and at least one table whose counts do not sum to the task total.
  - **Premature answers in dialogue.** Ten LLMs on 6,120 multi-turn dialogues tended to answer before clarifying, and they did worse as dialogues grew longer ([ClarifyMT-Bench 2025](https://arxiv.org/abs/2512.21120), abstract).
  - **Rollback of commitments.** DeepRewind estimates the impact and reversibility of each intermediate conclusion before accepting it, blocks risky commitments, and rolls back dependent conclusions when later evidence invalidates them. Against Open Deep Research it cut premature commitments by 59.1 % and raised insight recall by 3.6 percentage points ([Abaskohi et al. 2026](https://arxiv.org/abs/2609.36344), abstract; no limitations stated on the abstract page).
  - **Untested remedies.** Yu et al. recommend adaptive stopping criteria and explicit checks of exploration coverage, but they do not test them.

## 6. Q4 Does knowing more raise curiosity; agents as context grows

**Finding.** In people, curiosity rises with some knowledge and falls near certainty, an inverted U. The knowledge that matters is the knowledge people believe they have. In models the measured pattern runs the other way: more context, more retrieved passages and longer dialogues go with *fewer* clarifying questions and more premature answers. No test was found of whether an agent's self-generated questions grow with context.

- **People.**
  - Loewenstein predicted that a priming dose of information raises curiosity ([Kang et al. 2009](https://neuroecon.berkeley.edu/public/papers/Psychol%20Sci%202009%20Kang.pdf), introduction).
  - Kang's inverted U fits: those who know very little are not yet curious, and those who know a lot are satiated.
  - Wade and Kidd tie curiosity to believed prior knowledge, and learning to curiosity plus objective knowledge ([Wade & Kidd 2019](https://doi.org/10.3758/s13423-019-01598-6), abstract).
  - Bound: these are trivia tasks within one session. The cumulative claim that each answer opens further questions is not tested by them.
- **[LLM] Models as context grows.**
  - **Retrieved context.** Ten models answered 1,000 AmbigQA items. With retrieved context, they asked clarifying questions on ambiguous questions in 0.2–0.7 % of responses for most models. Claude-3.5-Sonnet reached 2.3 % and Claude-3.5-Haiku 4.9 %. Context slightly lowered the clarification rate further. The authors suggest that passages act as a cue that a question is answerable ([Su & Cardie 2026](https://arxiv.org/abs/2605.25284), Table 6). Bounds: one dataset, behaviour labels assigned by LLM judges, and some table labels inconsistent.
  - **Longer dialogues.** Clarification accuracy fell as dialogues grew longer ([ClarifyMT-Bench 2025](https://arxiv.org/abs/2512.21120), abstract).
- **Inference.** An agent will not ask more questions as its context grows unless something in its instructions or loop makes it do so. The human "rich get curiouser" pattern does not transfer by default.

## 7. Q5 Teaching people to ask and to inquire; guided against minimally guided discovery

**Finding.** Teaching students to generate their own questions improves comprehension of new material. The median effect is 0.36 on standardised tests and 0.86 on tests written by the experimenters. The popular Question Formulation Technique has only developer-reported evidence. Unguided discovery loses to explicit instruction, and guided discovery wins. For an agent this argues for structured inquiry with feedback.

- **Question-generation training.** In a review of intervention studies that taught students to generate questions about what they read, the median effect size was 0.36 (64th percentile) on standardised tests and 0.86 (81st percentile) on experimenter-developed comprehension tests. All tests used new material. Skill-based instruction and reciprocal teaching gave similar results ([Rosenshine, Meister & Chapman 1996](https://doi.org/10.3102/00346543066002181), abstract via OpenAlex). A later review reports the largest effects for generic question stems, at 1.12 (search excerpt only).
- **Question Formulation Technique (QFT).** The Right Question Institute cites a randomised study (Fernand 2016, a doctoral dissertation) in which QFT users scored higher on persuasive writing (search excerpt only). The measure was writing, not question quality, and the evidence comes from the method's developer. No independent controlled test of QFT on question quality was found.
- **Discovery against instruction.** A meta-analysis of 164 studies ([Alfieri et al. 2011](https://doi.org/10.1037/a0021017), abstract via OpenAlex) found:
  - unassisted discovery against explicit instruction: d = −0.38, 95 % CI [−0.44, −0.31], 580 comparisons;
  - enhanced or assisted discovery against other instruction: d = 0.30 [0.23, 0.36], 360 comparisons;
  - feedback, worked examples, scaffolding and elicited explanations help.
- **Guidance in inquiry learning.** Across 72 studies, guidance improved learning activities (d = 0.66 [0.44, 0.88]), performance success (d = 0.71 [0.52, 0.90]) and learning outcomes (d = 0.50 [0.37, 0.62]). The type of guidance moderated only performance success ([Lazonder & Harmsen 2016](https://doi.org/10.3102/0034654315627366), abstract via OpenAlex). "Learning activities" is the measure of the quality of inquiry itself.
- **[LLM] Chain of questions.** A "Curious Chain-of-Questions" prompt, in which the model asks and answers its own questions, was compared with plain chain-of-thought ([Why Did Apple Fall 2025](https://arxiv.org/abs/2510.20635), reasoning table):

  | Model | Task | Base | Chain-of-thought | Chain of questions |
  |--|--|--|--|--|
  | GPT-4o-mini | DetectBench | 38.2 % | 42.8 % | 45.2 % |
  | GPT-4o-mini | Math | 59.5 % | 63.7 % | 65.8 % |
  | Gemini-2.5-Flash | DetectBench | 64.1 % | 68.6 % | 70.3 % |

  Bounds: one paper, no variance reported, and a prompt-sensitive setup.
- **Bearing on an agent. Inference:** the human contrast between guided and unguided inquiry argues against telling an agent to "explore" without procedure or feedback. The transfer is by analogy and untested.

## 8. Q6 When more questions yield less

**Finding.** Questions lose value in three documented ways:
- testing single hypotheses when many are equally likely;
- testing only cases one's hypothesis predicts;
- asking what one could already see or compute.

All three occur in people. All three occur in models, often more. The falsification move has a randomised test on people and a prompted test on models.

- **Hypothesis-scanning against constraint-seeking (people).** Younger children (7–8), older children (9–11) and young adults (17–18) asked questions to explain an event. Reliance on hypothesis-scanning questions declined with age. All ages asked more constraint-seeking questions when the solution was one of many equally likely alternatives or the problem was difficult ([Ruggeri & Lombrozo 2015](https://doi.org/10.1016/j.cognition.2015.07.004), abstract). Sample sizes were not seen.
- **[LLM] Twenty questions.**
  - In Bertolazzi et al. (2023), ChatGPT asked mostly constraint-seeking questions, 73.77 % (search excerpt only).
  - A follow-up describes LLM questions in the game as low in informativeness. Its fix used direct preference optimisation (DPO) on expected information gain, applied to Llama-2-chat 7B on 8-item sets. Success rose from 56.7 % to 68.9 %, mean questions fell from 7.1 to 5.2, and EIG rose from 0.34 to 0.45. No human comparison was made ([Mazzaccara et al. 2024](https://arxiv.org/abs/2406.17453)).
- **Confirmatory testing (people).** In Wason's original data, as reported by Jhaveri et al., participants who announced the right rule first had a mean ratio of falsifying to confirming tests of 1.79, against 0.24 for those who were wrong ([Jhaveri et al. 2026](https://arxiv.org/abs/2604.02485)). In a randomised study of 120 adults, training in "thinking in opposites" was compared with no training ([Branchini et al. 2023](https://europepmc.org/article/PMC/PMC10219317), full text). The training told people to list the properties of a triple, then test each one with a triple that has the opposite property.
  - Rule discovery was 78.33 % against 36.66 %, χ²(1, N = 120) = 22.07, p < .001.
  - Training took longer, F(1, 67) = 10.63.
  - Bound: the opposites step was not separated from the two preceding training steps.
- **[LLM] Confirmatory testing.** Eleven model configurations played a 45-turn version of the 2-4-6 task ([Jhaveri et al. 2026](https://arxiv.org/abs/2604.02485), NeurIPS 2026 camera-ready).
  - At baseline the ratio of falsifying to confirming tests ranged from 0.14 to 0.72, below the 1.79 of successful people, and success ranged from 6 % to 78 %.
  - The "think in opposites" prompt improved success for every model, for example Qwen3-32B in thinking mode from 0.41 to 0.61. Mean discovery rose from 42 % to 56 %.
  - A "dual-goal" prompt hurt some non-thinking models: Qwen3-32B fell from 0.33 to 0.10.
  - A second benchmark across 12 models reports that more positive testing goes with less success, Spearman ρ = −0.779 (search excerpt only; [FalsifyBench 2026](https://arxiv.org/abs/2606.04751)).
- **Asking what one could compute (people against models).** In Rothe et al.'s Battleship data, 97 % of human questions were informative. [LLM] Of the valid questions from CodeLlama-7b, 40 % had zero EIG, and 33 % of GPT-4's did, often because they asked about squares already visible on the board. The authors call this "a potential failure of grounding" ([Grand et al. 2024](https://arxiv.org/abs/2402.19471)). In a collaborative version, 18.5 % of Llama-4-Scout's questions and 14.6 % of GPT-4o's had zero information gain ([Grand et al. 2026](https://arxiv.org/abs/2510.20886)).
- **More questions do not mean better play.** Among 42 human players, those who asked more questions targeted better, ρ = 0.684. Across player types, though, the strongest players (people and GPT-5) asked *fewer* questions, 8.0–8.2 against 14.1–14.9 for weaker ones, and got more information from each ([Grand et al. 2026](https://arxiv.org/abs/2510.20886)).

## 9. Q7 Questions put to experts

**Finding.** Controlled comparisons of elicitation techniques favour interviews, preferably structured, over card sorting, ranking and think-aloud. In a direct comparison seen only as a search excerpt, protocol analysis was the least efficient technique. Training built on cognitive task analysis, which is structured probing of experts' decisions, beats training built without it. No study was found that compares the three question types the map names (clarifying the goal, drawing out tacit know-how, challenging a draft) against one another.

- **Requirements elicitation.** A systematic review found interviews, preferably structured, among the most effective techniques. Card sorting, ranking and thinking aloud tended to be less effective than interviews, analyst experience did not appear to matter, and intermediate representations had no significant positive effect. The authors call these preliminary findings, because the underlying studies were not replicated ([Davis et al. 2006](https://openalex.org/works/W2108410964), abstract via OpenAlex).
- **Knowledge elicitation.** Burton et al. compared a structured interview, protocol analysis, card sort and laddered grid in two classification domains with eight experts each. Protocol analysis was the least efficient (search excerpt only; [Burton et al. 1990](https://doi.org/10.1016/S1042-8143(05)80010-X)).
- **Cognitive task analysis (CTA).** CTA-based instruction had a large effect, Hedges's g = 0.871, against other ways of identifying instructional content. The number of studies was small, and the effect varied by method and context ([Tofel-Grehl & Feldon 2013](https://doi.org/10.1177/1555343412474821), abstract via OpenAlex). The critical decision method, which probes experts about specific past incidents, is one of the most cited CTA methods (search excerpt only).
- **[LLM] An LLM interviewer.** LLMREI ran 33 interviews with simulated stakeholders. It made about as many interview mistakes as human interviewers and extracted a substantial share of requirements ([LLMREI 2025](https://arxiv.org/abs/2507.02564), abstract). The search excerpt gives up to 73.7 %. Bounds: simulated stakeholders without deep domain knowledge, and no access to non-verbal cues.
- **Inference.** Structured interviews and incident-based probes are the tested forms. An agent that asks an expert should prepare a structured set of questions and ask about specific cases rather than general rules.

## 10. Q8 Separating curiosity as cause of learning from learning progress as cause of curiosity

**Finding.** Oudeyer (2018) states the causal links between curiosity and learning as bidirectional. He lists the design of experimental paradigms as a challenge ([Oudeyer 2018](https://arxiv.org/abs/1802.10546), abstract). The studies fetched here handle the problem only partly.

- **Kang et al. (2009).** Curiosity was rated before the answer and recall tested 11–16 days later. Recall of answers to questions first guessed wrong rose with curiosity: high against low curiosity t(10) = 3.13, d = 1.11. Figure 4b reads about 38 % against about 66 % ([Kang et al. 2009](https://neuroecon.berkeley.edu/public/papers/Psychol%20Sci%202009%20Kang.pdf), Exp. 2, n = 16, of whom 12 returned). Curiosity was measured, not manipulated, so this direction is correlational.
- **Ten et al. (2021).** The study randomised only the instruction: a learning goal or none. It included an unlearnable activity, which separates learning progress from mere uncertainty. The LP-driven grouping that predicted better learning was assigned after the fact ([Ten et al. 2021](https://europepmc.org/articles/PMC8514490)).
- **Wade & Kidd (2019).** The study separated perceived from objective knowledge statistically, not experimentally ([Wade & Kidd 2019](https://doi.org/10.3758/s13423-019-01598-6)).
- **Measurement.** A comment on Poli et al. (2024) argues that there is no canonical formula for learning progress, so experiments should compare its versions (search excerpt only).
- **What a separating design would need. Inference:**
  - For learning progress as a cause of curiosity: the experimenter sets the learning-progress schedule of an activity, with difficulty and novelty held constant, and measures choice.
  - For curiosity as a cause of learning: the experimenter manipulates curiosity, for example through the salience of an information gap, with exposure held constant, and measures retention.
  - None of the sources fetched here ran both arms. No study ran either arm with a language model.

## 11. Q9 Formalisations of curiosity in AI

**Finding.** AI adopted four formalisations:
- prediction error, which fails under noise;
- learning progress;
- compression progress;
- expected information gain.

Learning progress and compression progress are both derivatives: they reward the *reduction* of error, not error itself. That makes uncertainty reduction look more basic than raw prediction error, though not more basic than progress. A prompt that says "be curious" inherits none of the computation behind any of them.

- **Compression progress (Schmidhuber, from 1990).** Intrinsic reward is compression progress. Interestingness is "the first derivative of subjective simplicity or beauty". Progress "is zero whenever the unexpected is just random white noise". An early 1991 variant used prediction error itself as the reward ([Schmidhuber, creativity page](https://people.idsia.ch/~juergen/creativity.html)).
- **Prediction error.** Agents rewarded only by their own prediction error, with no extrinsic reward, performed surprisingly well across 54 benchmark environments. Prediction-based rewards break down in stochastic environments, where randomness makes unpredictable outcomes look rewarding ([Burda et al. 2018](https://arxiv.org/abs/1808.04355), abstract).
- **Learning progress.** Oudeyer's learning-progress hypothesis has human support from model fitting (§ 4, Ten et al. 2021) and an LLM-agent implementation ([MAGELLAN 2025](https://arxiv.org/abs/2502.07709)).
- **Expected information gain.** [LLM] BED-LLM chooses each question by EIG computed from the model's own predictive distributions. The authors report substantial gains over prompting-only questioning in twenty questions and preference elicitation (ICLR 2026; the abstract gives no figures) ([Choudhury et al. 2025](https://arxiv.org/abs/2508.21184)).
- **Is uncertainty reduction bedrock?** The evidence points both ways.
  - For: people resolve uncertainty even when they expect harm, and Hsee and Ruan conclude that the desire to resolve uncertainty is independent of consequences ([Hsee & Ruan 2016](https://doi.org/10.1177/0956797616631733)).
  - Against: people did not simply maximise uncertainty in Ten et al. LP-driven participants avoided the random activity, and a model with LP fitted better than one with percent correct alone.
  - Inference: uncertainty reduction looks primitive in people's motivation. Progress in reducing it is what separates productive from wasted exploration.
- **What was lost in the move to an objective function. Inference:**
  - the interest/deprivation distinction and social curiosity (§ 3);
  - satiation, which stops curiosity when the gap closes;
  - the affective cost Kashdan's Stress Tolerance factor measures.

  An "intrinsic motivation" prompt keeps the words and none of the measurement.

## 12. Q10 When curiosity leads away from the goal

**Finding.** Curiosity costs people something even when they expect harm. In reinforcement learning, a reward based on prediction error is trapped by noise. The tested separator of learnable novelty from unpredictability is progress: does effort reduce my uncertainty? Predicting the consequences first reduced curiosity-driven harm in people.

- **People: curiosity against consequences.** Across four experiments, people exposed themselves to aversive stimuli, including electric shocks, to resolve uncertainty ([Hsee & Ruan 2016](https://doi.org/10.1177/0956797616631733), abstract via Europe PMC). The details below come from press coverage ([ScienceDaily 2016](https://www.sciencedaily.com/releases/2016/04/160408101933.htm)).
  - Study 1 (54 students): people clicked about 5 pens of uncertain outcome, against about 1 safe and 2 shocking pens when the outcome was known.
  - Study 3: about 39 clicks against about 28 on aversive sounds, and the uncertain group felt worse.
  - Final study: participants who first predicted how they would feel clicked fewer images and felt happier. No sample size is reported in the coverage.
- **People: a learning goal drew time to an unlearnable task.** Participants told to maximise learning spent about 37 % of their time on the random, unlearnable activity, against 23 % for those with no goal ([Ten et al. 2021](https://europepmc.org/articles/PMC8514490)). LP-driven participants preferred the unlearnable activity less.
- **Reinforcement learning: the noisy-TV problem.** Prediction-error rewards break down in stochastic settings ([Burda et al. 2018](https://arxiv.org/abs/1808.04355)). Compression progress is zero for white noise ([Schmidhuber](https://people.idsia.ch/~juergen/creativity.html)).
- **[LLM] Agents.** A "rabbit hole trap" appears as a named error class in the taxonomy of deep-search failures ([Yu et al. 2026](https://arxiv.org/abs/2610.29346)). No quantitative test of an LLM agent being drawn to unlearnable novelty was found.
- **Inference.** For an agent, the progress criterion can be written as an instruction: drop a line of inquiry that keeps yielding surprises without reducing uncertainty. It is untested as a prompt.

## 13. Q11 Can a model tell what it does not know; why agents under-ask

**Finding.** Models have partial self-knowledge, below that of people. They can often recognise ambiguity when asked, yet rarely act on it. This pattern points to a behaviour policy shaped by training and evaluation, not only to misjudged knowledge. The training explanation is argued, with theory, by the people who propose it. No ablation has tested it causally.

- **Self-knowledge.** On SelfAware, with 1,032 unanswerable and 2,337 answerable questions, GPT-4 reached an F1 of 75.47 % on a 100-question sample, against 84.93 % for two human volunteers. In-context examples improved davinci by 27.96 % ([Yin et al. 2023](https://arxiv.org/abs/2305.18153)). Kadavath et al. report that larger models are well calibrated on multiple-choice questions in the right format, but that their prediction of whether they know an answer is poorly calibrated on new tasks (search excerpt only; [Kadavath et al. 2022](https://arxiv.org/abs/2207.05221)).
- **Knowing but not showing.** Ten models judged AmbigQA questions directly ([Su & Cardie 2026](https://arxiv.org/abs/2605.25284)).
  - Accuracy on the ambiguous class was 54.8–80.3 % for most models, for example GPT-4o 80.3 %. Accuracy on the unambiguous class was lower for most, for example GPT-4o 38.1 %. GPT-4 was the exception, at 94.1 % on the unambiguous class and 15.0 % on the ambiguous one.
  - The authors note that models over-predict ambiguity, so part of the accuracy on the ambiguous class reflects a bias toward calling queries ambiguous.
  - In ordinary question answering, clarifying questions appeared in at most about 5 % of responses.
  - The authors attribute the gap to training that rewards answers people rate helpful.
- **Ambiguity detection is weak and prompt-sensitive.** CLAMBER (about 12,000 items) found that chain-of-thought and few-shot prompts did not reliably help, and that they sometimes made small models more confident in wrong predictions (search excerpt only; [CLAMBER 2024](https://arxiv.org/abs/2405.12063)). On underspecified coding tasks, models struggled to tell well-specified instructions from underspecified ones ([Ambig-SWE 2025](https://arxiv.org/abs/2502.13069), abstract).
- **Evaluation incentives.** Kalai et al. argue that most benchmarks grade answers in a way that rewards guessing over acknowledging uncertainty. Their proposed fix is to change the scoring of the dominant benchmarks ([Kalai et al. 2025](https://arxiv.org/abs/2509.04664), abstract). This is an argument with theory, not an experiment on clarifying questions.
- **Unanswerable questions.** No test was found of an agent judging, before it searches, that a question has no answer in any source. SelfAware measures recognition of unanswerable questions in a single turn, not budget allocation.

## 14. Q12 Scoring a question's informativeness before asking it

**Finding.** Yes, where a world model exists to score against. Expected information gain over a hypothesis space predicts which questions help, and sampling several questions and keeping the best lifts models above the human mean. Scoring alone does not make an agent play well, and building the world model is the hard part outside games. Rothe, Lake and Gureckis remain the one cognitive model of human questions in one game.

- **Rothe, Lake & Gureckis (2017).** Questions are modelled as programs that return an answer when run on the state of the world. The model favours short programs that help the learner in its current context, and it predicts the questions people ask. It also generates new ones. Both informativeness and complexity were needed for human-like questions ([Rothe et al. 2017](https://arxiv.org/abs/1711.06351), abstract). The data: 40 participants, 18 Battleship boards, 605 questions ([Grand et al. 2024](https://arxiv.org/abs/2402.19471)).
- **[LLM] Sampling and scoring (LIPS).** Human questions averaged 1.27 bits of EIG, and the best human question reached 3.61 ([Grand et al. 2024](https://arxiv.org/abs/2402.19471)). The table gives mean EIG in bits.

  | Questions | One sample (k = 1) | Best of ten (k = 10) |
  |--|--|--|
  | CodeLlama-7b | 0.65 | 1.55 |
  | GPT-4 | 0.77 | 1.43 |
  | People, mean | 1.27 | — |

  At k = 10 both models significantly exceeded the human mean but fell short of the best human questions. Bounds: one single-turn game and 18 boards. GPT-4V shown the board did no better than models without it.
- **[LLM] Collaborative Battleship (ICLR 2026).** The data: 42 Prolific participants, 126 human games and 931 gold-labelled questions ([Grand et al. 2026](https://arxiv.org/abs/2510.20886)).
  - **Informativeness.** Bayesian question sampling raised EIG per question by up to 0.227 bits, 94.2 % of the information ceiling. It cut zero-information questions from 18.5 % to 0.2 % for Llama-4-Scout and from 14.6 % to 1.2 % for GPT-4o.
  - **Play.** With full Bayesian strategies (question selection, marginalising over what answers imply, and move choice), Llama-4-Scout's win rate against people rose from 8 % to 82 %. Against GPT-5 it rose from 0 % to 67 %, at about 1 % of GPT-5's cost.
  - **Scoring alone.** Better questions alone added only 0.021–0.026 to targeting F1. The authors describe marginalising over each question's implications as the more reliable mechanism.
  - **Bound.** The method needs a generative world model, which is easy to write for Battleship and hard in general.
- **[LLM] Twenty questions.** DPO on EIG raised informativeness and success (§ 8, [Mazzaccara et al. 2024](https://arxiv.org/abs/2406.17453)). BED-LLM raised success over prompting-only baselines ([Choudhury et al. 2025](https://arxiv.org/abs/2508.21184)). No paper in this pass compared LLMs with people on twenty questions with numbers.
- **Leading or bundled questions.** In the EIG framework, a question whose "yes" is certain scores zero, so scoring removes it automatically. Survey methodology has tested double-barrelled questions, but the effect on measurement quality was harder to show than expected (search excerpt only, Menold, *Journal of Official Statistics*). No test of an agent's leading or bundled questions was found.

## 15. Q13 When a question to a person is worth its cost

**Finding.** Asking can improve the end result and not only satisfaction, but only when the question is good. Low- and mid-quality clarifying questions harmed users. Interruptions cost the person stress and effort even when their output does not suffer. No study was found that tests a rule for when an agent should ask:
- an absent or slow person;
- a non-expert;
- something the agent could have found itself;
- a person whose answer contradicts the agent's sources.

- **Cost to the person.** Interrupted people finished tasks faster with no loss of quality, but reported more stress, frustration, time pressure and effort ([Mark, Gudith & Klocke 2008](https://doi.org/10.1145/1357054.1357072), abstract via OpenAlex).
- **People, search clarification.** In a controlled user study, high-quality clarifying questions improved performance and satisfaction, and low- and mid-quality ones were harmful. Some users preferred no clarification. Engagement depended on result quality and perceived difficulty ([Zou et al. 2023](https://doi.org/10.1145/3524110), abstract via OpenAlex).
- **[LLM] Real users, preference elicitation.** 388 Prolific participants worked across three domains, with 20–31 per cell ([GATE, Li et al. 2023/ICLR 2025](https://arxiv.org/abs/2310.11589)).
  - GPT-4 asking questions for up to 5 minutes matched or beat user-written prompts in 6 of 10 settings on absolute measures and 7 of 10 on AUC. Yes/no questions beat prompts in every setting.
  - Elicitation by the model was as demanding as prompting or less.
  - Users overestimated how well their own prompts covered their preferences: in content recommendation, perceived coverage fell from 5.3 to 3.9 after they saw test cases.
  - Bounds: short sessions, small cells, one model.
- **[LLM] Simulated user, coding.** On underspecified variants of SWE-Bench Verified, interaction improved performance by up to 74 % over non-interactive settings ([Ambig-SWE 2025](https://arxiv.org/abs/2502.13069), abstract). The user was simulated and held the full specification, so the result is an upper bound for a cooperative, expert, always-available person.
- **Asking what the agent could find alone.** The zero-EIG questions of § 8 are the closest measured case: they ask what the board already shows. No agent-level test was found.
- **A cost rule. Inference, untested:** ask when the expected change in the result, multiplied by the chance the agent cannot get the answer from sources or computation, exceeds the person's cost in time and interruption.

## 16. Q14 Asking many people at once

**Finding.** For judgements non-experts can make, pooling a few independent non-expert answers matches one expert. That holds for annotation, not for tacit or specialist knowledge. Consent is governed by institutional ethics review and by platform rules, and one widely reported breach shows the cost of skipping both. No study compared the burden on respondents of an agent's questions with a person's questions.

- **Crowds against experts.** On five language-annotation tasks, Mechanical Turk labels agreed closely with expert gold labels. The paper reports that, pooled across its tasks, about 4 non-expert annotations per item matched one expert's inter-annotator agreement ([Snow et al. 2008](https://aclanthology.org/D08-1027/); the figure of 4 is a search excerpt quoting the paper). Bound: labelling tasks with a gold standard.
- **Consent: the r/changemyview case.** University of Zurich researchers ran an AI study in r/changemyview, one of four studies in a project on AI and political polarisation. They did not tell the moderators or the commenters until data collection had ended ([Retraction Watch 2025](https://retractionwatch.com/2025/04/29/ethics-committee-ai-llm-reddit-changemyview-university-zurich/)).
  - The ethics committee had advised informing participants as much as possible and complying with platform rules. The advice was not binding.
  - The moderators said the study broke the subreddit's rule against undisclosed AI and Reddit's rule against deceptive impersonation.
  - The principal investigator received a formal warning, the researchers decided not to publish, and Reddit banned the accounts and said it was pursuing formal legal demands.
  - The detail that AI accounts posted persuasive comments, 1,783 of them between November 2024 and March 2025, appears only in a search excerpt.
- **A compliant design.** The GATE user study obtained IRB approval and paid participants about $12 per hour ([Li et al.](https://arxiv.org/abs/2310.11589)).
- **[LLM] Agents asking crowds.** No test was found of an agent putting its questions to many people.

## 17. Q15 Who benefits from framing "asking a person" as a failure of autonomy

**Finding.** No empirical study of this question was found. Two things are documented. First, the field's headline measures reward autonomous completion. Second, at least one framework treats autonomy as a design choice rather than a capability.

- **Autonomy as a design choice.** Feng et al. define five levels by the user's role: operator, collaborator, consultant, approver, observer. They argue that an agent's autonomy should be set deliberately and kept separate from its capability ([Feng, McDonald & Zhang 2025](https://arxiv.org/abs/2506.12469), abstract).
- **Headline measures reward autonomy.** METR's measure is the length of tasks agents complete autonomously with 50 % reliability. It reported that this length had doubled about every seven months since 2019 ([Kwa et al. 2025](https://arxiv.org/abs/2503.14499), abstract). Kalai et al. argue that leaderboards penalise expressions of uncertainty ([Kalai et al. 2025](https://arxiv.org/abs/2509.04664)).
- **Who benefits. Inference, not a finding:**
  - The "failure of autonomy" framing suits developers and benchmark builders whose progress measures count tasks done without a person, and users who want hands-off delegation.
  - Its costs fall on users who receive confident answers to underspecified requests (§ 13, § 15), and on the knowledge that sits only with practitioners.
  - The opposite framing, asking as a legitimate method, suits domain experts, oversight and users with vague needs.
  - Its costs fall on the people whose attention is taxed (§ 15) and on shared pools of expert time.

## 18. Test register

"People" is the primary evidence layer. Each row gives design, sample, comparison, result and bounds, or *no test found*.

| Technique or claim | Test on people | [LLM] test |
|--|--|--|
| Think in opposites (falsifying tests) | Randomised, n = 120 adults, vs no training: rule discovery 78.33 % vs 36.66 %, χ² = 22.07; opposites step not isolated (Branchini 2023) | 11 configurations, 2-4-6 task, 45 turns: improved every model; mean 42 % → 56 % (Jhaveri 2026) |
| Dual-goal reframing (DAX/MED) | Source: Gale & Ball 2006, not fetched here | Helped most thinking models, hurt some non-thinking ones (Qwen3-32B 0.33 → 0.10) (Jhaveri 2026) |
| Constraint-seeking questions | All ages ask more when alternatives are equally likely or the problem is hard (Ruggeri & Lombrozo 2015); no training trial found | ChatGPT 73.77 % constraint-seeking (search excerpt); DPO on EIG: success 56.7 % → 68.9 % (Mazzaccara 2024) |
| Score questions by EIG, keep the best | Human questions: mean 1.27 bits, best 3.61, 97 % informative (Rothe data via Grand 2024); no training trial on people found | Best of 10: 1.43–1.55 bits > human mean (Grand 2024); full Bayesian strategies: win rate vs people 8 % → 82 % (Grand 2026); BED-LLM gains, unquantified |
| Question-generation training (self-questioning) | Review of interventions: median 0.36 (standardised), 0.86 (experimenter tests) (Rosenshine 1996) | Chain of questions vs chain-of-thought: 42.8 → 45.2 % (GPT-4o-mini, DetectBench) (Why Did Apple Fall 2025) |
| Question Formulation Technique | Developer-cited dissertation RCT on writing scores only (search excerpt); no independent test found | No test found |
| Guided vs unguided discovery | Unassisted vs explicit d = −0.38; enhanced discovery d = 0.30 (Alfieri 2011); guidance d = 0.50–0.71 (Lazonder 2016) | No test found |
| Structured interview of experts | Interviews among most effective, card sort, ranking and think-aloud less (Davis 2006, preliminary); protocol analysis least efficient (Burton 1990, search excerpt) | LLM interviewer: human-level mistake rate, substantial requirement coverage, simulated stakeholders (LLMREI 2025) |
| Cognitive task analysis (incident probes) | g = 0.871 vs non-CTA training design, few studies (Tofel-Grehl & Feldon 2013) | No test found |
| Learning-progress allocation | Model fit 70.74–74.01 % best with LP; LP-driven mastery 64.29 % vs 34.98 % (post hoc) (Ten 2021) | MAGELLAN, trained LP predictor (ICML 2025); prompt version: no test found |
| Curiosity → memory | n = 16 (12 returned), recall d = 1.11 high vs low curiosity, correlational (Kang 2009) | Not applicable |
| Predict consequences before satisfying curiosity | Predicting feelings reduced clicks and raised happiness (Hsee & Ruan 2016, press report, n not given) | No test found |
| Rollback of premature commitments | No test found | Premature commitments −59.1 %, insight recall +3.6 pp vs Open Deep Research (DeepRewind 2026) |
| Coverage checks and adaptive stopping | No test found | Recommended, untested (Yu 2026) |
| Ask a clarifying question | High-quality questions improve performance and satisfaction; low- and mid-quality ones harm (Zou 2023) | Real users: GATE ≥ prompts in 6–7 of 10 settings (Li 2023); simulated user: up to +74 % (Ambig-SWE 2025) |
| Judge ambiguity or answerability before answering | Human self-knowledge F1 84.93 % (2 volunteers) as benchmark only | GPT-4 F1 75.47 % (Yin 2023); judgement present but clarification ≤ 5 % (Su & Cardie 2026) |
| Pool non-experts instead of one expert | About 4 non-expert labels ≈ 1 expert's agreement, annotation tasks (Snow 2008; figure from search excerpt) | No test found |
| Information-gap or curiosity prompt ("be curious") | Not applicable | Self-report profile only (Why Did Apple Fall 2025); goal selection unlike people's, CoT and persona help little (Molinaro 2026) |

## 19. Open questions / further work

- **Q7: no head-to-head test of question types.** No study was found comparing goal-clarifying, tacit-eliciting and challenging questions put to experts on an outcome. Burton et al. (1990) was seen only as a search excerpt of its abstract.
- **Q8: no experiment manipulates both directions.** A study that sets learning progress experimentally and, separately, manipulates curiosity with exposure held constant is missing for people and for models.
- **Q13: no tested cost rule for asking.** No study covers the cases of an absent, slow, costly or non-expert person, a question the agent could have answered alone, or an answer that contradicts the agent's sources. Ambig-SWE's simulated user is an upper bound.
- **Q14: no study of agent-run crowd questions.** Burden on respondents, answer quality and consent for agent-posed questions are unstudied. The only evidence found is an incident report.
- **Q15: no empirical work.** The section is inference from how the field measures autonomy.
- **Q4: no test of self-generated questions against context.** Whether an agent's self-generated questions grow with its context was not tested. Only clarifying questions and early termination were.
- **Q10: no quantitative LLM test of distraction.** No study measured an LLM agent being drawn to unlearnable novelty.
- **Sources not fetched.**
  - Berlyne's drive and optimal-arousal account, Kidd & Hayden (2015) and Loewenstein (1994) were not opened in full. Their content here comes through Kang et al. and Oudeyer, so Q1's question about which experiments forced the shift away from drive theory is answered only for the later shifts.
  - Bertolazzi et al. (2023), CLAMBER, Kadavath et al., FalsifyBench and Burton et al. are reported from search excerpts.
- **QFT has no independent test.** A controlled trial of QFT that measures question quality, run by someone other than its developer, would settle its status.

## 20. Sources

- Kang, M. J., Hsu, M., Krajbich, I. M., Loewenstein, G., McClure, S. M., Wang, J. T., & Camerer, C. F. (2009). The wick in the candle of learning. *Psychological Science*, 20(8). https://neuroecon.berkeley.edu/public/papers/Psychol%20Sci%202009%20Kang.pdf
- Litman, J. A. (2008). Interest and deprivation factors of epistemic curiosity. *Personality and Individual Differences*, 44, 1585–1595. https://drjlitman.net/papers/Litman-2008.pdf
- Kashdan, T. B., et al. (2018). The five-dimensional curiosity scale. *Journal of Research in Personality*, 73, 130–149. https://d101vc9winf8ln.cloudfront.net/documents/28889/original/Curiosity_study_Todd_Kashdan.pdf
- Oudeyer, P.-Y. (2018). Computational theories of curiosity-driven learning. https://arxiv.org/abs/1802.10546
- Ten, A., Kaushik, P., Oudeyer, P.-Y., & Gottlieb, J. (2021). Humans monitor learning progress in curiosity-driven exploration. *Nature Communications*, 12, 5972. https://www.nature.com/articles/s41467-021-26196-w ; full text https://europepmc.org/articles/PMC8514490
- Molinaro, G., August, D., Perszyk, D., & Collins, A. G. E. (2026). Language model goal selection differs from humans' in a self-directed learning task. https://arxiv.org/abs/2603.03295
- Why Did Apple Fall: Evaluating curiosity in large language models (2025). https://arxiv.org/abs/2510.20635
- Wade, S., & Kidd, C. (2019). The role of prior knowledge and curiosity in learning. *Psychonomic Bulletin & Review*, 26(4), 1377–1387. https://doi.org/10.3758/s13423-019-01598-6
- Kruglanski, A. W., & Webster, D. M. (1996). Motivated closing of the mind. *Psychological Review*, 103(2), 263–283. https://doi.org/10.1037/0033-295X.103.2.263
- Yu, Z., Tang, Z., Chu, X., & Han, B. (2026). Benchmarking and error analysis of deep search and deep research LLM agents. https://arxiv.org/abs/2610.29346
- Abaskohi, A., et al. (2026). DeepRewind. https://arxiv.org/abs/2609.36344
- ClarifyMT-Bench (2025). https://arxiv.org/abs/2512.21120
- Su, J., & Cardie, C. (2026). Knowing but not showing. https://arxiv.org/abs/2605.25284
- Rosenshine, B., Meister, C., & Chapman, S. (1996). Teaching students to generate questions. *Review of Educational Research*, 66, 181–221. https://doi.org/10.3102/00346543066002181
- Right Question Institute, research page (search excerpt only). https://rightquestion.org/resources/research-on-the-impact-of-student-questions-on-learning/
- Alfieri, L., Brooks, P. J., Aldrich, N. J., & Tenenbaum, H. R. (2011). Does discovery-based instruction enhance learning? *Journal of Educational Psychology*, 103(1), 1–18. https://doi.org/10.1037/a0021017
- Lazonder, A. W., & Harmsen, R. (2016). Meta-analysis of inquiry-based learning. *Review of Educational Research*, 86(3), 681–718. https://doi.org/10.3102/0034654315627366
- Ruggeri, A., & Lombrozo, T. (2015). Children adapt their questions to achieve efficient search. *Cognition*, 143, 203–216. https://doi.org/10.1016/j.cognition.2015.07.004
- Branchini et al. (2023). Training people to think in opposites facilitates the falsification process in Wason's rule discovery task. https://europepmc.org/article/PMC/PMC10219317
- Jhaveri, A. R., GX-Chen, A., Sucholutsky, I., & Choi, E. (2026). Failing to falsify. https://arxiv.org/abs/2604.02485
- FalsifyBench (2026), search excerpt only. https://arxiv.org/abs/2606.04751
- Bertolazzi, L., Mazzaccara, Merlo, F., & Bernardi, R. (2023). ChatGPT's information seeking strategy (search excerpt only). https://aclanthology.org/2023.inlg-main.11/
- Mazzaccara et al. (2024). Learning to ask informative questions. https://arxiv.org/abs/2406.17453
- Grand, G., Pepe, V., Andreas, J., & Tenenbaum, J. B. (2024). Loose LIPS sink ships. https://arxiv.org/abs/2402.19471
- Grand, G., et al. (2026). Shoot first, ask questions later? ICLR 2026. https://arxiv.org/abs/2510.20886
- Rothe, A., Lake, B. M., & Gureckis, T. M. (2017). Question asking as program generation. https://arxiv.org/abs/1711.06351
- Choudhury, D., et al. (2025). BED-LLM. https://arxiv.org/abs/2508.21184
- Davis, A., Dieste, O., Hickey, A., Juristo, N., & Moreno, A. M. (2006). Effectiveness of requirements elicitation techniques. RE 2006. https://openalex.org/works/W2108410964
- Burton, A. M., Shadbolt, N. R., Rugg, G., & Hedgecock, A. P. (1990). The efficacy of knowledge elicitation techniques (search excerpt only). https://doi.org/10.1016/S1042-8143(05)80010-X
- Tofel-Grehl, C., & Feldon, D. F. (2013). Cognitive task analysis–based training: A meta-analysis. https://doi.org/10.1177/1555343412474821
- LLMREI (2025). Automating requirements elicitation interviews with LLMs. https://arxiv.org/abs/2507.02564
- Schmidhuber, J. Formal theory of creativity, fun and intrinsic motivation (overview page). https://people.idsia.ch/~juergen/creativity.html
- Burda, Y., et al. (2018). Large-scale study of curiosity-driven learning. https://arxiv.org/abs/1808.04355
- Gaven, L., et al. (2025). MAGELLAN. ICML 2025. https://arxiv.org/abs/2502.07709
- Hsee, C. K., & Ruan, B. (2016). The Pandora effect. *Psychological Science*, 27(5). https://doi.org/10.1177/0956797616631733 ; press report https://www.sciencedaily.com/releases/2016/04/160408101933.htm
- Yin, Z., et al. (2023). Do large language models know what they don't know? https://arxiv.org/abs/2305.18153
- Kadavath, S., et al. (2022). Language models (mostly) know what they know (search excerpt only). https://arxiv.org/abs/2207.05221
- CLAMBER (2024), search excerpt only. https://arxiv.org/abs/2405.12063
- Kalai, A. T., Nachum, O., Vempala, S. S., & Zhang, E. (2025). Why language models hallucinate. https://arxiv.org/abs/2509.04664
- Vijayvargiya, S., et al. (2025). Ambig-SWE. https://arxiv.org/abs/2502.13069
- Li, B. Z., Tamkin, A., Goodman, N., & Andreas, J. (2023). Eliciting human preferences with language models. https://arxiv.org/abs/2310.11589
- Zou, J., Aliannejadi, M., Kanoulas, E., Pera, M. S., & Liu, Y. (2023). Users meet clarifying questions. *ACM TOIS*, 41(1). https://doi.org/10.1145/3524110
- Mark, G., Gudith, D., & Klocke, U. (2008). The cost of interrupted work. CHI 2008. https://doi.org/10.1145/1357054.1357072
- Snow, R., O'Connor, B., Jurafsky, D., & Ng, A. (2008). Cheap and fast — but is it good? EMNLP 2008. https://aclanthology.org/D08-1027/
- Retraction Watch (2025). AI-Reddit study leader gets warning. https://retractionwatch.com/2025/04/29/ethics-committee-ai-llm-reddit-changemyview-university-zurich/
- Feng, K. J. K., McDonald, D. W., & Zhang, A. X. (2025). Levels of autonomy for AI agents. https://arxiv.org/abs/2506.12469
- Kwa, T., et al. (2025). Measuring AI ability to complete long tasks. https://arxiv.org/abs/2503.14499

## 21. Candidate techniques

Each entry gives:
- the test on people;
- the test on language models;
- the technique as one instruction to an agent;
- the outcome that would refute its usefulness for an agent.

**1. Falsify before confirming: think in opposites**

- *People:* randomised, 120 adults, against no training. Rule discovery was 78.33 % against 36.66 %, χ²(1) = 22.07, p < .001. Training made solving slower. Bounds: the opposites step was not separated from the preceding steps, and the task is a laboratory one.
- *Language models:* eleven configurations on the 2-4-6 task. The prompt improved success for every model, and mean discovery rose from 42 % to 56 %. Gains were significant for thinking models and mixed for non-thinking ones.
- *Instruction:* "For your current hypothesis, list the properties it assumes; for each, design a test whose outcome your hypothesis predicts will be negative if that property matters, and run those tests before any test you expect to confirm it."
- *Refuted for an agent if,* on open investigative tasks at equal budget, the instruction does not raise the rate of correct final conclusions or the share of falsifying tests, or if the extra tests cost more than the errors they prevent.

**2. Score candidate questions by expected information gain and drop zero-information ones**

- *People:* no training trial. Human questions serve as the benchmark: in Battleship they averaged 1.27 bits, the best reached 3.61, and 97 % were informative. People also use constraint-seeking questions more when alternatives are many and equally likely.
- *Language models:*
  - Keeping the best of ten sampled questions lifted the mean EIG to 1.43–1.55 bits, above the human mean but below the best human questions.
  - Bayesian question selection cut zero-information questions from 14.6–18.5 % to 0.2–1.2 %.
  - Full Bayesian strategies, which also update on what answers imply and choose moves, raised a small model's win rate against people from 8 % to 82 %.
  - DPO on EIG raised success in twenty questions from 56.7 % to 68.9 %.
  - Scoring questions alone added little to play. The authors credit updating on what answers imply as the more reliable mechanism.
- *Instruction:* "Before asking (a person, a tool or a search), write three candidate questions, state for each what you would conclude from each possible answer, and ask only the one whose answers would most change what you believe; never ask what your context already settles."
- *Refuted for an agent if,* outside games where hypotheses can be listed, questions chosen this way do not reduce the number of questions or tool calls needed to reach a correct answer, compared with the agent's first question at equal budget.

**3. Ask a person one high-quality clarifying question when a missing fact would change the result**

- *People:* in a controlled user study, high-quality clarifying questions improved search performance and satisfaction, and low- and mid-quality ones harmed both. Interruptions raise stress and effort even when the work does not suffer.
- *Language models:*
  - Real users (388): LM questions matched or beat user-written prompts in 6–7 of 10 settings, at equal or lower mental demand.
  - Simulated user on underspecified coding tasks: up to 74 % better than no interaction.
  - Unprompted models ask in at most about 5 % of ambiguous cases.
- *Instruction:* "Before acting on a request, list the facts that would change your result; for each one you cannot get from sources or by computation, and only then, ask the person a single specific question that names the options you are choosing between."
- *Refuted for an agent if,* with real users, results are no better than when the agent states its assumption and proceeds, or if users rate the questions as a burden that outweighs the gain.

**4. Judge answerability and ambiguity explicitly, then act on the judgement**

- *People:* no intervention test. Human self-knowledge (F1 84.93 %, two volunteers) serves only as a benchmark.
- *Language models:* GPT-4 reached an F1 of 75.47 % on recognising unanswerable questions, and in-context examples helped. Models judge ambiguity well above chance on at least one class of question, partly through a bias toward calling queries ambiguous, yet rarely ask. Retrieved context lowers the rate of asking further.
- *Instruction:* "Before searching or answering, state whether the question is answerable from any source, whether it is ambiguous, and what you will do about each (abstain, ask, or state your assumption); if retrieved text seems to answer it, check that it answers the question as asked."
- *Refuted for an agent if* adding the explicit judgement does not raise the rate of appropriate asking or abstention, or does not lower confident wrong answers on ambiguous and unanswerable items.

**5. Allocate effort by learning progress; drop lines that produce surprise without progress**

- *People:* model fitting on 382 participants. A model with learning progress fitted best for 70.74–74.01 % of them. LP-driven participants avoided the unlearnable task more and mastered all three learnable tasks more often, 64.29 % against 34.98 %. The grouping is post hoc and the design correlational. A learning goal drew 37 % of time to the unlearnable task.
- *Language models:* a trained LP predictor (MAGELLAN, ICML 2025) let an agent master a large goal space. No prompt-only test was found.
- *Instruction:* "Keep a log of each open line of inquiry with your uncertainty after each step; continue the lines where uncertainty is falling, close those already settled, and close those where new results keep surprising you without reducing uncertainty."
- *Refuted for an agent if,* at equal budget, an agent that follows the log reaches no more correct conclusions than one that pursues lines in the order it thought of them, or if it closes lines that later prove decisive.

**6. Keep commitments reversible and check coverage before stopping**

- *People:* no test found. Need for closure, which combines urgency and permanence, describes the failure.
- *Language models:* DeepRewind blocks risky intermediate commitments and rolls back dependent conclusions. It cut premature commitments by 59.1 % and raised insight recall by 3.6 points against Open Deep Research. Coverage checks are recommended but untested. GPT-5-mini stopped prematurely on 20–75 % of deep-search tasks.
- *Instruction:* "Before accepting an intermediate conclusion, record the evidence it rests on and what would overturn it; before your final answer, check that every part of the question has evidence and revisit any conclusion whose evidence later changed."
- *Refuted for an agent if* the premature-stopping rate and final accuracy do not improve at equal budget, or if the added checks consume the budget needed to finish.

**7. Generate your own questions before answering (self-questioning, chain of questions)**

- *People:* across intervention studies, teaching students to generate questions improved comprehension of new material, with a median effect of 0.36 on standardised tests and 0.86 on experimenter tests. Generic question stems gave the largest effects (search excerpt only).
- *Language models:* chain-of-questions prompting beat chain-of-thought by 1.7–2.4 points on DetectBench and 0.7–2.1 points on Math for two closed models. It comes from one paper with no variance reported.
- *Instruction:* "Before answering, write the questions an expert in this field would ask about the problem, using stems such as 'What would happen if…', 'Why does…', 'How does this differ from…', and answer each before composing your answer."
- *Refuted for an agent if,* across tasks and models at equal tokens, chain of questions does not beat chain-of-thought, or if the gain vanishes when the comparison is matched for length.

**8. Use structured guidance, worked examples and feedback rather than unguided exploration**

- *People:* unassisted discovery lost to explicit instruction, d = −0.38 (580 comparisons). Enhanced discovery won, d = 0.30. Guidance improved inquiry activities by d = 0.66 and outcomes by d = 0.50 (72 studies).
- *Language models:* none found.
- *Instruction:* "Investigate by an explicit procedure with checkpoints (hypothesis, test, result, revision), use a worked example of a good investigation when one is available, and treat each result as feedback that decides the next step."
- *Refuted for an agent if* an agent given only an open instruction to explore performs as well on investigative tasks as one given the procedure and examples, at equal budget.

**9. Interview experts in a structured way, asking about specific cases**

- *People:* interviews, preferably structured, were among the most effective elicitation techniques, and card sorting, ranking and think-aloud were less effective (preliminary, unreplicated). Protocol analysis was the least efficient (search excerpt only). Training built on cognitive task analysis beat other training design, g = 0.871, on few studies.
- *Language models:* an LLM interviewer made about as many mistakes as human interviewers and covered a substantial share of requirements, against simulated stakeholders.
- *Instruction:* "When consulting an expert, prepare a fixed list of questions tied to your open gaps, ask about a specific recent case rather than general rules, and follow each answer with one probe for what they noticed or decided and why."
- *Refuted for an agent if,* with real experts, structured, case-based questioning elicits no more correct and usable knowledge per minute of expert time than an unstructured conversation.

**10. Predict what an answer would change before pursuing a side question**

- *People:* in a press report of Hsee and Ruan's final study, people who first predicted how they would feel clicked fewer aversive images and felt happier. The sample size is not given in the report seen.
- *Language models:* none found.
- *Instruction:* "Before following a side question, state what its answer would change in your task; if nothing, note it and move on."
- *Refuted for an agent if* the rule does not reduce budget spent on irrelevant lines, or if it prunes side questions that later prove decisive more often than it saves effort.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route researches questions 1–15 of the map's "Curiosity, question asking and consulting people" cluster as dispatched -->
<!-- COMPLETE -->
