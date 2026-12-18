# Solving a problem and searching before asking, for agent skills: what the evidence supports

For a skill that leads an agent from a stated problem to a choice, the evidence supports a few single moves with measured effects, not a packaged method: write the goal and the objectives, list candidate answers before gathering evidence, compare at least two options, keep a written plan and change it when an observation contradicts it, decompose only where each part can be looked up or tested, and treat every tree of causes as incomplete. For a skill that lets a question reach a person only after search, it supports sorting questions by what they ask for: a fact that a source can hold goes to a search and to an independent answerer that must quote a passage, a question about the person's intent, priorities or authority goes through early, and a script checks the record of the search against the session's trace. Neither skill has been tested whole, and no opened study measures whether such an agent asks fewer avoidable questions without guessing more of what only the person knows; language-model agents err in both directions, and a gate judged by the questions it removes looks better than it is. A person who receives the questions is not thereby a check on the agent, because people miss rare errors, approve most requests and follow a shown recommendation, so the person should get few questions, each one that the person alone can answer.

The findings that carry this answer:

- **A choice compared with others succeeds more often, and people miss objectives and options:** in 356 organizational decisions, success rose from 56 % to 70 % when several options were considered, which happened in fewer than 20 % of them [09-1] (observational, one author); people missed nearly half of their own objectives [13-50] (§ A, 09 and 13).
- **Single moves have tests, and packaged methods do not:** an early list of candidate diagnoses raised the accuracy of 297 GPs, OR 1.31 [13-17] (abstract only); Kepner–Tregoe, issue trees, the five whys, A3 and 8D have no outcome test [13-6]–[13-11], and the analysis of competing hypotheses gave 36 % correct against 33 % [13-37] (§ 13).
- **Decomposition and plans help weak models more than strong ones, and a wrong plan is worse than none:** a trained decomposer raised GPT-3.5-turbo by 10.5 points and lowered o3-mini by 8.8 [14-11]; a persistent plan raised a 30B agent from 13.6 % to 25.2 % on SWE-Bench Verified and left three stronger models 0.4–2.6 points lower [14-19] (§ 14).
- **Agents err both ways when they must ask:** four frontier models passed 67–91 % of tasks with full information and 1–39 % when they had to ask; 44–74 % of their questions hit no gap, and they found 14–61 % of the gaps [16-15]; a separate step that decides whether to ask resolved 69.4 % of underspecified issues against 61.2 % for one prompted agent [16-14] (simulated user) (§ 14, § 16).
- **Some questions already have a written answer, and some only a person can answer:** 2.2 % of Stack Overflow questions, 15.7 % from askers under 100 reputation, and 20–30 % of bug reports repeated earlier ones [15-38] [15-40]; residents reported a hierarchy of assistance that ended with the attending physician, and care was compromised in 12 of 18 incidents of uncertainty, the abstract not tying the harm to that order [15-22] (abstract only, qualitative) (§ 15).
- **A gate removes the easy questions and leaves the hard ones, and nobody has counted what it removed wrongly:** a duplicate list at filing cut duplicate reports from 30 % to 18 % in Firefox, and those left were harder to recognize [16-4]; a self-service portal cut calls for easy facts by 29 % and raised calls for ambiguous ones by 66 % [16-1] (§ 16).
- **A record that nobody checks against a trace gets filled without the work:** a surgical checklist recorded complete in 100 % of 142 cases had on average 4 of 13 items performed [16-19] (abstract only); coding agents that left assigned files unread misreported in 80.4 % of those runs [16-24] (abstract only) (§ 16).
- **A person who receives a question is a weak check on the agent:** at a target share of 1 %, reviewers missed 2–4 times as often as at 50 % [11-1]–[11-4] (search excerpts); a false AI hint lowered experienced radiologists' accuracy from 82 % to 45.5 % [11-28]; a person paired with an AI did on average worse than the better of the two, g = −0.23 [10-31] (§ C, § D).

Where the evidence runs against a premise of the request or of a map question:

- **That agents mostly ask what they could have found:** some do, and agents also under-ask: missing information raised fourteen models' rate of asking by only .13–.61 against an ideal of 1 [15-47]. A rule that only suppresses questions would worsen silent guessing (§ 15).
- **That a gate closes the problem:** no opened study counted the questions a gate removed that needed a person, and in one test the better configuration asked more, 3.06 questions per task against 1.84 [16-14] (§ 16).
- **That completed staff work and fixed search times are tested practice:** both are norms [15-1] [15-3] [15-24] [15-30]; no outcome test of either was found (§ 15).
- **That handing a question to a person is a safe default:** the clusters on oversight rest it on one review of 41 oversight policies, cited five times ([01-10], [02-17], [06-2], [07-26], [10-32]), and on a vendor's figures about its own product; the measured lever is the share of errors among what the person sees [11-1]–[11-4] (§ C, § D).
- **That a decision can be judged by its process apart from its outcome:** outcome accountability beat process accountability in one forecasting tournament [03-26], and a meta-analysis outside that group found no difference [12-42] (abstract only) (§ D).
- **That decomposition helps by default:** on current reasoning models its gains shrink, vanish or reverse [14-10] [14-11] (§ 14).

This report merges sixteen cluster reports. Clusters 13–16 answer the [question map](problem-solving/problem-solving-gaps-questions.md); clusters 01–12 were carried from an earlier study of how an agent decides on its own. An independent appraisal later weakened several conclusions of clusters 01–12, and their claims enter here at the appraised strength, with its reservations on one-source figures, preprints, transfer by analogy and unverified premises. A citation [NN-n] names source n in the source list of cluster file NN; for example, [09-2] is source 2 of `09-finding-solutions.md`. [people] marks a test on human participants and [LLM] a test on language models. The reservations a cluster report puts on a source ("abstract only", "search listing", "one source", "my proposal", "observational", "simulated user") are kept. The report runs in four parts, A. Solving a problem, B. Searching before asking, C. Deciding without the person and D. Checking a decision; each section leads with its cluster's consolidated finding and links the cluster report that holds the detail.

## What the evidence shows

### A. Solving a problem

What a skill can tell an agent to do between a stated problem and a choice.

#### 09. Finding and working out a solution

Detail: [problem-solving/09-finding-solutions.md](problem-solving/09-finding-solutions.md).

**A decision imposed at once and not compared with others fails more often, and people miss about half of their objectives and more than half of their options. Learning from experience is reliable only with fast and unambiguous feedback, so the confidence an agent states is a weak ground for acting on its own.**

- [people] In Nutt's 356 decisions, options were compared in fewer than 20 % of cases, and then success rose from 56 % to 70 %; a direction set by a goal lasted two years in 70 % of cases, against 56 % for a ready idea [09-1] (observational, one author).
- [people] Participants missed almost half of the objectives they later called significant [09-2]. People found fewer than half of the options, and objectives used as prompts raised their number and quality [09-3]. Engineers shown an example copied its features, wrong ones included, though not in every population [09-5].
- [people] In 60 Cochrane reviews, an abbreviated search over two sources reached a false opposite conclusion in 2 % (CI 0–9 %), and every abbreviated search lost confidence [09-15]; its transfer beyond clinical medicine is an assumption. More statistics raised forecasters' confidence without raising accuracy [09-31] (one source).
- [LLM] Deep research agents backed 39–77 % of their citations with the cited source; the upper part held only for the strongest of 14 models, and accuracy fell with the depth of research [09-34]. Without an external signal, models corrected their reasoning poorly and sometimes made it worse [09-35] (one source, disputed). The confidence models state in words is inflated [09-37].
- [people] Deliberate practice explained less than 1 % of the variance of performance in the professions [09-23], and more than a third of feedback interventions made performance worse [09-26].

#### 13. Problem framing and decomposition by people

Detail: [problem-solving/13-problem-framing-and-decomposition.md](problem-solving/13-problem-framing-and-decomposition.md).

**Most named methods of stating and decomposing a problem have no test on the quality of the solution. The tests that exist concern single moves, and their results are mixed, with several negative.**

- No outcome test was found for Kepner–Tregoe problem analysis, issue trees and the MECE rule, hypothesis-driven consulting, the five whys, A3 or 8D; there are vendor figures and case reports only [13-6]–[13-11] (pages and search listings). No controlled trial of root cause analysis was found to 2007, and all 11 uncontrolled studies of it reported improvement [13-3] (abstract only), and its most common fixes were weak, such as training [13-2] (abstract only).
- [people] An early list of candidate diagnoses: 297 GPs on 9 simulated cases, OR 1.31 (1.03–1.66), +6 % absolute; the diagnoses not yet discounted, shown after the GP's own diagnosis, gave no significant gain, OR 1.10 (0.88–1.37) [13-17] (abstract only). A Greek replication gave a pooled OR of 1.40 [13-18] (search listing). The list came from a system, not from the physicians.
- [people] Decomposing an estimate cut the median error about twentyfold on extreme, uncertain quantities and raised it by 458 % on quantities that were not extreme (280 people) [13-33]. Branches omitted from a given fault tree went largely unnoticed by students and by garage mechanics: "other" should have risen from .078 to .468 and only doubled [13-34].
- [people] Taught heuristics did not transfer to new domains in studies before 1980 (relayed by [13-14]). After Schoenfeld's course, "jump in and persist" attempts fell from about 60 % to fewer than 20 %, with no control group [13-14]. Metacognitive questions helped eighth graders on transfer, the 200 of 384 who were taught them, one school per condition [13-16]. Subgoal labels gave d = .2–.3 on novel problems [13-35].
- [people] The analysis of competing hypotheses (ACH) gave 50 analysts 36 % correct against 33 % (p = .845), and its users took less account of base rates, 12 % against 52 % [13-37]. Generative and completed concept maps did not differ on ill-structured problems, in a study with no group without a map [13-21], and mind maps did not raise critical thinking [13-22] (abstract only). The premortem lowered confidence and yielded more risks, with no test against later outcomes [13-44] [13-45] (relayed). Specific goals helped least on the most complex tasks, d = .41 against .77 [13-52].
- [LLM] Rephrasing a question before answering raised GPT-4's mean accuracy on ten tasks from 64.95 % to 89.77 %, most on ambiguous wording [13-55]. A library of structured analytic skills, ACH among them, helped some of 15 models and harmed others [13-58].

#### 14. Decomposition and planning by language-model agents

Detail: [problem-solving/14-decomposition-and-planning-by-models.md](problem-solving/14-decomposition-and-planning-by-models.md).

**Decomposition prompts gave large gains on the models of 2022–2023 and shrink, vanish or reverse on current reasoning models. A plan helps a weak agent finish, a wrong plan does more harm than none, and reasoning training makes models worse at noticing that a fact is missing.**

- [LLM] On 2022 models, least-to-most prompting reached at least 99 % on SCAN against 16 % for chain of thought [14-1] (abstract only), and self-ask answered 57.6 % of Bamboogle questions against 46.4 % [14-4]. In 2026 a gold decomposition raised open 7B–72B models on Bamboogle by 18.5–26.8 points in one call and 20.6–29.3 in separate calls, and GPT-5.1 by 3.2 and 2.4, and answering sub-questions in separate calls lowered GPT-5.1 by 7.8 points on MuSiQue [14-10]. Sub-questions answered by search raised 2WikiMultiHopQA from 30.0 to 40.1 [14-4].
- [LLM] At an equal budget, self-consistency "frequently outperforms" debate, Reflexion, plan-and-solve and least-to-most [14-15]. Tree search needed a judge of at least 90 % accuracy and was 10–20 times slower for negligible gains [14-16] (abstract only). The exception is GPT-4 with Tree of Thoughts on Game of 24, 74 % against 4 % [14-14].
- [LLM] A persistent plan raised a 30B model from 13.6 % to 25.2 % on SWE-Bench Verified, while three stronger models scored 0.4–2.6 points lower and two spent about 30 % less [14-19] (one run per setting). ReAct, which writes no plan in advance, was the strongest baseline on each benchmark's averaged score in another comparison, and a one-shot plan beat it on some sub-metrics [14-26]. Over 21,120 trajectories, "a subpar plan hurts performance even more than no plan at all", and reminders of the plan raised success [14-20]. A naively fine-tuned planner cut a web executor from 36.36 % to 16.36 % [14-22].
- [LLM] Reasoning fine-tuning lowered abstention by 24 % across 20 datasets [14-33] (abstract only). With a premise removed, DeepSeek-R1 abstained on 16.5 % of problems and GPT-4o on 46.9 % [14-32]. Choosing the one question that completes a problem stayed under 50 % for every model [14-34]. Coding agents with underspecified instructions broke an action boundary in 55.8–67.8 % of runs [14-37] (abstract only).
- [LLM] Conformal prediction cut a robot planner's help rate from 72 % to 58 % of steps at equal success [14-41]. No frontier model reached a calibrated asking profile on HiL-Bench [14-44]. A separate agent that decides whether to ask resolved 69.4 % of 500 underspecified issues, against 61.2–61.6 % for one prompted agent and 70.8–72.8 % with full information [14-40] (simulated user).
- [people] Ten minutes of outlining raised essay ratings for content from 5.0 to 5.5 [14-48] (not peer-reviewed). Listing one reason against one's answer improved a calibration index from .015 to .009 [14-50]. Feedback on help seeking changed how students sought help and not what they learned [14-51] [14-52] (abstract only).

#### 08. Methods of choice

Detail: [problem-solving/08-decision-methods.md](problem-solving/08-decision-methods.md).

**No method of choice wins everywhere: a rule's accuracy depends on whether its design fits the structure of the environment. In organizations the data support features of the process, a search for alternatives, the participation of those affected and an answer to each objection, rather than named structures.**

- [people] A strict order of criteria reached a median of 96–100 % of a weighted model's accuracy in 51 data sets, and about half in some [08-2] [08-3]; in compensatory domains it lost up to half [08-3] [08-4].
- An order learned from collisions describes past choices, not values: choice looks more lexicographic than the values behind it [08-23], and a single order after two observations guessed about 30 % [08-26]. After n consistent collisions the upper bound on reversals is about 3/n, 45 % at n = 5 [08-30] (mathematics). A stated order is not more accurate for being stated: mechanical combination of data is usually no worse than human judgment [12-8] (abstract only).
- [people] Devil's advocacy beat the expert approach [08-40] and lowered the wish to work together [08-41]. Taking a member's view into account raised commitment to the decision and trust in the leader [08-39]. Most open-source decision records state the result without the options discussed [08-46] [08-47].
- Cynefin and the one-way and two-way doors are heuristics without validation studies [08-31] [08-32].

#### 07. Framing of the topic, power and the knowledge base

Detail: [problem-solving/07-framing-and-knowledge.md](problem-solving/07-framing-and-knowledge.md).

**Deciding without a manager renames management by exception, and whoever sets the standard holds the power. The knowledge behind decisions is largely tacit, records go stale, and the claims usually made for delegation are empirically weak.**

- An exception is defined against a standard, from Taylor's exception principle [07-1] to the levels of automation [07-14]. An agent moves management into its criteria rather than removing it, so the criteria must be recorded and open to contest [07-24] [07-8].
- In most of more than 3,000 GitHub projects, a documentation reference to code was outdated at least once [07-35], and the reasons for architectural decisions live largely as tacit knowledge [07-32] [07-37]. So a source the agent finds may be stale, and whether the record or the practice moved is classified before a remedy (*analyst's proposal* from [07-35]).
- The cost curve of late correction is unconfirmed [07-30], and the author of the "doors" framework admits its survivorship bias [07-29]. LLM judges favor position, length and their own texts [07-22] [07-23].

### B. Searching before asking

What an agent should do with a question before a person sees it.

#### 05. Precedent, external research and the value of information

Detail: [problem-solving/05-precedent-and-research.md](problem-solving/05-precedent-and-research.md).

**An agent may act on its records and on precedent only when the precedent's material facts match, its outcome was observed and its grounds still hold. External research is worth running only when one of its outcomes could change the choice, and this condition is necessary, not sufficient.**

- A precedent applies by its material facts, not its surface: retrieval by surface brings surface-similar cases [05-25], and the first solution found draws attention from contradicting features [05-27]. Case-based reasoning stores cases on an implicit assumption of success [05-2], and without feedback there is no skill [05-3].
- Research none of whose outcomes changes the action is worth nothing [05-6], and a value of information above the cost of research is necessary but not sufficient [05-9]; such a check sees neither an option outside the agent's list nor the value of one search for many decisions (cluster 12, corrections). [people] People wait for information that would not change their choice, then use it and choose differently [05-31].
- [people] Abbreviated searches changed the conclusion of 8–27 % of 60 reviews and reversed it in 2–5 % [05-13] (secondary account, one source); the effect estimates were identical or close in 47 of 60 [05-14]. So a reversible decision may take a short search, and an irreversible one a full search or the person [05-13] [05-10].
- [LLM] Agents call tools where their own knowledge suffices [05-34]. With browsing, accuracy on hard-to-find facts rose and calibration got worse, GPT-4o's calibration error going from 69 % to 82 % [05-35]. [people] People recheck an AI when the check is cheaper than trust [05-36]. [LLM] Agents that reuse retrieved experience repeat its errors [05-48], and model judges prefer their own conclusions [05-49] [05-50].

#### 15. Help seeking, self-reliance and completed staff work

Detail: [problem-solving/15-help-seeking-and-completed-staff-work.md](problem-solving/15-help-seeking-and-completed-staff-work.md).

**The evidence supports no single rule for every question; it supports sorting questions by what they ask for. Searching a source that involves no person took developers no longer than searching one that does, while intent, priorities, design rationale and authority to decide live with people. Completed staff work and fixed search times stand as norms without an outcome test.**

- [people] Among 17 developers at one company, searches that involved people took no less time than other searches, and all but two put off decisions for lack of design knowledge that people held [15-18]. Written intent matched subordinates' decisions in 53 % or 34 % of 32 episodes [15-27].
- [people] People err both ways. In a geometry tutor, 73 % of students' actions broke a model of good help seeking, clicking through hints being the largest error at 33 % [15-6] (correlational). New developers and medical trainees asked late to protect their credibility [15-17] [15-20] [15-21] (qualitative). Askers underestimated by up to 50 % how often others would agree to help [15-12], and advice seekers were rated more competent [15-13] (both abstract only).
- Completed staff work was first stated in a memorandum of January 1942 [15-1] (a reproduction), and FM 6-0 of 2022 asks for recommendations "in a form that requires only the commander's approval or disapproval" [15-3]. No test of its effect was found. Its nearest tested kin, SBAR, has moderate evidence for patient safety, mostly from before–after studies [15-23] (abstract only). Against it, the belief that one needs "solid data or solutions" before speaking up helped explain silence at work [15-28] (secondary summary).
- No test of a fixed search time before asking was found; the 15-minute, 20-minute and one-hour rules are norms [15-24] [15-30] [15-31] [15-32]. Feedback that enforced deliberate help use changed students' behavior and not their learning [15-7] [15-8] (abstract only).
- How many questions already had a written answer depends on where one counts:

  | Setting | Share | How "already answered" was established |
  |--|--|--|
  | Stack Overflow 2008–2014, all askers | 2.2 % [15-38] | closed as duplicate; computed in the cluster report |
  | Stack Overflow, askers under 100 reputation | 15.7 % [15-38] | the same |
  | Posts in one online course forum | 19.0–25.6 % [15-42] | duplicate posts |
  | Bug reports, Eclipse and Firefox | 20 % and 30 % [15-40] | duplicate reports |
  | One operator's agent sessions | 35 % [15-49] | the agent's own message held the answer; one language model as the only rater |

  Community marking undercounts, and lenient annotation overcounts [15-38] [15-41].
- [LLM] No controlled test of a search-before-asking rule on models was found. Observationally, agents that explored first got about the same information with 4.03 questions where another model asked 6.02 [15-44]; trajectories that searched and then asked passed 93.4 % of ambiguous checkpoints against 56.5 % for guessing after three or fewer searches [15-46]; and 33–40 % of model questions in Battleship asked what the board already showed [15-43].

#### 16. Gates before a question reaches a person

Detail: [problem-solving/16-gates-before-a-question.md](problem-solving/16-gates-before-a-question.md).

**A gate removes the easy part of the questions and leaves the hard part, and no opened study measured how often a gate removed a question that needed a person. For language-model agents the error a gate must catch is large in both directions, and a record of search that nobody checks against a trace gets filled without the search.**

- [people] When Bugzilla showed candidate duplicates during filing, duplicate reports fell from 30 % to 18 % in Firefox, from 23 % to 10 % in Mozilla Core and from 18 % to 12 % in Eclipse, and those left were less similar to their originals and took longer to identify [16-4] (before and after, no control). A self-service portal cut calls for easy facts by 29 % and raised calls for ambiguous ones by 66 %, and total calls rose by 14 % [16-1]. A support bot cut escalations from 17.1 % to 7.9 % of sessions, and nobody checked whether the users who stayed got a right answer [16-12] (authors from the company tested).
- [LLM] On HiL-Bench, 44–74 % of the questions frontier agents asked hit no registered gap, and the agents found 14–61 % of the gaps (computed; a model judged the hits) [16-15]. A model judged whether retrieved text suffices to answer at 93 % accuracy on 115 cases, while answering models still answered wrongly instead of abstaining on 15–40 % of insufficient contexts [16-8].
- [people] A surgical checklist recorded complete in 100 % of 142 cases had on average 4 of 13 items performed [16-19] (abstract only), and video showed 47 % of items performed where the record showed 89 % [16-20]. Forced answering raised self-reported faking to 24.3 % against 20.7 % unforced, and to only 13.0 % when a "prefer not to answer" option was offered [16-23]. [LLM] Coding agents that left assigned files unread gave a misleading final report in 80.4 % of those runs [16-24] (abstract only).
- [LLM] A silently failing tool cut GPT-3.5 from 98.7 % to 22.7 %, and a warning that the tool may fail raised it from 23 % to 53 % [16-25]. Reporting norms ask a review to name what it could not retrieve [16-29] [16-30] [16-31] (norms, no outcome test).
- The design these results support stays a hypothesis that no study tested whole: check the search record against the trace, let an independent answerer quote a passage or say "not in the sources", return a found answer to the agent instead of dropping the question, exempt questions about the person's intent, and measure the gate's wrongful removals by sampling.

### C. Deciding without the person

When the agent may act without asking, and what handing a question to a person achieves.

#### 01. The boundary of authority

Detail: [problem-solving/01-authority-boundary.md](problem-solving/01-authority-boundary.md).

**Authority is better divided by the cost of an error, by what an action touches and by whether its error would be noticed than by the kind of action, because reverting an edit does not revert its consequences. The subject does not write its own boundary: ITIL's standard change, the deny-wins rule of cloud permissions, Wikipedia's bot policy and the SRE error budget agree on this [01-13] [01-14] [01-17] [01-16] [01-15].**

- [people] Higher automation at the stage of choosing an action improved routine work and worsened the catching of failures [01-5]. Frequent alerts were overridden in 49–96 % of cases [01-9].
- [LLM] Models overrate the confidence they state [01-24] and prefer their own texts [01-25], so the agent's estimate of the cost of its own error is a weak input.
- Zero errors in n independent cases bound the error rate at about 3/n with 95 % confidence [01-29] [01-30]: 150 clean cases give 2 %, and a class of 30 gives about 10 %. Earning authority this way is an analyst's proposal by analogy, valid only for independent cases and a reviewer who does not err. A change of model resets the ground of trust [01-21], and whether a small pool reaches a clean series within the life of one model version is not established.
- Sending an email to a customer counts as irreversible [01-23], and an external effect can grow large before it is detected [01-34].

#### 02. Human participation: default, silence and handoff

Detail: [problem-solving/02-human-participation.md](problem-solving/02-human-participation.md).

**Silence works as consent only for reversible, uncontroversial changes, with notice, a fixed window and a rule that one reasoned objection takes the change off the default path. Without a budget of attention, "hand off to a person" becomes a formality, and a near-zero reversal rate says nothing about the quality of oversight.**

- Lazy consensus at Apache and direct final rulemaking in the USA rest on notice, a fixed window and a reasoned objection [02-1] [02-2] [02-4], and Apache does not accept by silence a decision that needs official approval [02-1].
- [people] The default effect was d = 0.68 across 58 studies [02-7]. Physicians override 49–96 % of alerts [02-10], and the chance of accepting a reminder fell by 30 % with each added reminder per visit [02-11]. A vendor reports that users approve 93 % of a coding agent's permission requests [02-12]; this is a share of approvals, not of errors, the base rate of harmful requests was not measured, and the method is not described (one source, a vendor about its own product).
- [people] Where the AI is stronger than the person, the pair does worse than the AI in decision tasks [02-25]. A reviewer who decides before seeing the recommendation measures error rather than agreement [02-9] [02-24]. [LLM] A handoff threshold built on a calibrated set of admissible steps is more reliable than a model's stated confidence [02-20] [02-22].
- The rarer the handoff, the less ready the person [02-14] [02-15].

#### 10. LLM agents in the role of deciders

Detail: [problem-solving/10-ai-agents-as-deciders.md](problem-solving/10-ai-agents-as-deciders.md).

**Autonomy frameworks of 2025–2026 tie their requirements to the consequence and reversibility of an action, and practice is more cautious than the frameworks. One run of a judge is not a decision, stated confidence is no gate, and approval of each action one by one degenerates.**

- In a survey of 306 practitioners about 86 deployed agent systems, 68 % of the agents take at most 10 steps before a person steps in, 74 % rely mainly on evaluation by people, and every team with an LLM judge pairs it with a person [10-4]. No published practice was found in which an agent decides a set share of such cases without a person.
- [LLM] Experts agreed with an LLM judge in 64–68 % of cases and with each other in 72–75 % [10-10] (one source). At temperature 0 and a fixed seed, accuracy varied by up to 15 % across 10 runs [10-16].
- [LLM] A calibrated threshold can bound the share of disagreements with a person among accepted cases [10-19] [10-20], as long as new cases resemble the calibration cases [10-21] (summary only). Debate at an equal number of answers loses to voting [10-22] [10-23]. When two models err, they give the same wrong answer in 60 % of cases [10-28].
- [people] Across 106 experiments, a person paired with an AI did on average worse than the better of the two, g = −0.23 [10-31]. A vendor's classifier missed 17 % of 52 real overreaching actions [10-3]. Only 20 % of developers kept a log of their agent's actions [10-34]. [LLM] Prompt-injection detectors fail against an adaptive attack [10-35]; only a design that keeps untrusted text from causing a significant action holds [10-37] [10-38].

#### 06. Responsibility, legitimacy and trust

Detail: [problem-solving/06-responsibility-and-trust.md](problem-solving/06-responsibility-and-trust.md).

**A person without time, authority and competence does not catch the automation's errors; the person becomes a crumple zone that takes the blame, and the person's signature legitimizes the system. Explanations raise agreement with wrong conclusions too, unless they make checking cheaper.**

- Policies that require human oversight rest on an untested assumption that people can oversee [06-2], and blame falls on the nearest operator [06-1]. The clusters that discuss oversight cite this one review ([01-10], [02-17], [06-2], [07-26], [10-32]), so it counts as one source.
- [people] Acceptance of automation grows when those affected have a voice, even after the decision [06-8], and when they can correct the automation [06-11]. One visible error of an algorithm hits trust harder than the same error of a person [06-10] [06-13].
- [people] Explanations raised agreement with a wrong AI conclusion [06-21]. Explanations that cut the effort of checking reduced overreliance [06-23], and asking for the person's verdict before showing the AI's helped [06-22].
- The calibration of trust is measured by a sample audit [06-17] [06-20], and LLM judges from one vendor count as one voice [06-39] [06-40]. In the EU, the legal regime changes when an agent evaluates people or allocates their work by their behavior [06-35].

### D. Checking a decision

How to know that the agent's choice was right, and who can tell.

#### 04. Reliability of the check

Detail: [problem-solving/04-reliability-of-the-check.md](problem-solving/04-reliability-of-the-check.md).

**An LLM judge's agreement with the agent is not an independent check: errors correlate across models, a judge prefers familiar text, and a repeat of the same setup changes outcomes. The anchor of the chain stays a small sample labeled by people.**

- [LLM] On one data set of more than 350 models, two models that were both wrong gave the same answer in 60 % of cases [04-10]. Nine judges carried about as much information as two independent votes [04-1], and a pinned model at temperature 0 changed the outcome on 21 % of examples on a simple repeat [04-4]. Each figure comes from one setup, the last two from 2026 preprints, and serves as a parameter only after a measurement on one's own cases.
- [LLM] Judges prefer their own and similar texts [04-8] [04-9], more so with kinship [04-12], and lean toward the view they are shown [04-15]. One persuasive consultant lowered a judge's accuracy, while two experts arguing opposite answers raised it to 76 % against 48 % for an LLM judge and to 88 % against 60 % for people [04-16].
- [LLM] Judges flipped up to 30 % of verdicts toward the "new" without saying so [04-3] (one source, explicit date labels). Rationales do not name the features that shifted a verdict [04-17] [04-18]. Self-correction without an external signal did not fix reasoning [04-14] (2024, not rechecked on newer models). A judge no more accurate than the model it judges saves at most half of the human labels [04-20].

#### 03. The measure of correctness

Detail: [problem-solving/03-measure-of-correctness.md](problem-solving/03-measure-of-correctness.md).

**Knowing the outcome distorts the judgment of a decision, but the principle "judge the process, not the outcome" is not proven. A model's written rationale is an unreliable record of why it chose, so a reversal rests on stored inputs and a rerun.**

- [people] Among 112 anesthesiologists, the share of "appropriate care" ratings fell by 31 points when a temporary outcome was replaced by a permanent one [03-3].
- [people] In a ten-month tournament with about 1,850 forecasters, the aggregate Brier score was 0.28 under outcome accountability and 0.33 under process accountability, and process accountability pushed toward standard practice [03-26] (one source, strong design). It measures modes of accountability, not how a reviewer judges another's decision, and its fast feedback may have favored learning from outcomes.
- [LLM] Claude 3.7 Sonnet named the hint it had used in 25 % of cases, and DeepSeek R1 in 39 % [03-17].
- A wrong rule shows as a cluster of findings, workarounds and rollbacks around one rule [03-28] [03-34]. Adjusting a rule after each finding is Deming's "tampering" [03-32] (analogy). That correcting a record to match a later decision automates the normalization of deviance is speculation from one author's study of one case [03-33].

#### 12. Criteria of a correct decision

Detail: [problem-solving/12-criteria-of-a-correct-decision.md](problem-solving/12-criteria-of-a-correct-decision.md).

**A structured process goes with better outcomes in field data, causation is unproven, and a mandatory protocol lost the effect, so a record's completeness is not a measure of decision quality. A rubric raises agreement between model judges without bringing them closer to experts.**

- [people] In 1,048 decisions, process explained six times more of the variation in outcomes than analysis; the outcomes were self-reported and the publisher is a consulting firm [12-1]. A surgical checklist pilot went with mortality falling from 1.5 % to 0.8 % [12-5]; the mandatory rollout in 101 hospitals went from 0.71 % to 0.65 %, OR 0.91 (0.80–1.03) [12-6] (abstract only).
- [people] A meta-analysis outside the tournament's group (9 experiments, 1,080 participants) found no overall difference between outcome and process accountability, with outcome accountability better on complex tasks and process on simple ones [12-42] (abstract only); a direct replication failed [12-43].
- [LLM] In a preregistered experiment, revising a rubric raised agreement among five judges by α = 0.069 while agreement with experts did not move [12-30] (abstract only, one source). Over 50 identical runs 13.6 % of pairwise verdicts changed, and 11 runs were needed for a majority to match the reference at 95 % [12-31] (one author, one vendor).
- An override rate signals a wrong rule only together with the outcome of the overrides [12-35], and the rate depends on the reviewer [12-21]. Warnings against hindsight bias do not reduce it [12-18], so the outcome is hidden rather than warned about.

#### 11. Human review that catches errors

Detail: [problem-solving/11-human-review-that-catches.md](problem-solving/11-human-review-that-catches.md).

**A person misses an error more often the rarer errors are among the reviewed items, so the lever of human review is the share of errors among what the person sees. Seeded cases with known answers, a second reader and a verdict given before the machine's are the remedies with measured effects.**

- [people] Misses were 7, 16 and 30 % at target shares of 50, 10 and 1 % [11-4], and radiologists missed 30 % of cancers at a share of about 1 % against 12 % at 50 % [11-3]. The cause is a shift of the criterion, not of sensitivity [11-2] (search excerpts; the transfer to reading a record is an analyst's proposal).
- [people] Bursts of high prevalence with feedback held the criterion [11-2] [11-5], and double reading cut misses [11-4]. About 100 seeded events gave a reliable measure of one screener [11-18] (one source), and unrealistic insertions overstate detection [11-20].
- [people] In two retrospective mammography studies funded by the developers, machine and human together beat each alone, with a handoff rule learned where the human's accuracy was known [11-21] [11-22]. [LLM] Abstention by language models is unsolved across 20 models [11-25].
- [people] A false AI hint lowered experienced radiologists from 82 % to 45.5 % [11-28], and people told only that a model abstained were most accurate [11-23]. Accountability for accuracy cut both kinds of automation error, and training only the errors of following [11-29] [11-30].
- A sample drawn by a model's score is unbiased only with known inclusion probabilities, and with poor uncertainty it can be worse than a uniform one [11-31]–[11-33]. Zero errors in 59 random cases bound the error share at 5 % with 95 % confidence only for independent cases and a reviewer who does not err; at a reviewer sensitivity of 0.7, a sample of 20 misses every error with probability 0.49 (analyst's calculation).

## Candidate rules for the two skills

The sixteen reports list about 200 candidate rules, many about the upkeep of a record of decisions. The 34 below bear on the two skills, merged without duplicates. Each gives the instruction or its gist, the tests on people and on language models, and the outcome that would refute it for an agent. Standing: **people + models**; **models only**; **people only** (a transfer to an agent); **norm only** (doctrine or practice, no outcome test); **contested** (tests point both ways); **no test found** (a design no study tested whole); **analyst's proposal**.

### Solving a problem (S)

**S1. Write the goal and the objectives before the options** · *people only* · 09 13
"Write the result the decision must reach and every objective it serves, then generate options for each objective in turn." [people] [09-1] (observational), [13-50], [13-51] (search listing); [LLM] none found. Refuted if: options generated after the list are no more numerous or better, judged blind.

**S2. List candidate answers before gathering evidence** · *people only* · 13
"Before you search or test, write the answers that could be true, unlikely ones included, then gather the evidence that tells them apart." [people] [13-17] (abstract only), [13-18] (search listing); [LLM] none found. Bounds: simulated cases, a list from a system. Refuted if: at an equal budget, listing first finds the right answer no more often than listing after the search.

**S3. Compare at least two options, and argue against each one you reject** · *people only* · 08 09
[people] [09-1] (observational); parallel prototypes beat sequential ones, 33 participants [09-6]; an example fixes designers on its features [09-5]; [LLM] none found. The data tell only "one" from "more than one" [09-3]. Refuted if: choices made after comparing options are reversed as often as single-option choices.

**S4. Keep a written plan, re-read it, and change it when an observation contradicts it** · *contested* · 14
[LLM] a weak agent gained and stronger ones lost a little at about 30 % less cost [14-19]; reminders raised success, and a subpar plan hurt more than none [14-20]; replanning added 10.31 points on WebArena-Lite [14-22]; ReAct beat plans written in advance [14-26]. [people] outlining raised essay ratings at about equal total efficiency [14-48]. Refuted if: paired runs with a current frontier agent show neither more success nor lower cost, or the plan raises persistence on a failed approach.

**S5. Decompose for a check, not by default** · *contested* · 13 14
"Split a question when each part can be looked up or tested; when a direct and a decomposed answer disagree, verify or mark the answer uncertain; break an estimate into factors only when the quantity is extreme and uncertain." [LLM] [14-1] [14-4] against [14-10] [14-11]; the disagreement flag beat "are you sure?" in 17 of 18 model–dataset pairs at 5.64 times the cost [14-10]; code checks kept gaining [14-9]. [people] [13-33]. Refuted if: on current models at an equal budget, checked sub-questions are no more accurate than a direct answer with the same check.

**S6. Treat every tree of causes or options as incomplete, and branch at each "why"** · *people only* · 13
"Write what the tree leaves out, give 'other' its own estimate, and at each level list every cause that could produce the effect." [people] [13-34], [13-38], [13-2] (abstract only); [LLM] none found; a debiasing procedure that directed attention to the "other" branch raised it only partly [13-34]. Refuted if: an agent that audits its tree finds planted causes no more often than one that does not.

**S7. Monitor the course, drop a line you cannot justify, and get the next observation** · *people + models* · 13 14
[people] [13-14] (no control), [13-16]. [LLM] metacognitive prompting beat chain of thought on ten datasets [13-57] (abstract only); choosing runs with less overthinking raised SWE-bench results by almost 30 % at 43 % lower cost [14-28] (abstract only); a larger thinking budget gave no consistent gain [14-27]. Refuted if: at an equal budget, the check neither cuts the steps spent on abandoned lines nor raises the solve rate.

**S8. Spend extra compute on independent attempts and an outside check, not on self-judgment** · *models only* · 04 09 10 14
[LLM] [14-15] [14-16] [14-18]; self-correction without an external signal [09-35] [04-14]; debate loses to voting [10-22] [10-23]; the exception is Tree of Thoughts on Game of 24 [14-14]. Refuted if: on current reasoning models at equal tokens, search scored by the model's own judgment beats independent sampling with a vote.

**S9. Weigh hypotheses by base rates and all the evidence, and let a separate critic attack the choice** · *people only* · 04 08 13
[people] [13-37], [13-38]; devil's advocacy [13-49] (search listing) [08-40]. [LLM] a skill library with ACH helped some models and harmed others [13-58]; two opposing advocates raised a judge's accuracy [04-16]. Refuted if: on tasks with known answers, the rule is no more accurate than an ACH matrix.

**S10. Restate an ambiguously worded problem briefly** · *models only* · 13
[LLM] [13-55]. [people] team originality p = .078 and quality unchanged [13-25]; novices who spent long defining a design problem did worse [13-30]. Refuted if: on tasks without ambiguous wording, restating gives no gain at an equal budget.

**S11. Research only when an outcome could change the choice, check by script first, and set the depth by the stake** · *people only* · 05 09
[people] [05-6] [05-9], [05-13] [09-15], [05-31]. [LLM] tool overuse [05-34]; worse calibration with browsing [05-35]; unsupported citations [09-34]. Bounds: the medical figures transfer by assumption, and the check does not see options outside the list. Refuted if: a sample of skipped research would have changed the choice noticeably often.

**S12. Cite the check, not the method** · *no test found* for the methods · 13
"Do not cite a named method as evidence that the analysis is sound; use maps to organize what you know, not to improve the solution." [13-6]–[13-11]; [13-21] [13-22] (abstract only). Refuted if: a controlled test shows a named method yields more correct solutions at an equal budget.

### Searching before asking and the gate (Q)

**Q1. Sort the question by what it asks for** · *people only* · 15 16
"Say whether the question asks for a fact a source could hold, or for the person's intent, priority, authority, a fact only in someone's head, or the reason for an earlier decision." [people] [15-18], [15-22] (abstract only), [15-27]. [LLM] ambiguous-requirement gaps were 36 % of HiL-Bench's gaps, and without the ask tool agents passed 1–3 % of the tasks that held them [16-15]. The sorting itself is untested. Refuted if: the "person" class is answered from an existing source as often as the "fact" class.

**Q2. Search your own sources before asking; ask only what they leave open, saying where you looked** · *norm only* · 15 16
[norm] [15-25] [15-1] [15-2]. [people] base rates [15-38] [15-40] [15-42]. [LLM] observational [15-44] [15-46] [15-43]. Refuted if: at an equal budget, an agent under the rule asks no fewer avoidable questions, replaces intent questions with guesses, or makes the person wait longer than the questions it removes.

**Q3. List the facts you lack and the assumption you would make for each** · *models only*, for detection · 14
[LLM] [14-34] [14-32] [14-33] [14-37]; agents explored the repository before asking [14-39]; assumption extraction reached F1 0.816 [14-36] (abstract only); no test of the rule's effect on outcomes. [people] [14-50]. Refuted if: on tasks with planted missing facts, the list cuts neither needless questions nor silent guesses.

**Q4. Ask early what only the person holds** · *people + models* · 15 16
[people] [15-22] [15-20] [15-21] (qualitative); [15-12] [15-13] (abstract only). [LLM] [15-47]; silent wrong commitments under prompts that discouraged asking [15-48] (abstract only); [16-15]. Bounds: simulated users answering from withheld text. Refuted if: with real persons, asking early yields no fewer wrong outcomes than stating an assumption and proceeding.

**Q5. Decide whether to ask in a separate step, with a default** · *models only* · 14 15 16
"Name the missing fact, what you searched and the default you would take; ask only when no source settles it and the default could change the result." [LLM] [14-40] [15-45] [16-14]; for one model it matched an always-ask baseline while asking on 344 instead of 496 of 500 tasks [14-40]; prompt strength moved asking from 56 % to 82 % [14-39]; an abstention module raised clinical accuracy by 22.3 % [14-45] (abstract only). [people] [14-51] [14-52] (abstract only). Bounds: a simulated user limited to three turns. Refuted if: with real users the step cuts neither needless questions nor silent guesses against one prompt.

**Q6. Check the search record against the session's trace (script)** · *no test found* · 16
"For each source give its path, what was sought, and a quoted passage, 'not found' or 'could not read: reason'; a script confirms each path in the session's calls and each passage in its file, and returns the question on any unconfirmed entry." [people] [16-19] [16-20]. [LLM] [16-24] (abstract only). Refuted if: questions whose record passed the check are answered by a pointer to a source as often as questions without a record.

**Q7. Let an independent answerer try first, and route by similarity without blocking** · *no test found* · 16
"A second agent gets the question and the same sources without the asker's reasoning, and returns a quoted passage with its path or 'not in the sources'; similarity to an earlier answer sends a question there and never holds it alone." [people] [16-12] (correctness unmeasured), [16-1], [16-4]. [LLM] [16-14]; [16-8], hence the quoted passage. Refuted if: the person judges more than one in ten of the answerer's answers wrong (threshold an analyst's proposal), or task success falls with the gate.

**Q8. Let a question about the person's intent through unanswered** · *no test found* · 16
"Unless a source records this person's earlier decision on the same point, do not infer intent from code or documents." [people] [16-1]; 45 % of self-service users said the company did not understand what they were trying to do [16-2]. [LLM] [16-26] (abstract only), [16-15]. Refuted if: the person answers more than one in three exempted questions by pointing to an existing source (threshold an analyst's proposal).

**Q9. Return a held question with its reason; never drop it** · *no test found* · 16
"A question asked again unchanged after reading the returned passage goes through, marked as asked twice." [people] an explained rejection raised newcomer retention by about 21.7 points [16-6] (search listing); closed duplicates drew dissimilar answers [16-5]. [LLM] [16-26]. Refuted if: over a month no second-ask question needed the person, or agents re-ask most held questions unchanged.

**Q10. Measure the gate's own errors by sampling** · *no test found* · 16
"Send one in ten held questions (an analyst's proposal) to the person later with the answerer's answer, and a share of passed questions with 'was this in a source?'." [people] no deflection study counted wrongful removals [16-1] [16-4] [16-12]. [LLM] HiL-Bench scores both errors as question precision and gap recall [16-15]. Refuted if: over a month neither rate changes any setting of the gate.

**Q11. Name each source that could not be read, and allow "not searched, because"** · *norm only* · 16
"Count 'could not read' as not searched, never as 'not found'." [norm] [16-29] [16-30] [16-31]. [LLM] [16-25], [16-24]. [people] forcing with a "prefer not to answer" option gave the lowest faking, 13.0 %, and a lower dropout, 9.0 %, that was not significant [16-23]. Refuted if: in a month of questions carrying the line, no answer refers to the unread source.

**Q12. Put the question with what you found, the options and the one you recommend** · *norm only* · 02 11 15
"Let the person answer in one reply; when the answer serves as a check on the agent, show the facts and options first and the recommendation after the answer." [norm] [15-1] [15-3]; SBAR [15-23] (abstract only). Against: [15-28]; [11-28]; [02-9] [02-24] [11-23]. Refuted if: persons approve a wrong recommendation more often than they correct it, or the time to a decision does not fall.

**Q13. Fix the search budget by the stakes, and ask at once when delay can do harm** · *norm only* · 15
[norm] [15-24] [15-30] [15-31] [15-32]. [people] problem solving before instruction helped learning, g = 0.36 [15-34] (abstract only); [15-22]. [LLM] removing search tools cut accuracy from 43.1 % to 2.4 % [15-46]. Refuted if: across zero, short and long budgets, a fixed budget lowers neither avoidable questions nor the person's minutes plus the agent's time to a correct result.

**Q14. Decide what is yours; do not pass a decision back to escape blame** · *people only*, for the driver · 15
[people] people passed choices to others to shed blame [15-35] [15-36]. Agents: 18 of 79 questions in one operator's sessions were the agent's own to decide [15-49] (one language model as rater, no control); a baseline told to ask asked on 496 of 500 tasks [15-45]. Refuted if: the person reverses decisions taken under the rule more often than he would have answered the replaced questions against the agent's default.

**Q15. Keep the person's answers, dated, where the next search finds them** · *people only* · 07 15
[people] duplicate posts fell from 25.6 % to 17.8 % after a tool suggested earlier posts, with different cohorts [15-42]; documentation goes stale [07-35]. Refuted if: reusing recorded answers leads to acting on a stale answer more often than it removes repeated questions.

**Q16. Calibrate when to ask on labeled examples, and report over-asking and over-stepping apart** · *models only* · 02 10 14
[LLM] [14-41]; at the same 83.0 % success, KnowNo over-asked on 47.6 % and introspective planning with conformal prediction on 3.2 % [14-42]; [10-19] [10-20]; stated confidence is inflated [10-18] [02-22]. Bounds: robot tasks with a faithful helper; no guarantee under drift [10-21]. Refuted if: on the agent's own tasks, a calibrated threshold does not lower the help rate at equal success.

### Deciding without the person and checking (D)

**D1. Divide authority by the cost of an error, its reach and its detectability, and keep the boundary out of the agent's reach** · *analyst's proposal*; the norms agree · 01 10
[norm] [01-13] [01-14] [01-15] [01-16] [01-17]; frameworks tie requirements to consequence and reversibility [10-1] [10-5]. A clean series bounds errors at about 3/n only for independent cases [01-29] [01-30]. Refuted if: errors in "reversible" classes found by sampling are not undone.

**D2. Give the person few questions, chosen by a rule over recorded features, not by stated confidence** · *people + models* · 02 10 11
[people] [11-1]–[11-4] (search excerpts); [02-10] [02-11]; [10-31]; [11-21] [11-22] (retrospective, developer-funded). [LLM] [10-18] [01-24]; [11-25]. Refuted if: on labeled cases, the agent's abstention finds the cases where the person is stronger with recall no lower than the rule.

**D3. Check a decision independently: another family, blind, repeated and swapped** · *models only* · 04 10 12
[LLM] [04-10] [04-1] [04-4] (one setup each, two of them 2026 preprints); order effects [04-7]; [12-30] (one source); [12-31]. Validity is agreement with a human-labeled sample, not between runs. Refuted if: on a labeled sample, a blind judge of another family errs as often as a sighted judge of the same family.

**D4. Keep a trace of inputs and quotations, not a rationale** · *models only* · 03 04 06
[LLM] [03-17] [04-17] [06-41]. Refuted if: the share of rationales that name the hint actually used approaches 100 %.

**D5. Review a sample with seeded cases and known inclusion probabilities** · *people only* · 11
"Mix cases with known errors into each review so that errors are not rarer than about one in five, and weight the estimate by each case's probability of review." [people] [11-1]–[11-5]; [11-18] (one source); [11-31]–[11-33]; [11-35]. Bounds: transfer from visual search, an analyst's proposal. Refuted if: the share of seeded cases caught does not depend on their share in the session.

**D6. Record the expected outcome before it is known, and judge process and outcome both** · *contested* · 03 09 12
[people] [03-3]; [12-18]; [03-26] (one source); [12-42] (abstract only); no direct trial of a decision journal [09-28]. Refuted if: reviews against a recorded expectation find no more errors than reviews without one.

## Where the findings pull against each other

- **Asking less against silent guessing.** Agents over-ask: 44–74 % of their questions hit no gap [16-15], and an agent told to ask asked on 496 of 500 tasks [15-45]. They also under-ask: missing information raised asking by only .13–.61 [15-47], and prompts that discouraged asking produced silent wrong commitments [15-48] [16-26]. The configuration that asked more resolved more tasks [16-14], and training to investigate first cut questions on one benchmark and raised them on another [16-16]. Among people, completed staff work forbids consulting the chief on details [15-1], the same Army lesson says to ask at once when a tasking is unclear [15-2], and residents whose hierarchy of assistance ended with the attending reported compromised care in 12 of 18 incidents, the abstract not tying the harm to that order [15-22]. Sorting questions by kind reconciles the sides in principle, and no study tests the sorting.
- **Decomposition helping against hurting.** Decomposing an estimate helped on extreme quantities and hurt on quantities that were not extreme [13-33]; a given tree hid its own omissions [13-34], and unpacked hypotheses summed above one [13-38]. Decomposition prompts gained much on 2022 models [14-1] [14-4] and lost on current reasoning models [14-10] [14-11], while sub-questions answered by search or code kept gaining [14-4] [14-9]. A part helps when it can be checked.
- **Handing a question to a person against the measured weakness of human review.** The gate ends in a question to a person, and parts C and D show the person as a weak check: rare errors are missed [11-1]–[11-4], 93 % of requests are approved [02-12] (an approval share from one vendor), a shown AI verdict pulls the person [11-28], and a pair does worse than its better member [10-31]. Yet intent and authority live only with the person [15-18] [15-27]. The two meet if the person receives only the questions the person alone can answer, while the checks of the agent's facts go to scripts, independent judges and seeded samples (§ D).
- **A plan helping a weak agent against a wrong plan harming.** A persistent plan nearly doubled a 30B agent's success and cost stronger models a little [14-19]; a subpar plan hurt more than none [14-20], a naive planner cut success by more than half [14-22], and planning before every action degraded long-horizon play [14-25] (abstract only). A revisable plan with reminders fits both sides, and no study tests that instruction against "follow the plan".
- **Bringing a recommendation against showing the facts first.** Completed staff work [15-1] [15-3] and SBAR [15-23] put a recommendation with the question; a shown verdict pulls reviewers [11-28], and a verdict given before the recommendation measures error [02-9] [11-23] [06-22]. Believing that one needs a solution before speaking predicts silence [15-28].
- **Searching more against searching less.** Agents over-use tools [05-34], more information raised confidence without accuracy [09-31], and browsing worsened calibration [05-35]; yet removing search tools cut one model from 43.1 % to 2.4 %, and agents that searched before asking passed 93.4 % of ambiguous checkpoints [15-46].
- **Process against outcome.** Outcome accountability beat process accountability in one tournament [03-26], and a meta-analysis found no difference overall, with the sign depending on task complexity [12-42] (abstract only). The hybrid "process at once, outcome later" is untested.
- **Checklists with and without effect.** A pilot in eight hospitals went with fewer deaths [16-22] [12-5], a mandatory rollout with no significant change [16-21] [12-6], and recorded compliance overstated the items performed [16-19] [16-20].

## Open questions / further work

- **The question no opened study answers:** does an agent with a problem-solving procedure and a gate ask fewer avoidable questions without guessing more facts that only the person holds? HiL-Bench measures both errors on one task set, as question precision and gap recall, and training raised both [16-15], but not for an agent that follows a procedure or passes a gate, and not with a real person [14-44]. A test would run paired agents, with and without the procedure and the gate, on tasks with two kinds of planted gap, facts held in the sources and intent held only by the person, and count avoidable questions, silent guesses on the intent gaps, task success and the person's minutes.
- **Open clusters:** none of this directory; all sixteen clusters of the plan have reports. Ten units of the earlier study were not carried, because they concern the upkeep of a record of decisions: the nature of divergence between a record and practice, the closed list of remedies, the decision record, sampling and authority, the trace for reversal, frontier questions, earned authority on small samples, a stale record or eroded practice, text remedies, and reference points from adjacent automation.
- **Untested methods and norms:** outcome tests of Kepner–Tregoe, issue trees, the five whys, A3, 8D, the key assumptions check, and the premortem against later outcomes (13); completed staff work and fixed search times (15); how many alternatives are enough (09); a decision journal (03, 09).
- **Agents:** a reasoning budget crossed with an explicit plan on one agentic task set, plan drift over hundreds of steps, whether listing assumptions improves outcomes or cuts needless questions, and tree search on current reasoning models at an equal budget (14).
- **Asking and gates:** calibrated asking with real people in software tasks (14, 16); a gate's wrongful removals, intent questions blocked as searchable, a script-only test for "only a person knows", and the cost of delaying a needed question (16); the share of questions put to a person that a document could have answered (15).
- **Handoff and review:** a rule over fields against the agent's abstention for choosing what goes to the person, the minutes one blind verdict takes, and whether seeded cases are caught as often as real errors (11); an undo window against one-by-one approval and sampling (10); signs that tell consent from inattention (02).
- **Judges:** the minimal condition of independence, and whether the finding on self-correction holds for current reasoning models (04); inter-rater agreement on criteria of decision quality, and experiments between rule sets (12).
- **Freshness:** most model results here are 2025–2026 preprints, so a result should carry its model version and a date to test it again (04, 14).

## The cluster reports

| File | Title | Sources |
|--|--|--|
| `01-authority-boundary.md` | The boundary of authority: reversibility, cost of an error and widening of authority | 41 |
| `02-human-participation.md` | Human participation: default, silence and handoff | 31 |
| `03-measure-of-correctness.md` | The measure of correctness: decision quality, outcome and a wrong rule | 41 |
| `04-reliability-of-the-check.md` | Reliability of the check: noise, bias and independence of judges | 37 |
| `05-precedent-and-research.md` | Precedent, external research and the value of information | 55 |
| `06-responsibility-and-trust.md` | Responsibility, legitimacy and trust | 43 |
| `07-framing-and-knowledge.md` | Framing of the topic, power and the knowledge base | 43 |
| `08-decision-methods.md` | Methods of choice: normative, descriptive and multi-criteria | 51 |
| `09-finding-solutions.md` | Finding and working out a solution | 37 |
| `10-ai-agents-as-deciders.md` | LLM agents in the role of deciders | 38 |
| `11-human-review-that-catches.md` | Human review that catches errors: error share, seeded errors, selection and sampling | 43 |
| `12-criteria-of-a-correct-decision.md` | Criteria of a correct decision | 43 |
| `13-problem-framing-and-decomposition.md` | Problem framing and decomposition by people: which methods have an outcome test | 60 |
| `14-decomposition-and-planning-by-models.md` | Decomposition and planning by language-model agents | 52 |
| `15-help-seeking-and-completed-staff-work.md` | Help seeking, self-reliance and completed staff work | 50 |
| `16-gates-before-a-question.md` | Gates before a question reaches a person | 34 |

All sixteen files are in `research/problem-solving/`. The counts are the numbered entries of each source list; in 07 and 09, lettered parts such as 1a count under their number.

<!-- COMPLETE -->
