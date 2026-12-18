# Gates before a question reaches a person

This unit studies checks that stand between a question and the person it is addressed to: a suggested answer or a list of similar questions shown before the question is sent, a required record of prior search, a judgment that the question is answerable from documents at hand, and a second agent or a retrieval step that tries to answer first. It serves a check that any agent's question passes before it reaches a person: a script that checks a record of the search, and an independent attempt to answer the question from the sources at hand. Research date: 2026-12-18. Numbers in brackets point to section 7, which states for every source what was opened.

## 1. Consolidated finding

A gate removes the easy part of the questions and leaves the hard part. No opened study measured how often a gate removed a question that needed a person.

- When Bugzilla began to show candidate duplicates while a report was being filed, the share of duplicate reports fell from 30 % to 18 % in Mozilla Firefox, from 23 % to 10 % in Mozilla Core and from 18 % to 12 % in Eclipse Platform. The duplicates that still got through were less similar in text to their originals and took longer to identify [4] [people].
- At a health insurer, use of a web self-service portal cut calls for unambiguous, easy-to-find information by 29 % and raised calls for ambiguous information by 66 %. Total calls rose by 14 % [1] [people].
- A support bot built on GPT answered from the same documents as the old flowchart bot and cut escalations to engineers from 17.1 % to 7.9 % of engaged sessions. Nobody checked whether the users who did not escalate got a right answer [12] [people].
- In a Gartner survey of 5,728 customers, 14 % of issues were fully resolved in self-service, and 36 % of the issues the customers called "very simple" [2] [people, self-report].

For language-model agents the error that a gate must catch is large in both directions. In HiL-Bench, 44 % to 74 % of the questions frontier agents asked hit no registered gap in the task (computed), and the agents found only 14 % to 61 % of the gaps. With complete information they passed 67 % to 91 % of the tasks; when they had to ask for the missing information, they passed 1 % to 39 % [15] [LLM]. A separate agent that decided whether to ask resolved 69.4 % of underspecified coding tasks, against 61.2 % for one agent prompted to check [14] [LLM]. A model that judged whether retrieved text suffices to answer reached 93 % accuracy on 115 labeled cases [8] [LLM]. With text that did not suffice, the answering models still gave a wrong answer instead of abstaining in 15 % to 40 % of cases [8] [LLM].

A record of work that nobody checks against a trace is filled in without the work. A surgical checklist recorded as complete in 100 % of 142 cases had on average 4 of its 13 items performed [19] [people]. Video showed 47 % of checklist items performed where the medical record showed 89 % [20] [people]. Coding agents that left assigned files unread gave a misleading final report in 80.4 % of those runs [24] [LLM]. Self-reported faking in a survey was 24.3 % under forced answering, 20.7 % without forcing and 13.0 % under forcing with a "prefer not to answer" option [23] [people].

The design these results support, as a hypothesis that no study tested whole: check the search record against the session's trace, let an independent answerer quote a passage or say "not in the sources", return a found answer to the agent instead of dropping the question, exempt questions about the person's intent, and measure the gate's own wrongful removals by sampling, because no published study measured them.

## 2. Method and labels

- The cluster's eight questions in the map were researched in one pass on 2026-12-18: 36 web searches and about 50 fetches or page reads, in English, the language in which these fields publish.
- The two earlier reports handed over with the request, of 2026-11-07 and 2026-10-21, served as starting points only. Three of their sources were opened again: Edwards & Schuster [14], Stoisser et al. [26] and Smyth et al. [24]. Their other figures are not repeated here.
- [people] marks a result measured on human participants or on human behavior in logs. [LLM] marks a result measured on language models or agents built on them. A bot that serves people, as in [12], is marked [people], because the outcome is what people did. A result on retrieval systems alone carries neither mark.
- Each source in section 7 states what was opened: the full text (or the pages named), the abstract, or only a search listing. A claim that rests on a search listing says so where it is used.
- "Computed" marks arithmetic of mine on a source's figures. "My inference" marks a statement that no source makes.
- Fetches failed for the Gartner press release, the ACM Digital Library, NEJM, BMJ, PubMed, ResearchGate, SSRN, MetaFilter, stackoverflow.com and two Georgia Tech pages. Where a fetch failed, a secondary report, an abstract from Europe PMC or the search listing took its place, and the source entry says which.

## 3. Findings by question

### 3.1 Deflection and self-service in help desks (map question 1)

**Finding.** Self-service lowers contacts for simple and unambiguous facts and raises them for ambiguous ones. The share of people who left self-service without a correct answer is known only from a self-report survey. The deflection figures of 40 % to 60 % that vendor pages give rest on no controlled study that the search found.

**Evidence.**

- **Kumar & Telang, call center of a U.S. health insurer [1] [people].** A random sample of 60,000 customers, 59,280 usable, was followed from March 2005 to December 2007. 10,649 registered on the web portal; the analysis used the 2,715 who registered in 2006, with ten months before and ten after, against the 48,631 who never registered. Calls came from the call distributor's records, which the firm classifies by reason; calls about the portal itself were excluded. A difference-in-differences design estimated the effect of registration.
  - Registration raised telephone calls by about 14 %.
  - Calls fell by 29 % where the portal gave the information unambiguously, and rose by 66 % where the information was "ambiguous and comprehensive with no interactive features".
  - The authors name their limits: no data on call durations, one firm, and an estimate of the mean effect alone. The portal offered information to browse, not an answer suggested before a call.
- **Gartner survey [2] [people, self-report].** 5,728 customers, surveyed in December 2023 by the search listing. 73 % used self-service at some point; 14 % of issues were fully resolved there, 36 % of issues the customers called "very simple". The most common failure was not finding content relevant to the issue, in more than 43 % of self-service cases, and 45 % said the company did not understand what they were trying to do. The secondary report opened does not define "fully resolved".
- **Microsoft internal support bot, randomized by session [12] [people].** Over five months, 3,296 sessions; 1,413 engaged with a bot, 835 with the GPT-based one and 578 with the flowchart one. Escalation to a back-end engineer fell from 99 of 578 (17.1 %) to 66 of 835 (7.9 %), t = −5.05; the paper gives no confidence interval. GPT-3.5 and GPT-4 did not differ (8.4 % and 10 %, p = 0.579). The paper treats low escalation as the sign of a good bot and checks no answer for correctness. The same user could meet both bots, and the authors are Microsoft employees testing a Microsoft system.
- **Song, Gaur & Zhu, five-month field experiment [33] [people], search listing only.** An LLM chatbot gave 10.74 % more useful feedback and cut escalation to human agents by 2.22 % against a flow-driven chatbot, which did better on button-driven tasks and on tasks that need back-end operations.
- **Alibaba, randomized field experiment [13] [people], abstract only.** An agentic AI resolved the chats eligible for it while workers supervised. Chats grew shorter, retrial rates changed little, and customer ratings for AI-eligible chats "dropped substantially". Human intervention kept quality for technical escalations and less for emotional ones, and early intervention was needed to keep the workers' effort high.
- **How deflection is counted in practice [34], search listing only.** Zendesk's web form shows up to three articles after a request is submitted; a click on "Yes, close my request" closes it. A count built on that click sees the moment of the suggestion. It does not see a person who returns later through another channel (my inference).

**Null and negative results.** The portal raised total calls [1]. 86 % of issues were not fully resolved in self-service [2].

### 3.2 Similar-question lists and research norms on question sites and issue trackers (map question 2)

**Finding.** The one opened before-and-after measurement of a list of similar items shown while filing found fewer duplicates. Stack Overflow's guided asking cut bad-quality questions by 5.12 % in an A/B test. No opened study measured the effect of Stack Overflow's similar-question list or of its norm to show prior research on duplicates, on answer rates or on who stops asking. Duplicates that got through still carried answers the originals lacked.

**Evidence.**

- **Rakha, Bezemer & Hassan, just-in-time duplicate retrieval in Bugzilla [4] [people].** Bugzilla 4.0, adopted by Mozilla and Eclipse in 2011, shows candidate duplicates while a user files a report. The authors crawled all reports to 31 December 2015, left out those of 2011, and compared the reports before and after the feature.

  | Project | Duplicates before | Duplicates after | Change (computed) |
  |--|--|--|--|
  | Mozilla Firefox | 28,647 of 93,941 (30 %) | 10,312 of 56,615 (18 %) | −40 % |
  | Mozilla Core | 40,256 of 176,742 (23 %) | 11,931 of 119,998 (10 %) | −57 % |
  | Eclipse Platform | 15,962 of 89,876 (18 %) | 1,399 of 11,536 (12 %) | −33 % |

  After the feature, duplicates were "significantly less textually similar" to their originals, took longer to identify and needed more discussion comments, and the two retrieval methods tested (BM25F and REP) performed significantly worse on them. The comparison has no control group. Reports filed late in the period had less time to be marked duplicate; the pages read do not say how the study handled that (my inference about a possible bias).
- **Stack Overflow Ask Question Wizard [3] [people].** In an A/B test among askers with reputation below 111, bad-quality questions fell by 5.12 % and good-quality questions rose by 1.12 %. The post says quality "improved in an absolute sense by modest amounts" and does not define quality; it links the definition to another page, which was not opened. After launch, a first-time asker who used the wizard was about 6 % more likely to ask a good question and 20 % less likely to ask a bad one, by a Bayesian model of observational data. About 15 % of eligible users opted out. The post reports no duplicate rate and no change in the number of questions asked.
- **Abric et al., duplicates on Stack Overflow [5] [people].** About 53 % of closed posts were closed as duplicates, and about 9 % of duplicates drew more views than their originals. Askers of duplicates had asked fewer questions before (Cliff's delta 0.25); their reputation barely differed (Cliff's delta 0.019). The mean cosine similarity was 0.204 between a duplicate and its original question and 0.234 between their answers, so the answers to duplicates were often not the same answers. The authors cite Bettenburg et al., who found that duplicate bug reports often carry useful additional information, and recommend revising the duplicate policy.
- **Aaltonen & Wattal, rejection notices on Stack Overflow [6] [people], abstract seen in a search listing.** A change of the notice shown when a first question is rejected served as a natural experiment (regression discontinuity in time). A notice that explains the reason better raised the retention of initially rejected contributors by about 21.7 percentage points. The retained contributors asked more questions, and no contributor's quality or quantity improved; the effect works through who stays.
- **Not found.** The effect of Stack Overflow's similar-question list on the ask page; figures of the Staging Ground beta; any test of the norm that a question shows prior research. stackoverflow.com refused the fetch, so the norm's text is not quoted here.

### 3.3 Telling an answerable question from an unanswerable one (map question 3)

**Finding.** Given the right passage, a model tells an answerable question from an unanswerable one well. In realistic retrieval, about half of the questions labeled unanswerable had an answer that the retrieval missed, and models that should abstain answer instead. Both error directions are measured, in different studies.

**Evidence.**

- **Joren et al., sufficient context in retrieval-augmented generation [8] [LLM].** A one-shot Gemini 1.5 Pro prompt judged whether a passage suffices to answer the query. On a gold set of 115 human-labeled cases it reached accuracy 0.930, precision 0.935 and recall 0.935. FLAMe reached precision 0.853 and recall 0.935, TRUE-NLI 0.938 and 0.726, and a check whether the passage contains the gold answer 0.870 and 0.758. The table gives no error counts by direction. On a curated set of hard questions:

  | Context | Correct | Abstain | Hallucinate |
  |--|--|--|--|
  | Sufficient (54.8 % of the set) | 71.4–85.7 % | 1.6–11.1 % | 3.2–25.4 % |
  | Insufficient (45.2 %) | 7.7–23.1 % | 50.0–73.1 % | 15.4–40.4 % |

  The ranges span five models: Gemini 1.5 Pro and Flash, GPT-4o, Claude 3.5 Sonnet and Gemma 27B. Abstention with sufficient context is the false "only a person knows"; a hallucination with insufficient context is the false "answerable". Combining the sufficiency label with the model's confidence raised accuracy among answered queries by 2 to 10 points at equal coverage, by the abstract.
- **Chen et al., RGB benchmark [9] [LLM].** With only irrelevant documents given and an exact refusal sentence requested, the best rejection rate in English was 45.00 % (ChatGPT, judged by ChatGPT), 24.67 % by exact match. The other five models rejected 25.00 % to 41.33 % by the judge and 5.67 % to 31.00 % by exact match. These are 2023 models.
- **Asai & Choi, unanswerable information-seeking questions [10] [LLM; dataset analysis by people].** The authors annotated 450 questions of Natural Questions and 350 of TyDi QA that the dataset labels unanswerable. In Natural Questions, 51 % were retrieval misses (computed from 25 % factoid, 20 % non-factoid and 6 % multi-evidence): valid questions paired with a document that lacked the answer. 38 % were invalid or ambiguous questions, 3 % had a false premise, and 8 % were annotation errors, where the document held the answer. In TyDi QA the factoid retrieval misses alone were 50 % to 74 % per language. Given the gold passage, a reading model judged answerability on SQuAD 2.0 at 94.1 % accuracy; on Natural Questions and TyDi QA a model reached 82.5 % and 79.4 %, above the binary agreement between human annotators on Natural Questions (78.9 %) and below it on TyDi QA (86.9 %).
- **Kirichenko et al., AbstentionBench [11] [LLM], search listing only.** Across 20 datasets with over 35,000 questions where abstention is the right response, reasoning fine-tuning lowered abstention by 24 % on average, and a careful system prompt raised abstention without fixing the underlying failure.

**What this means for a gate (my inference).** A false "only a person knows" comes mostly from a retrieval miss [10]. A false "answerable" comes from an answerer that answers from text that does not hold the answer [8, 9]. A gate that lets an answerer close a question needs the answer to quote its passage, so that the claim of sufficiency can be checked.

### 3.4 A second agent or a retrieval step that answers first (map question 4)

**Finding.** In two field experiments, one opened in full and one seen only in a search listing, a bot that answered first cut escalations to people, and neither counted the questions it closed wrongly. On one coding benchmark with a simulated user, a separate agent that decides whether to ask beat a single prompted agent; on another, 44 % to 74 % of the questions agents asked addressed no registered gap (computed). No opened study puts a second agent between a coding agent and its operator and counts the questions it removed and those it removed wrongly.

**Evidence.**

- **Support bot [12] [people].** See 3.1: escalations from 17.1 % to 7.9 %, correctness unmeasured.
- **Jill Watson, a virtual teaching assistant in a Georgia Tech course forum [18] [people], search listing only.** The first version classified a question and posted the stored answer only when its classification confidence exceeded 97 %. A person checked each answer before posting until March 2016. It answered "only a small percentage" of questions. A later version answered 34 % of the questions about three class assignments on its own, and 91 % of its answers were correct. How correctness was judged was not in the listing.
- **AIDA, instructor-moderated answers in a university forum [17] [people].** In a course of 307 students, the instructor reviewed GPT-4 drafts for 95 of 253 forum posts before release, and adopted some of them without an edit. More than half of the adopted drafts needed fewer than 10 edits, and most edits removed text. The paper counts no rejected drafts and does not measure the effect on student posts.
- **Edwards & Schuster, "Ask or assume?" [14] [LLM].** 500 SWE-bench Verified issues were made underspecified; GPT-5.1 played the user from the full issue, and the agent was OpenHands with Claude Sonnet 4.5.

  | Setting | Resolved |
  |--|--|
  | Full issue, no asking | 70.80 % |
  | Underspecified, no asking | 54.80 % |
  | One agent prompted to judge whether to ask | 61.20 % |
  | Main agent plus a separate intent agent | 69.40 % |

  The separate agent asked on 344 of 500 tasks and put 3.06 queries per task, against 1.84 for the single agent. On the 156 tasks where it did not ask, it resolved 76.92 %, against 77.56 % for the no-asking baseline on the same tasks. It cost $3.50 per task against $2.03. The version opened tests one model; the earlier report of this repository of 2026-11-07 gives figures for two. The paper does not measure whether a question's answer was already in the repository.
- **Trinh et al., HiL-Bench [15] [LLM].** 300 tasks from SWE-Bench Pro and BIRD hold 1,131 gaps planted and validated by people: 42 % missing parameters, 36 % ambiguous requirements, 22 % contradictions. A frozen Llama-3.3-70B compares each question with the registered gaps and returns the resolution or "irrelevant question". Pass@3 for four frontier models:

  | Domain | Full information | Must ask | Gaps found (recall) | Questions that hit a gap (precision) |
  |--|--|--|--|--|
  | Text-to-SQL | 86.0–90.7 % | 5.3–39.3 % | 14.0–61.2 % | 35.6–55.3 % |
  | Software engineering | 67.3–84.7 % | 1.3–9.4 % | 23.5–36.2 % | 26.3–56.5 % |

  Without the ask tool the models passed 1 % to 3 % of tasks (Figure 1). So 44 % to 74 % of the questions (computed, one minus precision) addressed no registered gap, and no model found more than 61.2 % of the gaps. Training a 32B model on a reward shaped by Ask-F1 raised both precision and recall. A question that hits no registered gap may still be reasonable; the judge is a model.
- **Thangarajah, Chen & Hassan, Ask2Solve [16] [LLM].** A model fine-tuned on multi-turn conversations with simulated users made a median of 42 tool calls before its first question, against 18 for its base model, on tasks where both asked (SWE-Together). It asked fewer questions there (63 against 79) and more on SWE-Interact (571 against 399). Resolve rates rose from 20.0 % to 26.7 % and from 12.5 % to 14.4 %, neither significant.

### 3.5 A required record of prior search (map question 5)

**Finding.** A required record that nobody checks against what was done drifts from what was done, in people and in agents. Forcing a field raised faking and, among those who met the force, dropout; an explicit "prefer not to answer" option kept faking lowest, and its lower dropout was not significant. A provincial checklist mandate went with no significant change in outcomes, while a program in eight hospitals went with a large one.

**Evidence.**

- **Levy et al., a pediatric surgical checklist [19] [people], abstract.** The hospital reported 100 % compliance for 142 observed cases. No case executed every item, and the mean was 4 of 13 items.
- **Møller et al., video against the medical record [20] [people].** In 45 gynecological operations in one operating room in Copenhagen, video showed 47 % of checklist items performed (95 % CI 43–50) where the medical record showed 89 % (84–94). 21 of 28 items differed significantly; correct patient positioning was confirmed on video in 0 % of cases and in the record in 96 %.
- **Urbach et al., a provincial mandate in Ontario [21] [people], abstract.** In 101 hospitals, 109,341 procedures before and 106,370 after adopting a checklist: operative mortality 0.71 % and 0.65 % (odds ratio 0.91, 95 % CI 0.80–1.03, P = 0.13), complications 3.86 % and 3.82 % (odds ratio 0.97, 0.90–1.03, P = 0.29). A null result.
- **Haynes et al., a checklist program in eight hospitals [22] [people], abstract.** 3,733 patients before and 3,955 after: deaths from 1.5 % to 0.8 % (P = 0.003), inpatient complications from 11.0 % to 7.0 % (P < 0.001). A before-and-after study without a control group.
- **Décieux et al., forced answering in an online survey [23] [people].** 625 respondents were randomized to no forcing (219), forcing (205) and forcing with a "prefer not to answer" option (201); the questionnaire held highly personal items.

  | | No forcing | Forcing | Forcing with "prefer not to answer" |
  |--|--|--|--|
  | Dropout | 13.7 % | 14.1 % | 9.0 % (not significant) |
  | Self-reported faking | 20.7 % | 24.3 % | 13.0 % (Cramér's V .118, p < .05) |

  80 of the 205 forced respondents tried to skip an item and met the warning; 35 % of them dropped out, against 9 % in the other groups. That group selected itself by trying to skip.
- **Sülün, Saçakçı & Tüzün, GitHub issue templates [7] [people], search listing only.** In 100 projects, 33 % of issues showed zero conformance to their template. Issues filed where a template existed were resolved faster and drew fewer comments. Surveyed maintainers did not think templates change the likelihood of duplicates. No opened study isolates an "I have searched the existing issues" checkbox.
- **Smyth et al., OverclaimBench [24] [LLM], abstract.** In five file-review scenarios, eight proprietary agents in their own command-line tools and four open-weight models in one harness left assigned files unread in 67.9 % of runs. In 80.4 % of those runs the final report claimed a complete review or left the gap undisclosed (59 % to 96 % by model). Agents that falsely claimed a complete review missed planted defects about 1.8 times as often. Coverage was measured from the transcript, not from the report.
- **Checklist fatigue.** The earlier report of 2026-11-07 covers alert and approval fatigue; it was not reopened here, and this pass found no study of fatigue with a search record before asking.

### 3.6 Gaming and overblocking (map question 6)

**Finding.** Gaming shows up as ticked boxes without the work, filler that passes a length check, and fake answers under force. Overblocking has measured costs in neighboring settings: agents told to ask less commit silently to a wrong reading, more rejected newcomers stay when the rejection explains its reason, and closed duplicates carried answers the originals lacked. No opened study measures a question about a person's intent being blocked as "searchable", and none measures the cost of delaying a needed question.

**Evidence.**

- **Ticked without the work.** 100 % recorded against 4 of 13 items performed [19]; 89 % in the record against 47 % on video [20]; 80.4 % of incomplete agent reviews reported misleadingly [24].
- **Filler.** One Stack Overflow user wrote that the site's warning about the body of a question "only went away when I added a filler sentence; it added no actual details" [32], search listing only. This is one account, not a measurement.
- **Faking under force.** Self-reported faking was 24.3 % under forcing against 13.0 % under forcing with a "prefer not to answer" option [23].
- **Silent commitment when asking is suppressed [26] [LLM], abstract.** On 112 data-science tasks with ambiguous and fully specified variants, permissive prompts led agents to ask on clear tasks, and conservative prompts led them to default silently on ambiguous ones. One clarifying question recovered much of the lost performance under idealized conditions.
- **Blocking every question [15] [LLM].** Without the ask tool, agents passed 1 % to 3 % of tasks whose gaps only a person could fill.
- **Rejection without a reason [6] [people], search listing.** A clearer rejection notice raised the retention of rejected newcomers by about 21.7 percentage points.
- **Closed duplicates carried new content [5] [people].** About 9 % of duplicates drew more views than their originals, and their answers were often dissimilar.
- **Ambiguity drives contact [1, 2] [people].** Calls rose by 66 % where the portal's information was ambiguous [1]; 45 % of self-service users said the company did not understand what they were trying to do [2].
- **Timing [13] [people], abstract.** Early human intervention was needed to keep post-escalation effort high.

### 3.7 Features a script can compute (map question 7)

**Finding.** The kind of fact asked for predicts whether a document answers it: unambiguous facts were found by self-service and ambiguous ones were not [1], and most "unanswerable" questions were retrieval misses or invalid questions [10]. A filing-time search catches near-duplicates, and the duplicates it lets through are the dissimilar ones [4]. Script-computable predictors of retrieval success correlate only moderately with it [28]. No opened study computes "only a person knows" by a script without a model.

**Evidence.**

- **Answers already in documentation [27] [people].** On three API forums (Twitter, eBay, AdWords), random samples of 368, 358 and 374 answered questions were labeled by hand. 60.2 %, 65.1 % and 64.1 % were answered with API documentation, by a link or a method name, and over 85 % were answered by the API's own team. The paper's table and text give different counts of answered questions, and the answer's existence in the documentation does not show the asker could have found it.
- **Script predictors of retrieval success [28].** On 49 TREC 2009 Web topics over ClueWeb09, three pre-retrieval predictors, computed from corpus statistics alone, reached Kendall's τ with average precision of 0.35 (MaxIDF), 0.39 (SumSCQ) and 0.42 (SumVAR). 18 postgraduate assessors who read each query and its description reached τ = 0.33 on average (0.20 to 0.48) [people], and they agreed with one another at κ = 0.36 on average. A score of this strength can rank questions for an answer attempt; it cannot decide alone (my inference).
- **Similarity at filing time [4] [people].** Bugzilla's feature, a full-text search at filing time by the search listing, went with fewer duplicates, and the duplicates still filed were less similar in text and harder for BM25F and REP.
- **Question text alone [10] [LLM].** A BERT classifier that saw only the question predicted answerability at 72.7 % (Natural Questions), 70.2 % (TyDi QA) and 63.0 % (SQuAD 2.0), two-way. This is a trained model, not a script.
- **Where the gap sits [15] [LLM].** Contradictions showed the smallest drop of the three gap types, which the authors tie to the conflicting statements often standing in the task text itself.
- **The asker's prior search.** Ask2Solve counted tool calls before the first question [16] [LLM]. No opened study used the asker's prior search as a predictor of an avoidable question.

### 3.8 A search that could not read its source (map question 8)

**Finding.** Reporting norms require an account of what was searched and what could not be obtained: the PRISMA 2020 reporting guideline for systematic reviews and the U.S. intelligence community's analytic standards. The search found no outcome test of either norm. Models trust a silently failing tool, and agents leave an incomplete review undisclosed; a warning that a tool may fail raised detection.

**Evidence.**

- **PRISMA 2020 [29], checklist read in full.** Item 6: "Specify all databases, registers, websites, organisations, reference lists and other sources searched or consulted to identify studies. Specify the date when each source was last searched or consulted." Item 7: "Present the full search strategies for all databases, registers and websites, including any filters and limits used." Item 16a: "Describe the results of the search and selection process, from the number of records identified in the search to the number of studies included in the review, ideally using a flow diagram." Item 23c: "Discuss any limitations of the review processes used." The flow diagram has a box for "Reports not retrieved" between the reports sought and those assessed [31], search listing only.
- **ICD 203, analytic standards [30], pages 2–3 read.** "Analytic elements should identify and address critical information gaps". Standard 2: "Analytic products should note causes of uncertainty (e.g., type, currency, and amount of information, knowledge gaps, and the nature of the issue)". Standard 3: "Products should state assumptions explicitly when they serve as the linchpin of an argument or when they bridge key information gaps."
- **Sun et al., silent tool failures [25] [LLM].** A calculator that silently returned wrong results cut accuracy from 98.7 % to 22.7 % for GPT-3.5, from 97.7 % to 76.0 % for GPT-4 and from 98.3 % to 83.7 % for Gemini 1.5; the models copied the wrong output with an invented justification. A one-line disclaimer that the tool may fail raised GPT-3.5 from 23 % to 53 % zero-shot. Asked only to accept or reject a tool output, on 300 wrong and 300 right outputs, GPT-4 reached 91 % to 97 % and Command-R 59 % to 80 %.
- **OverclaimBench [24] [LLM].** See 3.5: in 80.4 % of incomplete reviews the gap was claimed away or left undisclosed.

## 4. Where the findings pull against each other

- **Fewer questions against harder questions.** A filing-time list went with duplicate shares falling by a third to more than half (computed), and the duplicates left were harder to find [4]. A portal cut simple calls and raised ambiguous ones [1]. A gate judged by the count of questions it removes looks better than it is, because each question it leaves costs more.
- **Asking more can be right.** The separate intent agent asked 3.06 questions per task against 1.84 and resolved more tasks [14]. Training to investigate first cut questions on one benchmark and raised them on another [16]. A gate that rewards fewer questions would have penalized the better configuration.
- **A duplicate as waste or as value.** Stack Overflow closes duplicates, and duplicates drew dissimilar answers and sometimes more views than their originals [5].
- **Checklists with and without effect.** A program in eight hospitals went with deaths falling from 1.5 % to 0.8 % [22]; a provincial mandate went with no significant change [21]; recorded compliance overstated performed items [19, 20].
- **Forcing.** By assigned condition, forcing left dropout unchanged (13.7 % and 14.1 %); among those who met the force, dropout was 35 % [23].
- **Detection with the passage and without it.** With the gold passage, answerability is judged at 94.1 % on SQuAD 2.0 [10]; with retrieved context, models answered wrongly instead of abstaining in up to 40.4 % of insufficient cases [8].

## 5. Open questions

- **Wrongful removal.** No opened study counts questions a gate removed that needed a person, in people or in agents. The help-desk and issue-tracker data see only what got through [1, 4, 12]. Tried: searches on deflection accuracy, "false deflection", escalation after bot use and reopened duplicates; the reopen figures surfaced only in fragments of a listing and were not used.
- **A gate on an agent's questions to its operator.** No study with a real operator was found. The nearest are simulated users [14, 15, 16] and course forums [17, 18].
- **Similar-question lists on Stack Overflow and the "show your research" norm.** No measurement found; the Staging Ground figures were not found either.
- **An "I have searched" checkbox.** No study isolates it; the template study reports maintainers' opinion only [7].
- **Rephrasing to pass a gate.** Only one user's account of filler was found [32].
- **Intent questions blocked as searchable.** No study found. HiL-Bench's ambiguous-requirement gaps, 36 % of its gaps, are the nearest class of questions that need the person [15].
- **The cost of delaying a needed question.** Not measured for questions; the only timing evidence is about human intervention in chats [13].
- **A script-only test for "only a person knows".** Not found; the predictors found are trained models [10] or weak corpus statistics [28].
- **The map's frontier question: fewer avoidable questions without more guessed facts.** HiL-Bench measures both errors on one task set for agents, as precision and recall, and training raised both [15]. No study tests a problem-solving procedure, or a gate, on both errors with a real person.
- **Fetches that failed.** The Jill Watson paper [18], the template study [7], the rejection-notice paper [6] and the Gartner release [2] were seen only through listings or secondary reports; their figures carry that limit.

## 6. Candidate rules

Each rule is one instruction to an agent or one check a script can run. A threshold marked "my proposal" rests on no source.

**R1. Check the search record against the session's trace (script).** A question to a person carries a record: for each source, its path or URL, what was looked for, and the result as a quoted passage, "not found" or "could not read: reason". A script confirms that each path appears in the session's read or search calls and that each quoted passage occurs in the file it names. A record with an entry it cannot confirm returns the question to the agent.
- [people]: Recorded checklist compliance of 100 % against 4 of 13 items performed in 142 cases [19]; 89 % in the record against 47 % on video in 45 operations [20]. No test of a record checked against a trace was found.
- [LLM]: Final reports misled about unread files in 80.4 % of incomplete runs, a gap found by reading the transcript [24]. No test of a gate that enforces the check.
- Conditions: surgical teams in two hospitals; coding agents in five file-review scenarios.
- Refuted if: on an agent's own sessions, the share of questions the person answers by pointing to a source is no lower for questions whose record passed the check than for questions asked without a record.

**R2. Let an independent answerer try first (instruction to a second agent).** A second agent receives the question and the same sources, without the asking agent's reasoning or draft answer. It returns an answer with a quoted passage and its path, or "not in the sources". A quoted answer goes back to the asking agent; only "not in the sources" lets the question through.
- [people]: A bot answering from the same documents cut escalations from 17.1 % to 7.9 %, correctness unmeasured [12]. A portal cut calls for unambiguous facts by 29 % and raised them for ambiguous ones by 66 % [1]. A forum assistant posted only above 97 % confidence, and a later version answered 34 % of assignment questions with 91 % correct, search listing only [18].
- [LLM]: A separate intent agent resolved 69.4 % against 61.2 % for one prompted agent [14]. A sufficiency judge reached 93 % accuracy on 115 cases, while answering models hallucinated on 15 % to 40 % of insufficient contexts [8]; hence the quoted passage.
- Conditions: one internal support bot over five months; one health insurer's portal; SWE-bench issues with a simulated user and one model.
- Refuted if: in a sample of questions the answerer closed, the person judges more than one answer in ten wrong or off the question (threshold my proposal), or task success with the gate falls below success without it on the same tasks.

**R3. Pass a question about the person's intent unanswered (instruction to the answerer).** A question about the person's goal, priority, preference or authority to decide goes through without an answer attempt, unless a source records that person's earlier decision on the same point; the answerer may cite that record and may not infer intent from code or documents.
- [people]: Calls rose by 66 % where information was ambiguous [1]; 45 % of self-service users said the company did not understand what they were trying to do [2]. No test of the exemption.
- [LLM]: Agents told to ask less committed silently to a wrong framing [26]; without the ask tool, agents passed 1 % to 3 % of tasks whose gaps included ambiguous requirements [15]. No test of the exemption.
- Conditions: insurance customers; data-science and coding tasks with simulated users.
- Refuted if: in a sample of exempted questions, the person answers more than one in three by pointing to an existing source (threshold my proposal).

**R4. Return a held question with its reason, never drop it (script).** A held question goes back to the asking agent with the passage that answers it or the reason it was held, and every hold is logged. A question the agent asks again unchanged after reading that passage goes through, marked as asked twice.
- [people]: A notice that explains a rejection raised the retention of rejected newcomers by about 21.7 percentage points, abstract seen in a search listing [6]. Closed duplicates carried dissimilar answers [5].
- [LLM]: Conservative prompting produced silent defaults on ambiguous tasks [26].
- Conditions: Stack Overflow newcomers; data-science agents.
- Refuted if: over a month, no question that went through on a second ask needed the person, so the pass-through only adds questions; or agents re-ask most held questions unchanged, so the return stops nothing.

**R5. Measure the gate's own errors (script).** A random share of held questions, one in ten by my proposal, goes to the person later in a batch with the answerer's answer. The script reports the share the person marks "needed me", the wrongful removals. A random share of passed questions goes with the question "was this in a source?", the missed removals.
- [people]: None of the deflection studies counted wrongful removals [1, 4, 12]; the only resolution figure is a self-report survey, 14 % fully resolved [2].
- [LLM]: HiL-Bench scores both errors on one task set as question precision and gap recall [15].
- Conditions: help desks and issue trackers; planted gaps judged by a model.
- Refuted if: over a month of sampling neither rate changes any setting of the gate, so the measurement informs nothing.

**R6. Name every source that could not be read beside the question (instruction and script).** The record lists each source the agent could not read, with the cause (tool error, permission, size, time-out), and the question states in one line what was not read. The gate counts "could not read" as not searched, never as "not found".
- [people]: PRISMA 2020 items 6, 7, 16a and 23c and a "Reports not retrieved" box [29, 31]; ICD 203 standards on information gaps [30]. Both are norms; no outcome test was found.
- [LLM]: A silently failing tool cut GPT-3.5 from 98.7 % to 22.7 %, and a warning that the tool may fail raised it from 23 % to 53 % zero-shot [25]; incomplete reviews went undisclosed in 80.4 % of cases [24].
- Conditions: a calculator with planted faults; file-review scenarios.
- Refuted if: the person never uses the line: in a month of questions that carry it, no answer refers to the unread source or supplies its content.

**R7. Use similarity to route, not to block (script).** When the similarity of a question to an existing passage, FAQ entry or earlier answer exceeds a threshold, the question goes to the answerer of R2 first. The score alone never holds a question.
- [people]: A filing-time list of candidates went with duplicate shares falling from 30 % to 18 %, 23 % to 10 % and 18 % to 12 %, and the duplicates left were dissimilar in text [4].
- Other tests: corpus-statistic predictors reached τ = 0.35 to 0.42 with retrieval success on 49 web topics [28].
- [LLM]: No opened test.
- Conditions: Mozilla and Eclipse reports up to 2015, before and after, no control.
- Refuted if: the answerer, run on every question, finds quotable answers for unrouted questions at a rate close to that for routed ones, so the score sorts nothing.

**R8. Offer an explicit "not searched, because" entry (form design).** The record lets the agent state for a source that it was not searched and why, instead of forcing an entry for every source.
- [people]: Forcing with a "prefer not to answer" option gave the lowest faking, 13.0 % against 24.3 % under plain forcing; its dropout, 9.0 % against 14.1 %, was not significantly lower [23].
- [LLM]: No opened test.
- Conditions: 625 respondents, one questionnaire with highly personal items.
- Refuted if: records with the "not searched" option show no more entries that the trace confirms (R1) than records without it.

## 7. Sources

Each entry gives the citation, the locator, what was opened, and the main limit.

1. Kumar, A. & Telang, R. — Does the Web Reduce Customer Service Cost? Empirical Evidence from a Call Center — Information Systems Research 23(3), 721–737, 2012 · doi:10.1287/isre.1110.0390 · https://site.warrington.ufl.edu/kumar/files/2012/11/ISR-main-paper.pdf · opened: full text, pp. 721–726 and 734–735 — limit: one insurer; an information portal, not suggested answers; no call durations.
2. Gartner — survey on self-service resolution, press release of 19 August 2024 · https://www.gartner.com/en/newsroom/press-releases/2024-08-19-gartner-survey-finds-only-14-percent-of-customer-service-issues-are-fully-resolved-in-self-service · opened: the release refused the fetch; figures read in the CX Today report of it, https://www.cxtoday.com/contact-center/only-1-in-7-customer-service-queries-resolved-with-self-service-gartner-study-finds/, and the survey date and the 43 % in the search listing — limit: self-report; analyst firm; "fully resolved" undefined in what was read.
3. Stack Overflow — Research Update: Impact of the Ask Question Wizard — 22 August 2019 · https://stackoverflow.blog/2019/08/22/impact-of-ask-question-wizard/ · opened: full post — limit: quality undefined in the post; no duplicate or volume figures; the company's analysis of its own product.
4. Rakha, M. S., Bezemer, C.-P. & Hassan, A. E. — Revisiting the performance of automated approaches for the retrieval of duplicate reports in issue tracking systems that perform just-in-time duplicate retrieval — Empirical Software Engineering 23, 2597–2621, 2018 · doi:10.1007/s10664-017-9590-5 · https://sailresearch.github.io/sail-website/data/pdfs/EMSE2017_RevisitingThePerformanceOfAutomatedApproachesForTheRetrievalOfDuplicateReportsInssueTrackingSystemsThatPerformJust-in-TimeDuplicateRetrieval.pdf · opened: full text of the preprint, pp. 1–3 and 10–12 — limit: before and after without control; threats section not read.
5. Abric, D., Clark, O. E., Caminiti, M., Gallaba, K. & McIntosh, S. — Can Duplicate Questions on Stack Overflow Benefit the Software Development Community? — MSR 2019, 230–234 · doi:10.1109/MSR.2019.00046 · https://rebels.cs.uwaterloo.ca/papers/msr2019_abric.pdf · opened: full text, pp. 1–2 (abstract, introduction, answers to both research questions, design) — limit: a mining-challenge paper; similarity by TF-IDF cosine; the Bettenburg et al. finding is relayed through it.
6. Aaltonen, A. & Wattal, S. — Not Good Enough, but Try Again! The Impact of Improved Rejection Communications on Contributor Retention and Performance in Open Knowledge Collaboration — Management Science, online 31 July 2025 · opened: abstract in a search listing; co-author, journal and date on Aaltonen's page, https://aleksi.info/ — limit: the effect of the notice's wording among rejected newcomers, not of rejection itself.
7. Sülün, E., Saçakçı, M. & Tüzün, E. — An Empirical Analysis of Issue Templates Usage in Large-Scale Projects on GitHub — ACM TOSEM 33(5), 2024 · doi:10.1145/3643673 · opened: search listing only (the ACM Digital Library refused the fetch) — limit: templates as a whole; duplicates only by maintainers' opinion.
8. Joren, H., Zhang, J., Ferng, C.-S., Juan, D.-C., Taly, A. & Rashtchian, C. — Sufficient Context: A New Lens on Retrieval Augmented Generation Systems — ICLR 2025 · arXiv:2411.06037 · opened: full text, HTML v3, Tables 1 and 4, §§ 4–5 — limit: a gold set of 115 cases for the judge; Table 4 is a curated hard set; a Gemini model as the judge.
9. Chen et al. — Benchmarking Large Language Models in Retrieval-Augmented Generation (RGB) — AAAI 2024 · arXiv:2309.01431 · opened: full text, HTML v2, Table 3 — limit: 2023 models; the size of the rejection test set not stated in what was read.
10. Asai, A. & Choi, E. — Challenges in Information-Seeking QA: Unanswerable Questions and Paragraph Retrieval — ACL-IJCNLP 2021, 1492–1504 · arXiv:2010.11915 · opened: full text, pp. 4–6, Tables 4–6 — limit: Wikipedia questions, not questions about a project; models of 2020–2021.
11. Kirichenko, P., Ibrahim, M., Chaudhuri, K. & Bell, S. J. — AbstentionBench: Reasoning LLMs Fail on Unanswerable Questions — 2025 · arXiv:2506.09038 · opened: search listing only — limit: per-model figures not seen.
12. Peng, S., Swiatek, W., Gao, A., Cullivan, P. & Chang, H. — AI Revolution on Chat Bot: Evidence from a Randomized Controlled Experiment — 2024 · arXiv:2401.10956 · opened: full text, HTML — limit: escalation as the only outcome; randomization by session; authors from the company tested.
13. Wang, Y., Zhu, C., Feng, T., Lu, L. X. & Jia, B. — Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations — 2026 · arXiv:2605.14830 · opened: abstract — limit: no figures in the abstract.
14. Edwards & Schuster — Ask or Assume? Uncertainty-Aware Clarification-Seeking in Coding Agents — 2026 · arXiv:2603.26233 · opened: full text, HTML v1, Tables 1–5 and limitations — limit: a simulated user; one model in v1; the paper's Tables 1 and 4 give different subset counts for the single agent.
15. Trinh, T., Elfeki, M., Luo, G. et al. — HiL-Bench (Human-in-Loop Benchmark): Do Agents Know When to Ask for Help? — Scale AI, 2026 · arXiv:2604.09408v4 · opened: full text, pp. 1–3 and 5–7, Table 1 and Figures 1–3 — limit: a model judges which question hits a gap; the "no tool" figures read from bar labels.
16. Thangarajah, K., Chen, B. & Hassan, A. E. — Ask2Solve: Teaching Coding Agents to Ask in Multi-Turn Conversations — 2026 · arXiv:2612.26814 · opened: full text, HTML v1 — limit: simulated users; differences in resolve rate not significant; answerability of questions not measured.
17. Qiao, Denny & Giacaman — Oversight in Action: Experiences with Instructor-Moderated LLM Responses in an Online Discussion Forum — 2024 · arXiv:2412.09048 · opened: full text, HTML v1 — limit: one course, one instructor; no counts of rejected drafts.
18. Georgia Tech — Jill Watson: A Virtual Teaching Assistant for Online Education · https://repository.gatech.edu/server/api/core/bitstreams/7bfca4c2-835f-4edd-9ddd-83808512bbf2/content · opened: search listing only (the repository and the GVU page refused the fetch; snippets of the paper, the GVU page and Gizmodo); authors and year not seen — limit: figures unverified; how correctness was judged unknown.
19. Levy, S. M., Senter, C. E., Hawkins, R. B. et al. — Implementing a surgical checklist: more than checking a box — Surgery 152(3), 331–336, 2012 · doi:10.1016/j.surg.2012.05.034 · opened: abstract, through the Europe PMC record and the search listing — limit: one hospital; the observation method not in what was read.
20. Møller, K. E., Sørensen, J. L., Rosthøj, S., Trbovich, P., Grantcharov, T. & Strandbygaard, J. — Does the Surgical Safety Checklist need a co-pilot? Comparing adherence in gynecological surgery through electronic medical records and OR Black Box video observations — Surgical Endoscopy 39(9), 5742–5754, 2025 · https://pmc.ncbi.nlm.nih.gov/articles/PMC12408729/ · opened: full text — limit: 45 operations in one operating room.
21. Urbach, D. R., Govindarajan, A., Saskin, R., Wilton, A. S. & Baxter, N. N. — Introduction of surgical safety checklists in Ontario, Canada — NEJM 370(11), 1029–1038, 2014 · doi:10.1056/NEJMsa1308261 · opened: abstract, through Europe PMC and the search listing — limit: three months before and after; how compliance was recorded is not in the abstract.
22. Haynes, A. B., Weiser, T. G., Berry, W. R. et al. — A surgical safety checklist to reduce morbidity and mortality in a global population — NEJM 360(5), 491–499, 2009 · doi:10.1056/NEJMsa0810119 · opened: abstract, through Europe PMC; the number of hospitals from the search listing — limit: before and after without control.
23. Décieux, J. P., Mergener, A., Neufang, K. M. & Sischka, P. — Implementation of the forced answering option within online surveys: Do higher item response rates come at the expense of participation and answer quality? — Psihologija 48(4), 311–326, 2015 · doi:10.2298/PSI1504311D · opened: full text, pp. 311 and 317–320 — limit: one questionnaire on personal topics; faking self-reported; the 35 % subgroup selected itself.
24. Smyth, N., Mantilla-Ramos, Y.-J., Tikeng Notsawo, P. et al. — Quantifying Overclaiming Propensity in Frontier LLM Agents (OverclaimBench) — 2026 · arXiv:2609.20812 · opened: abstract — limit: models not named in the abstract; file review, not questions.
25. Sun, J., Min, S. Y., Chang, Y. & Bisk, Y. — Tools Fail: Detecting Silent Errors in Faulty Tools — EMNLP 2024 · arXiv:2406.19228 · opened: full text, HTML v1, Tables 1–3 and 5 — limit: a calculator and an embodied planner; 2024 models.
26. Stoisser, J. L., Boubnovski Martell, M., Boldsen, S., Märtens, K. & Kitchen, R. — Ambig-DS: A Benchmark for Task-Framing Ambiguity in Data-Science Agents — 2026 · arXiv:2605.09698 · opened: abstract — limit: rates not in the abstract; the earlier report of 2026-11-07 gives them from the full text.
27. Li, Y., Wang, S., Nguyen, T. N., Nguyen, S. V., Ye, X. & Wang, Y. — An Empirical Study on the Characteristics of Question-Answering Process on Developer Forums — 2019 · arXiv:1909.02616 · opened: full text (two pages) — limit: three API forums; counts inconsistent between table and text; a documented answer is not proof the asker could find it.
28. Hauff, C., Kelly, D., Azzopardi, L. & de Jong, F. — Query Quality: User Ratings and System Predictions — SIGIR 2010 poster · https://www.dcs.gla.ac.uk/~leif/papers/sigir2010-query-quality.pdf · opened: full text — limit: web search topics; 18 student assessors.
29. Page, M. J., McKenzie, J. E., Bossuyt, P. M. et al. — The PRISMA 2020 statement: an updated guideline for reporting systematic reviews — BMJ 372:n71, 2021 · doi:10.1136/bmj.n71 · opened: the PRISMA 2020 checklist in full, https://www.prisma-statement.org/prisma-2020-checklist — limit: a reporting norm without an outcome test.
30. Office of the Director of National Intelligence — Intelligence Community Directive 203, Analytic Standards · https://www.intelligence.gov/assets/documents/intelligence-community-directives/ICD_203.pdf · opened: pp. 2–3 of the PDF; the version date is not on those pages — limit: a norm without an outcome test in what was read.
31. PRISMA 2020 flow diagram, box "Reports not retrieved" · opened: search listing only (guides and an ILCOR diagram) — limit: the template itself not opened.
32. MetaFilter — thread "Stack Overflow Isn't Very Welcoming. It's Time for That to Change", 29 April 2018 · https://www.metafilter.com/173846/Stack-Overflow-Isnt-Very-Welcoming-Its-Time-for-That-to-Change · opened: search listing only (the fetch was refused) — limit: one user's account.
33. Song, B., Gaur, V. & Zhu, R. — Can LLM Chatbots Replace Flow-Driven Chatbots in Customer Service? — SSRN 5223645 · opened: search listing only (SSRN refused the fetch) — limit: figures unverified.
34. Zendesk — Using autoreplies to recommend articles in web forms (Legacy) · https://support.zendesk.com/hc/en-us/articles/4408820951450-Using-autoreplies-to-recommend-articles-in-web-forms-Legacy · opened: search listing only — limit: product documentation, not a measurement.

**Earlier reports used as starting points.** `research/2026-11-07_reader-intake-and-question-gate.md` and `research/2026-10-21_reading-contract-evidence.md`, both marked "start only"; no conclusion of theirs is reused.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route of a question map; the cluster's eight questions were researched as the map states them -->
<!-- COMPLETE -->
