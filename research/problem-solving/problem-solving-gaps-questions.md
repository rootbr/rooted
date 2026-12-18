# Question Map: What a problem-solving skill for an AI agent still lacks evidence for — framing and decomposition, planning by models, help seeking before asking, and gates before a question reaches a person

## Overview
| Cluster | Questions |
|--|--|
| Problem framing and decomposition by people | 8 |
| Decomposition and planning by language-model agents | 7 |
| Help seeking, self-reliance and completed staff work | 8 |
| Gates before a question reaches a person | 8 |

The map holds the questions that twelve carried research units on how an agent decides on its own (files `01` to `12` of this directory) and three earlier reports of this repository leave open. It was written by hand from those gaps and passed through no question-generation run. Each cluster report serves a skill that leads an agent from a stated problem to a choice and lets a question reach a person only when the agent cannot settle it from its own sources. A cluster report therefore ends with a section "Candidate rules": each rule as one instruction to an agent, its test and result on people, its test and result on language models, the conditions of those tests, and the outcome that would refute its usefulness for an agent.

## Questions by Dimension

### Problem framing and decomposition by people
1. Which named methods of stating and decomposing a problem — Pólya's four phases and heuristics, Kepner–Tregoe problem analysis, issue trees and the "mutually exclusive, collectively exhaustive" rule of consulting practice, hypothesis-driven problem solving, root-cause methods such as five whys and cause-and-effect diagrams, A3 and 8D reports — have a controlled comparison on the quality or success of the solution, and what did each comparison measure?
2. Do mind maps and concept maps improve problem solving, or only learning and recall? What do the meta-analyses of concept mapping measure, and is there any test in which drawing a map of a problem changed the solution reached?
3. What does the research on problem construction and problem finding (Getzels and Csikszentmihalyi; Mumford, Reiter-Palmon and colleagues) show about time or instruction spent on restating a problem before solving it: effect sizes, tasks, populations, and the conditions under which restating does not help?
4. What did Schoenfeld's studies of teaching Pólya's heuristics find about when heuristic instruction raises problem-solving success, and what role did control decisions (monitoring, abandoning an approach) play against the heuristics themselves?
5. Is there evidence that decomposing a problem into sub-questions before solving beats solving it whole, in people: in expert–novice studies, in design and engineering, in analysis of intelligence or business problems? When does decomposition hurt, for example by fixing a wrong structure early?
6. Do structured analytic techniques (analysis of competing hypotheses, key-assumptions check, premortem) have tests on the accuracy of the conclusion, and what did those tests find, including null and negative results?
7. Where the named methods have no outcome test, what do they rest on: practitioner reports, the vendor's own material, adoption figures? Who sells or certifies each method, and how does that bear on the published claims?
8. Which parts of a problem statement — the objective, the constraints, the owner of the decision, the criterion of done — have a test showing that stating them explicitly changes the result?

### Decomposition and planning by language-model agents
1. What do the tests of decomposition prompting on language models show — least-to-most prompting, decomposed prompting, plan-and-solve, self-ask, successive prompting — by task, model generation and size of effect, and do the gains hold on current models or shrink as models improve?
2. What do tree and graph search over model reasoning (Tree of Thoughts and its successors) gain over a single pass at equal token budget, and on which tasks do they fail to gain?
3. On agentic software tasks and other long tasks, is there a controlled comparison of an agent that writes a plan or a list of open questions before acting against one that acts at once? What do the ablations of planning modules in published agents show?
4. Do models decompose a task well without an instruction to do so when they have a reasoning budget, and does an instructed decomposition add anything on top of extended reasoning?
5. When does an explicit plan harm an agent: a plan that fixes a wrong decomposition, plan drift, cost of replanning? Are there measurements of how often agents follow their own plans?
6. Can a model list the assumptions its own solution rests on, and the facts it does not have? What do the tests of assumption surfacing, of detecting underspecified tasks and of "known unknowns" show, beyond what clarifying-question research already measured?
7. Which methods let a model or a robot agent ask for help at a calibrated rate — conformal prediction over options (KnowNo and its successors), selective prediction, learning to defer — and what help rate and task success did each reach against a fixed-threshold or always-ask baseline?

### Help seeking, self-reliance and completed staff work
1. What does the research on help seeking in organizations and in learning find about when people ask too early and when too late: the costs askers expect, the costs helpers bear, and the difference between asking for the answer and asking for a pointer to it (executive and instrumental help seeking)?
2. What is the staff doctrine of "completed staff work": which document first stated it, what does its text require of a subordinate before a matter goes to a superior, and which later doctrines or manuals carry it? Is there any test of its effect, or does it stand as a norm alone?
3. Which other professional norms tell a person to search before asking or to bring a recommendation with a question — escalation rules in incident response and medicine (for example SBAR), the rule to state what was tried in a support request, mission command and commander's intent — and which of them have outcome evidence?
4. What do studies of newcomers in software teams and of developer interruptions show about the cost of a question to the person asked and to the asker, and about how long developers search before they ask?
5. Is there evidence on rules that fix a time of own search before asking (for example fifteen-minute rules), or on asking with a record of what was tried: does such a rule change the number of questions, the time to an answer or the quality of the answers?
6. Which facts do people rightly ask for because no search yields them — intent, priority, tacit knowledge, authority to decide — and how does the literature on tacit knowledge and on requirements elicitation tell these from facts that a document holds?
7. What do studies of delegation and of managers' time show about subordinates who escalate decisions they could take: how common is upward delegation, what drives it (fear of blame, unclear authority), and what reduced it?
8. Is there a measured rate of questions whose answer was already written down — in help desks, mailing lists, question sites or internal chat — and how was "already answered" established?

### Gates before a question reaches a person
1. What do measurements of ticket deflection and of self-service search in help desks and customer support show: the share of questions closed by a suggested article before submission, how the share was measured, and how often a deflected person left without a correct answer?
2. What did question sites and forums measure when they showed similar questions or required evidence of prior search before posting (for example Stack Overflow's duplicate suggestions and its "show your research" norm): effect on duplicates, on answer rates, and on who stops asking?
3. How accurately can a system tell that a question is answerable from a given set of documents: what do answerability benchmarks and retrieval-augmented abstention studies report for precision and recall, and how do the errors split between a false "answerable" and a false "only a person knows"?
4. Is there a test of a second agent or a retrieval step that tries to answer an agent's question before it is put to a person, in coding agents or assistants: how many questions it removed, and how many it removed wrongly?
5. Does requiring a record of what was searched before a question is accepted change behavior, in people or in models, or does it produce a filled-in form without the search? What do studies of mandatory fields, checklists and of checklist fatigue show?
6. What is known about gaming and overblocking in gates: askers who rephrase to pass, questions about intent blocked as "searchable", and the cost when a needed question is delayed?
7. Which features of a question predict that the asker could have answered it alone — the kind of fact asked for, the presence of an accessible source, the asker's prior search — and can a script compute them without a model's judgment?
8. How should a gate treat a question when the source that might hold the answer could not be read: are there studies or norms on reporting an incomplete search beside the question?

## Frontier Questions

- Does an agent with a problem-solving procedure ask fewer avoidable questions without guessing more facts that only the person holds? No opened study measures both errors on one task set.

## Open Terrain

- Outcome tests of consulting-style problem structuring may not exist in open literature; a cluster report says so where the search finds none and names what was tried.
