# Help seeking, self-reliance and completed staff work (cluster of questions 1–8)

## 1. Scope and method

- **Cluster:** "Help seeking, self-reliance and completed staff work", questions 1–8 of the map at `research/problem-solving/problem-solving-gaps-questions.md`.
- **Purpose:** to support a skill that lets an AI agent's question reach a person only when the agent cannot settle it from its own sources.
- **Date:** 2026-12-18. Findings about language models hold for the models each study names.
- **Norm and claim.** A *norm* is what an accepted document prescribes; it is named with its issuing document and with what was opened of it. A *claim* is what a test supports; it is named with its test. Where a search found no test of a norm's effect, the text says "no outcome evidence found".
- **Labels.** [people] marks a test on human participants, [LLM] a test on language models. "Inference" marks this report's own reasoning, which no source states. "Computed here" marks arithmetic this report did on a source's table; the session had no shell, so each such figure shows its inputs.
- **What was opened.** Every source in § 7 states what was opened: full text (or the pages named), abstract, a secondary page, or only a search listing. A finding seen only in a search listing is marked so where it is used.
- **Starting points.** Two earlier reports of this repository were handed over as starting points only: `research/2026-11-07_reader-intake-and-question-gate.md` and `research/idea-generation/05-curiosity-and-question-asking.md`. Sources taken from them were opened again before use. One measurement in the first report, made on one operator's stored agent sessions, is cited as that report's own data [49].
- **Tools that failed.** Springer, PubMed, APA PsycNet, Semantic Scholar, stackoverflow.com, the Wayback Machine and catb.org (expired certificate) refused the fetch. They were replaced by ERIC records, the Europe PMC interface, authors' copies, and a copy of an essay on GitHub; each replacement is named in § 7.

## 2. Consolidated finding

1. **The evidence does not support one rule for every question.** It supports sorting questions by what they ask for.
   - A fact that is written down is cheaper to find than to ask. In 17 Microsoft developers, searches that involved people took no less time than searches that did not [18] [people].
   - Intent, priorities, design rationale and authority to decide live with people. Residents reported 18 critical incidents of clinical uncertainty and a hierarchy of assistance that ended with the attending physician. Care was compromised in 12 of the incidents, 8 of them by delayed procedures or escalation of care; the abstract does not tie the harm to the order of consultation [22] [people].
2. **People err in both directions, and the asker's fears are inflated.**
   - In a geometry tutor, 73 % of students' actions broke a model of good help seeking. Clicking through hints was the largest error, at 33 % of actions [6] [people].
   - New developers and medical trainees asked late, to protect their credibility [17, 20, 21] [people].
   - Help seekers underestimated by as much as 50 % how likely others were to agree to a direct request [12] [people].
   - Observers rated advice seekers as more competent, more so on difficult tasks [13] [people].
3. **Completed staff work stands as a norm alone.**
   - It was first stated in a memorandum drafted for the U.S. Army's Provost Marshal General and printed in the *Army and Navy Journal* in January 1942 [1, 2].
   - Current doctrine carries its core: the Army's FM 6-0 of May 2022 tells staff to prepare recommendations "in a form that requires only the commander's approval or disapproval" [3].
   - No test of its effect was found. Its nearest tested kin is SBAR, whose last element is a recommendation: a systematic review found moderate evidence that it improves patient safety [23] [people].
   - Against it, the belief that one needs "solid data or solutions" before speaking up is one of five beliefs that explained silence at work beyond psychological safety [28] [people].
4. **No test was found of any fixed search time before asking.** The 15-minute and one-hour rules are norms [24, 30, 31, 32]. The nearest test is feedback that enforced deliberate help use in a tutor. It changed how students used help, and it did not improve their learning [7, 8] [people].
5. **How many questions already had a written answer depends on where one counts.**

   | Setting | Share |
   |--|--|
   | Stack Overflow, 2008–2014, all askers | 2.2 % [38] (computed here) |
   | Stack Overflow, askers under 100 reputation | 15.7 % [38] (computed here) |
   | Posts in one online course forum | 19.0–25.6 % [42] |
   | Bug reports, Eclipse and Firefox | 20 % and 30 % [40] |
   | One operator's agent sessions: the agent's own message held the answer or said where it stood | 35 % [49] |

   Community marking undercounts, and lenient annotation overcounts [38, 41].
6. **Language-model agents also err both ways, and no controlled test of a search-before-asking rule was found** [LLM].
   - Under-asking dominates when a required fact is missing [47, 48].
   - Over-asking follows strong prompts [44, 45].
   - Agents that explored first got about the same information with about a third fewer questions [44].
   - Trajectories that searched before asking passed 93.4 % of ambiguous checkpoints [46].
   - Both of the last two comparisons are observational.

## 3. Findings per question

### 3.1 Asking too early and too late; costs to the asker and the helper; executive and instrumental help seeking (Q1)

**Finding.** Both errors are measured, in different settings. In tutored learning the common error is asking too fast and too shallowly. In workplaces and clinical training it is asking too late. The costs askers expect are inflated. The costs helpers bear are real, but they are measured only as lost creativity and lost time.

**Asking too fast or too shallowly.**
- [people] Aleven, McLaren, Roll and Koedinger analyzed the logs of 49 students on the Geometry Cognitive Tutor [6].
  - 73 % of students' actions did not conform to their model of help seeking.
  - The errors split into Help Abuse 36 % (mostly Clicking Through Hints, 33 %), Help Avoidance 19 % and Try-Step Abuse 11 %.
  - Over 25,000 actions were clicks through hints, and 87 % of them took less than 2 seconds.
  - The rate of help-seeking errors correlated with post-test scores at partial r = −0.65, with pre-test partialled out. For Help Abuse alone the figure was −0.48.
  - Help Avoidance correlated only when each run of clicks counted as one action. Then it rose to 26 % of actions, with r = −0.38.
  - The model prescribes asking for a hint first when skill is low. Attempts it classed as avoiding help succeeded on 39 % of first actions, against 78 % for conforming attempts. After an error the figures were 29 % and 51 %.
  - Students seldom opened the tutor's glossary, its written reference.
  - The authors stress that the data are correlational.
- [people] A review of help in interactive learning environments reports that effective help use goes with better learning, yet learners do not use the help facilities effectively [9] (search listing only).

**Asking too late.**
- [people] Farnan and colleagues interviewed 50 internal-medicine residents. 42 of them reported 18 critical incidents of clinical uncertainty [22].
  - Residents followed a "hierarchy of assistance": colleagues and the literature first, senior residents and fellows next, the attending physician last.
  - Barriers to calling the attending included fear of losing autonomy, revealing gaps in knowledge, and "being a bother".
  - Care was compromised in 12 of the 18 incidents: delayed procedures or escalation of care (8), procedural complications (2), cardiac arrest (2).
  - The study is qualitative and has no comparison group.
- [people] Kennedy and colleagues observed teaching teams for 216 hours in three Canadian hospitals, with 124 team members, and held 36 video-vignette interviews [20].
  - Trainees weighed their professional credibility, not only the clinical question, when deciding whether to ask.
  - They used strategies such as saving requests for an opportune moment.
  - The companion paper found trainees reluctant to ask unless they judged it essential, and the authors link this to patient safety; it reports no patient outcomes [21].
- [people] Begel and Simon shadowed new developers in their first six months at Microsoft for two months [17]. Some asked a senior teammate, "only after flailing for a long time and spending many hours ineffectually trying to solve a problem." One said, "You can figure out something in five minutes by asking someone instead of spending a day of looking through code and design docs." The authors report that most new developers felt that asking exposed a lack of knowledge, and that this might lead their manager to reevaluate why they were hired.

**Costs the asker expects.**
- [people] Flynn and Lake ran six studies [12].
  - In the lab and in the field, help seekers underestimated by as much as 50 % the likelihood that others would agree to a direct request (Studies 1–3).
  - Assigning participants the seeker's or the helper's perspective produced the gap (Studies 4–5).
  - Seekers attended to the instrumental cost of saying yes rather than the social cost of saying no (Study 6).
- [people] Brooks, Gino and Schweitzer report that people avoid asking for advice for fear of seeming incompetent. Yet observers rated advice seekers as *more* competent [13]. The effect was stronger when the task was difficult, when the observer was the one asked, and when the advisor was an expert rather than a non-expert. *Inference:* a question that a search would answer is closer to the easy task, where the abstract reports the weaker effect.

**Costs the helper bears.**
- [people] In 291 employees of one division of a multinational, seeking help predicted the seeker's rated creativity [14]. Seekers also gave more help back, and giving help was negatively related to the giver's creativity. More help giving weakened the gain from seeking.
- [people] In a nine-month field study of a software team, engineers struggled to get their own work done because others constantly interrupted them [15]. A crisis mentality and rewards for individual heroics sustained the pattern, and changing how the engineers used their time raised the group's productivity (abstract only; the schedule of the intervention was not opened).
- [people] Chong and Siino observed two software teams for more than 40 hours and logged 242 interruptions [16].
  - The mean interruption lasted 1 min 55 s on the team that programmed in pairs and 2 min 45 s on the team that worked alone.
  - Interruptions started by others lasted 1 min 38 s and 2 min 23 s.
  - On the paired team, interruptions by others were mostly requests for information or help, task information, coordination and, occasionally, status requests.

**Asking for the answer or for help toward it.**
- Nelson-Le Gall distinguished *instrumental* help seeking from *executive* help seeking [11] (search listing only). Instrumental help seeking asks for the least support that lets one go on alone. Executive help seeking obtains the answer with the least effort.
- [people] A meta-analysis covered 108 studies (119 samples, N = 37,941 postsecondary students) [10] (search listing only).
  - Help seeking measured without a goal correlated very weakly and positively with achievement.
  - Executive and avoidant help seeking correlated negatively.
  - Instrumental and formal help seeking correlated positively.
  - The correlation values were not seen. All measures are self-reports, and the design is correlational.

**Teaching help seeking.**
- [people] The Help Tutor gave immediate feedback on help-seeking errors to 58 and then 67 students [7].
  - Help-seeking behavior improved in both studies.
  - The better help-seeking carried over to new content during the following month.
- [people] The authors' later summary reports that the feedback made students use help more deliberately. It did not produce better domain-level learning [8].

### 3.2 Completed staff work: first document, text, later doctrine, evidence (Q2)

**Finding.** Completed staff work is a norm. It was first stated in a 1942 memorandum and carried into Army training material and current doctrine. No test of its effect was found.

**The first document.**
- GovLeaders reproduces the memorandum [1].
  - It was drafted for the Provost Marshal General, U.S. Army, by "Colonel Archer J. Lerch, Deputy Provost General."
  - It was published in the *Army and Navy Journal* on January 29, 1942.
- An Army action-officer lesson prints a version "condensed and edited from the original" [2].
  - It credits Col Archer L. Lerch.
  - It cites *Army and Navy Journal* 79 (January 1942): 582.
- The two disagree on the middle initial and give the date at different precision. The *Journal* page itself was not opened.
- Wikipedia records other origin accounts [4]:
  - a memo by Brigadier General George A. Rehm credits General MacArthur's headquarters;
  - a 1980 oral history of James Webb credits President Truman.
  - It names the *Army Information Digest* of January 1953 and *Municipal Police Administration* (1961, pp. 80–83) as carriers.

**What the text requires of the subordinate** [1, 2].
- *Definition.* "'Completed Staff Work' is the study of a problem, and presentation of a solution" in such form that the chief only approves or disapproves [1].
- *Work out the details yourself.* "You should not consult your chief in determining those details, no matter how perplexing they may be. Instead, uncover the details yourself, and consult with other staff officers" [2].
- *Advise; do not ask.* "When faced with a difficult problem, the first impulse of an inexperienced and frustrated staff officer is to ask the chief what to do… Resist that impulse" [2]. "It is your job to advise your chief what he ought to do, not to ask him what you ought to do." "He needs answers, not questions" [1].
- *One proposal, in final form.* Study, write, restudy and rewrite until you arrive at a single proposed action [2]. A memorandum *to* the chief is not completed staff work. One written for the chief to send *to someone else* is [1, 2].
- *Drafts.* A rough draft is allowed, but "the rough draft must not be a half-baked idea" [1]. It must not be "a means to shift the burden of completing the action onto the chief" [2].
- *The final test.* "If you were the chief would you be willing to sign the paper you have prepared" and stake your reputation on its being right? If not, take it back [1, 2].
- *Who gains.* The memo admits the trade: completed staff work "may result in more work for the staff officer, but it results in more freedom for the chief" [1].

**Later documents that carry it.**
- *Army action-officer lesson, "Lesson 2: Staff Work"* [2]. It is undated in the pages opened, and the host's file name carries 2002. Its content "derives largely from US Army staff doctrine advanced by the Command and General College at Fort Leavenworth."
  - It defines completed staff work as a single proposed recommendation that has been thoroughly analyzed, has been coordinated, represents the best recommendation possible, simply requires approval or disapproval, and is prepared in final form for signature.
  - Among its non-examples: "Submitting alternatives but failing to recommend the best course of action."
  - It claims that completed staff work "Improves quality of decisions" and "Saves time." It gives no data for either.
  - It also softens the doctrine. "Half a century later" the chief is "more likely to provide guidance," and "The chief may be the only one who knows the details."
  - It tells the officer to clarify a tasking at once: "Don't be afraid; if you don't understand, ask for clarification."
- *FM 6-0, Commander and Staff Organization and Operations (May 2022), para. 2-20* [3]: "Staff members prepare recommendations in a form that requires only the commander's approval or disapproval." The manual was read through a third-party viewer, covering the preface to the middle of Chapter 2. Its appendix on staff studies was not opened.
- *Air Force Handbook 33-337, The Tongue and Quill (1997)* says of the staff study: "just be sure you have 'completed staff work'" [5] (search listing only).

**Outcome evidence.** No outcome evidence was found.
- A search for empirical studies of completed staff work returned practitioner pages without data.
- The Wikipedia article references no evaluation [4].
- The Army lesson asserts its advantages without evidence [2].

### 3.3 Kindred professional norms and their outcome evidence (Q3)

**Finding.** Of the norms that tell a person to search first or to bring a recommendation, only SBAR has outcome tests, and those test the whole tool, not its recommendation step. The others are norms without outcome evidence, or have tests of something else: what helpers prefer, or how well intent is understood.

| Norm | Issuing document (what was opened) | What it tells the asker | Outcome evidence |
|--|--|--|--|
| SBAR: Situation, Background, Assessment, Recommendation | Its originating document was not opened. The account here is a systematic review's [23] (abstract) | Structure a call or handover and end it with a recommendation | [people] 8 before–after studies and 3 controlled trials. Of 26 patient outcomes, 8 improved significantly, 11 improved without a test, 6 did not change, and 1 fell descriptively. "Moderate evidence" for patient safety, especially for telephone communication. The abstract names no study that isolates the recommendation step |
| Declaring an incident | Google, *Site Reliability Engineering*, ch. 14 "Managing Incidents" (2017) [24] (full chapter) | Declare an incident if a second team is needed, if the outage is visible to customers, or if the issue is "unsolved even after an hour's concentrated analysis". "It is better to declare an incident early" | None in the chapter |
| Search before asking a community | Raymond and Moen, *How To Ask Questions The Smart Way* [25] (full text of a copy) | Seven steps "Before You Ask": search the forum's archives, search the Web, read the manual, read a FAQ, try inspection or experiment, ask a skilled friend, read the source. Then "display the fact that you have done these things first" and "Describe the research you did" | None found |
| Contents of a bug report | No norm document. A survey of helpers [26] (first page) | Not applicable | [people] 466 responses. Most developers counted steps to reproduce, stack traces and test cases as helpful, and these were the hardest for users to provide. This is a preference survey, not an outcome test |
| Commander's intent (mission command) | Doctrine not opened. One field study [27] (article text on a third-party page) | Subordinates act within the stated intent when orders no longer fit | [people] 4 battalions, 32 episodes. Company commanders' responses matched the battalion commander's intent in 17 (53 %), or in 11 (34 %) after the author discounted coincidental or loose matches. Unsuccessful commanders generally did not refer to the intent statement. Time in command was not linked to matching. This tests the transmission of intent, not mission command against an alternative |
| "Bring solutions, not problems" | No issuing document. Research on employee voice [28] (secondary summary), [29] (search listing only) | Speak up with a solution | [people] Offering a solution raised raters' evaluations of the speaker through liking and perceived constructiveness [29]. Against it: "need solid data or solutions" is one of five implicit beliefs, alongside "don't bypass the boss upward" and others. Together the five explained a further 12 % of variance in silence (β = 0.39) after psychological safety, leader openness and leader abusiveness were controlled; Study 4 had 94 employed executive-MBA students [28] |
| Fixed search time before asking | See § 3.5 | | None found |

### 3.4 Newcomers, developer interruptions and the cost of a question (Q4)

**Finding.** In the studies opened, asking a person was not faster than searching. Knowledge of design lived mostly with people, because developers distrusted the documents. Newcomers asked late. The person asked pays in interruptions that averaged 1.5 to 2.5 minutes, and in the work of resuming. No study measured how long developers search before they ask.

**Information needs** [people] [18]. Ko, DeLine and Venolia observed 17 Microsoft developers in 90-minute sessions and surveyed 42 more.
- *Search times.* Median search times per type of information ran from 0 to 7 minutes. Maxima reached 49 minutes, and the maxima include searches that were put off.
- *People against other sources.* Search times did not differ between sources that involved people and sources that did not (F(1, 339) = .07, p > .05).
- *Unavailable people.* Some searches were put off because they "depended on a person known to be unavailable."
- *Where design knowledge lived.* It was scattered across design documents, bug reports and personal notebooks. Developers "rarely searched these sources, because such sources were thought to be inaccurate and out of date."
- *The cost of missing it.* All but two developers put off decisions because of missing design knowledge.
- *Who answered.* Coworkers were the most frequent source for "What have my coworkers been doing?" (20 observed searches) and for "What are the implications of this change?" (13).

**Newcomers** [people] [17].
- The pattern of asking late is set out in § 3.1.
- An official mentor "often simply pointed Subject V at resources and documentation – sometimes incorrectly so."
- The authors propose tools that tell novices "to get up and ask someone for help at the moment they really need it."

**The cost to the person asked** [people].
- Interruptions started by others averaged 1 min 38 s on one team and 2 min 23 s on the other [16].
- Of 10,000 recorded sessions of 86 programmers, only 10 % began coding within a minute of resuming, and only 7 % began editing without first navigating elsewhere; a survey of 414 programmers accompanied the logs [19] (search listing only).
- A software group's collective use of time kept it in a "time famine". The abstract ascribes the famine to a crisis mentality and rewards for individual heroics, and does not name interruption; changing how the engineers used their time raised the group's productivity [15].

**How long people search before asking.** No measurement was found. Ko's times are per search, not time before asking [18]. The figures that circulate, 15, 20, 30 and 60 minutes, are rules of thumb [30, 31, 32] (§ 3.5).

### 3.5 Fixed search time before asking, and a record of what was tried (Q5)

**Finding.** Rules that fix a time of own search before asking are norms without outcome evidence. The nearest tests are on learning, not on finishing a task, and on what helpers prefer, not on outcomes.

**Norms.**
- *Matt Ringel, Akamai, "You Must Try, and Then You Must Ask"* (October 2013 by its URL; read through a secondary page [30]): when stuck, work 15 more minutes, document everything you try, then ask. "By explicitly taking enough time, everyone saves time." The page cites no data.
- *Intercom's customer support team* (Brennan, 2021) [31]: "Take 15 minutes to solve the problem any way you can." Then "you must ask someone," and bring the context gathered. No data.
- *I. M. Wright, "Hard Code" column* (2019) [32]: search for about 20 minutes, and ask "the moment you think you'll be stuck for an hour or longer."
  - Its cost model holds that "Getting help delivers value at roughly 2.5 times the normal cost."
  - The 2.5 rests on an assumption that the helper earns 50 % more, not on data.
  - A request should state what you tried, what happened against what you expected, and where you already looked.
- *Google SRE* [24]: one hour of concentrated analysis without a solution is a criterion for declaring an incident.

**Outcome evidence.** No study was found that tests a fixed search time on the number of questions, the time to an answer or the quality of answers, in people or in models.

**Nearest tests on people.**
- [people] *Enforced deliberate help use.* Feedback from the Help Tutor improved help-seeking behavior in 58 and 67 students [7], without better domain-level learning [8].
- [people] *Struggle first, then instruction.*
  - A meta-analysis of 53 studies (166 comparisons) found problem solving followed by instruction better than the reverse for learning: Hedges' g = 0.36, 95 % CI [0.20, 0.51] [34].
  - The effect was 0.37–0.58 when the design followed Productive Failure closely.
  - For grades 2–5 and for domain-general skills, the effect favored instruction first.
  - The outcome is learning, not task completion, so for an agent this is transfer.
- [people] *A record of what was tried.* The My Digital Hand help queue asked students for "what steps they have taken thus far" [33] (search listing only).
  - Analyses of its records found that students mostly described their problems with insufficient detail, and preferred to explain orally to the teaching assistant.
  - Most made no commit or forum post in the hour before office hours, and only 27 % made commits while waiting.
- [people] *What helpers want from a record.* Developers wanted steps to reproduce, stack traces and test cases, and reporters found these hardest to supply [26].

**Tests on language models.**
- [LLM] *Exploring before asking (Ambig-SWE)* [44]. The tasks were underspecified SWE-bench Verified issues.
  - The user was simulated by GPT-4o, answered only from the withheld text, and was capped at three turns.
  - Claude Sonnet models explored "the codebase first, then asking only what cannot be independently discovered." Deepseek and Qwen asked at once.
  - Claude Sonnet 4 reached an information gain of 0.171 with 4.03 questions per interaction. Qwen 3 Coder reached 0.179 with 6.02, and the two resolved similar shares of tasks (41.8 % and 46 %).
  - After the user gave Qwen 3 Coder file locations, it went on to "re-explore the code and come across the same information by itself."
  - The comparison is between models, not a controlled test of a rule.
- [LLM] *Searching before asking (DiscoBench)* [46]. Nine models were scored on 146 ambiguous checkpoints of a deep-search benchmark.
  - Trajectories that searched and then asked passed 93.4 % of checkpoints on average (range 83.7–98.6 %).
  - Trajectories that guessed after three or fewer searches passed 56.5 %. Those that guessed after more searches passed 51.9 %.
  - Asking before any search was too rare to report (0–7 trajectories per model).
  - The profiles were assigned after the fact, so the comparison is observational.
  - Removing the search tool cut one model's end-to-end accuracy from 43.1 % to 2.4 %.
  - The simulated user and the judge were language models.

### 3.6 Facts people rightly ask for (Q6)

**Finding.** The one norm opened that lists when to ask names facts no document holds: the requirement, conflicting priorities, deviation from earlier guidance, and what the decision maker knows or has decided. Tests on people confirm that such facts — intent, rationale, the implications of a change — live with people and are poorly transmitted in writing. No test was found that sorts questions by kind of fact and measures which share a document could have answered. In models, failing to ask for a missing fact is the more common error.

**The norm** [2]. The Army lesson tells the officer to seek guidance:
- "when you must" clarify the requirement, resolve conflicting priorities, reconcile a deviation from previous guidance, or complete the task in little time;
- and when the decision maker has information you need, strong views about the issue, a commitment to a course of action, or expertise on the subject.

Its order of sources:
1. First, deduce guidance from information sources: the organization's mission and goals, regulations, policies, standard operating procedures, and the commander's intent, management style and personality.
2. Only then consult the people who originated the tasking.

**Evidence on people.**
- [people] *Design knowledge.* Developers sought four kinds: the purpose of code, the intended behavior, why it was implemented that way, and the implications of a change. They obtained it mainly from the code's author or from coworkers, and put off decisions without it [18].
- [people] *Intent.* Written intent statements carried the commander's intent into subordinates' decisions in 17 (53 %) or 11 (34 %) of 32 episodes [27].
- [people] *Clinical judgment.* In 18 reported incidents of resident uncertainty, care was compromised in 12. Residents described a hierarchy of assistance that ended with the attending, and the abstract does not tie the harm to that order [22].
- *Requirements elicitation.* Sutcliffe and Sawyer review elicitation with a framework of how "known" a requirement is and with Common Ground theory, and close on "unknown unknown" requirements [50] (abstract). The abstract reports no test that separates facts a document holds from facts only a stakeholder holds.

**Evidence on models.**
- [LLM] *MuddleBench* [47] crosses two things: whether the wording of a request is ambiguous but resolved by its context, and whether a required argument is missing.
  - Fourteen models barely changed their asking with ambiguity (ΔA ≈ 0).
  - They raised it with missing information by only .13 to .61, against an ideal of 1.
  - When they did ask, at least 91 % of questions requested the missing argument.
  - Zero-shot asking on requests whose context resolved the ambiguity ran about 0.05 across eight models. Fine-tuning on clear items only raised it to 0.18, mostly with questions about wording the context resolved.
- [LLM] *Ambig-DS* [48] covers data-science tasks.
  - Failures were mostly silent commitments to a wrong target or metric.
  - Permissive prompts caused asking on clear tasks. Conservative prompts caused silent defaulting on ambiguous ones (abstract).
- *Inference.* A gate that sorts a question by the kind of fact it asks for, written fact against intent, priority, rationale or authority, follows the Army norm. No test of such sorting was found.

### 3.7 Upward delegation (Q7)

**Finding.** No study measured how common upward delegation is, and no tested remedy was found. Experiments on people find the driver: passing a choice that affects others to someone else, in order to shed responsibility and blame.

- *The norm.* Oncken and Wass, "Management Time: Who's Got the Monkey?" (*Harvard Business Review* 1974, reprinted 1999) [37]. It opens: "Why is it that managers are typically running out of time while their subordinates are typically running out of work?" Only the introduction was opened. The Army lesson lists it among its sources [2].
- *Prevalence.* A search for studies of how often subordinates escalate decisions they could take found practitioner material only.
- [people] *Passing the buck* [35].
  - People delegated choices for others more than choices for themselves, especially choices with potentially negative consequences.
  - The motive was to avoid feeling responsible or being blamed, not to avoid a difficult choice, and it did not extend to delaying or flipping a coin.
  - People delegated only to those who could assume responsibility, regardless of expertise.
  - The press release adds that people avoided delegating when they would remain officially responsible, and avoided delegating to subordinates.
- [people] *Responsibility aversion* [36].
  - Most subjects were less willing to choose between a risky and a safe option when the choice also set the group's payoff.
  - This aversion was not associated with how often they kept or delegated decisions overall.
  - It was driven by a higher demand for certainty about the best action when others' welfare was affected.
  - It predicted leadership scores in a new sample (Spearman r = 0.44, P = 0.004).
- [people] "Don't bypass the boss upward" is one of the implicit beliefs that predict silence [28]. Residents went to the attending last [22].
- *What reduced it.* No test was found. *Inference:* people avoided passing the buck when they remained officially responsible [35]. That points to named ownership of a decision as a lever, untested as an intervention.
- *Agents.* In one operator's stored agent sessions, 18 of 79 questions put to him (23 %) were decisions the agent could have taken itself: it said which way it would go, and the step was its own to take and undo. He approved 13 of them and changed the plan in 2 [49]. One operator, one language model as the only rater, no control.
- [LLM] *Asking when told to ask.* A coding-agent baseline with Claude Sonnet 4.5, told to ask, did so on 496 of 500 tasks [45]. Under strong encouragement to ask, Llama 3.1 70B asked on 0.93 of fully specified tasks, up from 0.46 [44].

### 3.8 The share of questions whose answer was already written down (Q8)

**Finding.** Measured shares run from 2 % to about 30 % of questions or reports, by setting. They are higher among newcomers, and highest in a small course forum. In each study a community, a developer or a group of researchers marked the earlier item. No study found counts help-desk tickets or internal-chat questions against a knowledge base with a stated method; the nearest is one operator's agent sessions.

| Setting | Share whose answer or report already existed | How "already written" was established | Source |
|--|--|--|--|
| Stack Overflow, Aug 2008 – Sep 2014 | 2.2 % (132,809 of 5,982,009 questions, computed here from Table 1). The text says "on average 4-5%", and the monthly ratio in its Figure 1 stays below 3 % | Closed as a duplicate: users with 15 reputation flag it, and users with more than 3,000 reputation or moderators close it. 65 % took more than a day to close | [38] |
| Same, by the asker's reputation | under 100: 15.7 % (50,384 of 320,430); 100–1,000: 3.4 % (42,170 of 1,258,626); 1,000–10,000: 1.3 % (33,653 of 2,617,606); over 10,000: 0.37 % (6,602 of 1,785,347) (computed here) | As above | [38] |
| Stack Overflow closed questions, 2008–2012 | About 3 % of questions closed; "Exact Duplicate" among the two most common reasons | Community closing | [39] (search listing only) |
| Twelve StackExchange subforums (CQADupStack) | 1.52 % (Wordpress) to 9.31 % (English) of threads | User annotations "not guaranteed to be perfect". A study cited there found that annotating 0.0003 % of question pairs could raise the number of duplicates by about 45 % | [41], citing the dataset |
| Georgia Tech online AI course, Piazza, assignment 2 | 25.6 % of posts (50 of 195) in spring 2017; 17.8 % (30 of 168) in spring 2019, after a tool that suggests earlier posts while the student types (one-sided z-test p = 0.0392; different cohorts) | Eight researchers clustered shuffled posts, blind to semester | [42] |
| Same program, fall 2017, assignment 1 | 34 of 179 posts (19.0 %, computed here) had at least one earlier duplicate | Gold-standard labels | [42] |
| ANU web design course, Piazza 2015–2018 | About 42 % of questions have duplicates. When a question has at least one duplicate, "there are at least 4 of them on average" | Annotators: two questions are duplicates if "the exact same answer" answers both. Questions whose answer changes by year were still counted | [41] |
| Eclipse bug tracker, Oct 2001 – Aug 2005 | 20 % of 18,165 reports resolved DUPLICATE | A developer marks the report a duplicate of an existing one | [40] |
| Firefox bug tracker, May 2003 – Aug 2005 | 30 % of 2,013 reports | As above | [40] |
| One operator's coding-agent sessions | In 28 of 79 questions put to him (35 %), the agent's own message already held the answer or said where it stood | One language model classified each question from the end of the agent's message and the start of the reply | [49] |
| [LLM] Battleship, 18 boards | 40 % (CodeLlama) and 33 % (GPT-4) of valid model questions had zero expected information gain, "redundant with respect to information already revealed in the board"; 97 % of human questions were informative | Computed expected information gain | [43] |

**Reading the ANU figure.** *Computed here, an inference from the paper's two numbers.* If each group of duplicates holds four or more questions, at least three in four came after an earlier one. That makes at least about 31 % of all questions (0.42 × 3/4) asked after an equivalent question. The count of year-varying answers as duplicates pushes the true share of answerable questions lower.

**Why duplicates are asked** [38]. A manual reading of 600 sampled duplicates names reasons that include not searching first, titles that do not match, a different domain for a similar task, an earlier question too long to read easily, and an earlier question too brief to recognize. The pages opened give no shares.

## 4. Where the findings pull against each other

- **Self-reliance against early asking.**
  - Completed staff work tells the officer not to consult the chief on details, "no matter how perplexing" [1, 2].
  - Clinical studies find trainees delaying requests to protect their credibility [20, 21], and compromised care in 12 of 18 incidents of resident uncertainty, from residents whose hierarchy of assistance ended with the attending; the abstract does not tie the harm to that order [22].
  - The same Army lesson tells the officer to ask at once when a tasking is unclear, and lists when guidance must be sought [2].
  - The two sides agree once questions are sorted: details a staff officer can uncover go one way, judgment and intent go the other. No study tests that sorting.
- **What asking signals.** Observers rated advice seekers as more competent [13]. In the field, newcomers and trainees believed asking would expose them [17, 20]. The effect on observers was weaker on easy tasks.
- **Bringing a solution.** The completed-staff-work norm, SBAR's recommendation and one voice study favor a solution with the problem [1, 23, 29]. Believing that one needs a solution before speaking up predicts silence [28].
- **Struggle first, for what outcome.** Problem solving before instruction helps learning [34]. Enforced deliberate help use changed behavior without better learning [7, 8]. In patient care, delayed procedures or escalation made up 8 of the 12 incidents with compromised care [22]. An agent's outcome is the task, not its own learning, so the learning results transfer weakly.
- **Models under-ask and over-ask.**
  - Under-asking dominates when a required argument is missing [47], and conservative prompts lead to silent defaults [48].
  - Strong encouragement or an instruction to ask produces asking on nearly every task [44, 45].
  - A rule that only suppresses questions would worsen the first error.

## 5. Open questions / further work

- **Completed staff work has no outcome test.** No study was found that compares staff work submitted as a finished recommendation with work submitted as questions, on decision quality or time. The *Army and Navy Journal* page of 1942, the appendix of FM 6-0 on staff studies, and the 1997 *Tongue and Quill* were not opened.
- **No test of a fixed search time.** No study tests a 15-minute, 20-minute or one-hour rule against no rule, on the number of questions, the time to an answer or the answer's quality. No study measures how long developers search before they ask.
- **No prevalence of upward delegation, and no tested remedy.** Searches found practitioner material only. Steffel and colleagues' experiment-level rates and Edelson and colleagues' full results were not opened beyond the first page and the summary page.
- **Help desks and internal chat.** No study with a stated method counts how many help-desk tickets or chat questions a knowledge base already answered. Ackerman's field study of Answer Garden (1998) was seen only in a search listing.
- **No test that sorts questions by kind of fact.** No study was found that measures, for questions put to a person, which share a document held and which only the person could answer. Sutcliffe and Sawyer was opened as an abstract alone.
- **No controlled test on models.** No study assigns a language-model agent a search-before-asking rule, or a recommendation-with-the-question rule, at random and measures avoidable questions together with wrong silent assumptions. The model comparisons found are observational [44, 46].
- **Sources not opened in full.**
  - The meta-analysis of academic help seeking [10]: its correlations were not seen.
  - Whiting and colleagues [29] and Detert and Edmondson [28]: the original papers were not opened.
  - Perlow's intervention [15]: its details were not opened.
  - Parnin and Rugaber [19].
  - The SBAR review [23] beyond its abstract.
  - The 2016 Help Tutor paper [8] beyond its abstract.
  - The original Akamai post [30].

## 6. Candidate rules

Each rule gives:
- the instruction to an agent;
- whether it stands as a norm or on a test;
- the test on people and its result;
- the test on language models and its result, where one exists;
- the conditions of those tests;
- the outcome that would refute its usefulness for an agent.

**1. Search your own sources before asking, and ask only what they leave open**

- *Instruction:* "Before a question goes to the person, search every source you can read for its answer — the task's files and records, the person's earlier answers, the documentation — and put to the person only the part that search leaves open, saying where you looked."
- *Standing:* norm. Sources: "Before You Ask" in Raymond and Moen [25]; completed staff work [1, 2]; the Army lesson's order of sources of guidance [2]. No outcome test of the rule was found.
- *[people]:* no controlled test. Base rates of avoidable questions:
  - 2.2 % of Stack Overflow questions overall, and 15.7 % from askers under 100 reputation [38];
  - 19.0–25.6 % of posts in one online course forum [42];
  - 20–30 % of bug reports [40].
  - In 17 developers, searches involving people took no less time than other searches [18].
- *[LLM]:* no controlled test. Observational results:
  - models that explored first got about the same information with 4.03 questions where another model asked 6.02 [44];
  - trajectories that searched and then asked passed 93.4 % of ambiguous checkpoints, against 56.5 % for guessing after three or fewer searches [46];
  - 33–40 % of model questions in Battleship asked what the board already showed [43].
- *Conditions:*
  - Stack Overflow 2008–2014, labeled by community closing;
  - one online master's course over two semesters with different cohorts;
  - two open-source bug trackers, 2001–2005;
  - SWE-bench issues with a GPT-4o user capped at three turns;
  - a deep-search benchmark with a language-model user and judge;
  - 18 Battleship boards.
- *Refuted for an agent if,* on tasks where some of the agent's questions are answered in its sources:
  - an agent under the rule asks no fewer of those questions than one without it at equal budget; or
  - it asks fewer questions about intent or priority and replaces them with guesses; or
  - its searches cost the person more waiting time than the questions they remove.

**2. Ask early what only the person holds**

- *Instruction:* "When the open question concerns the person's intent, priorities among goals, authority to decide, a fact held only in someone's head, or the reason behind an earlier decision, ask it before acting on a guess; do not hold it back to look self-reliant."
- *Standing:* the norm is the Army lesson's "When to seek guidance" [2] and the SRE advice to "declare an incident early" [24]. Tests on people show that askers delay and overrate the cost of asking; the clinical study opened does not tie its harms to a delay in asking.
- *[people]:*
  - In 18 reported incidents of resident uncertainty, care was compromised in 12. Residents described a hierarchy of assistance that ended with the attending, and the abstract does not tie the harm to that order [22].
  - Trainees delayed asking to protect their credibility [20, 21].
  - Askers underestimated compliance by up to 50 % [12].
  - Advice seekers were judged more competent, more so on difficult tasks [13].
  - Written intent matched subordinates' decisions in 53 % or 34 % of 32 episodes [27].
  - All but two of 17 developers put off decisions for lack of design knowledge held by people [18].
- *[LLM]:*
  - Missing information raised fourteen models' asking by only .13–.61, against an ideal of 1 [47].
  - Conservative prompts led agents to commit silently to wrong targets or metrics [48].
  - A separate agent that decided whether to ask resolved 69.4 % of underspecified issues with both models tested. A single prompted agent resolved 61.2–61.6 %, the agent without asking 54.8 % (one model), and the agent with fully specified issues 70.8–72.8 % [45].
- *Conditions:*
  - The clinical studies are qualitative, in Canadian and U.S. teaching hospitals.
  - The compliance studies ran in the lab and in the field with small requests. The settings of the competence study were not seen beyond its abstract.
  - The intent study used four U.S. Army battalions in a garrison exercise.
  - The model tests used simulated users answering from withheld text, capped at three turns.
- *Refuted for an agent if,* with real persons:
  - asking these questions early leads to no fewer wrong outcomes than stating an assumption and proceeding; or
  - the persons judge the questions a burden that outweighs the gain.

**3. Put the question with a recommendation (completed staff work)**

- *Instruction:* "Put each question with what you found, what you tried, the options with their consequences and the one you recommend, so the person can approve, reject or correct it in one reply; if you cannot recommend one, name the fact that would let you."
- *Standing:* norm. Sources: the Lerch memorandum of 1942 [1, 2]; FM 6-0 (2022), para. 2-20 [3]; the "Recommendation" of SBAR [23]. No test of completed staff work itself was found. SBAR's tests cover the whole tool.
- *[people]:*
  - SBAR implementation: "moderate evidence" for patient safety from 8 before–after studies and 3 controlled trials, with 8 of 26 outcomes significantly improved [23].
  - Offering a solution raised evaluations of the speaker [29] (search listing only).
  - Counter-evidence: the belief that one needs solid data or solutions before speaking up is among five beliefs that explained a further 12 % of variance in silence [28].
- *[LLM]:* no test found that compares a question carrying a recommendation with a bare question.
- *Conditions:* the SBAR studies are handovers and calls in primary care, secondary care and nursing homes, mostly before–after designs. The voice studies are surveys and rating studies of employees and MBA students.
- *Refuted for an agent if:*
  - persons approve a wrong recommendation more often than they correct it; or
  - the requirement delays or suppresses questions that had to be asked; or
  - the time to a decision does not fall compared with bare questions.

**4. Fix the search budget in advance, and shorten it when delay can do harm**

- *Instruction:* "Before searching, fix a budget in proportion to the cost of the person's time and to the stakes; when it runs out without an answer, ask with a record of what was searched; when delay could cause harm that cannot be undone, ask at once."
- *Standing:* norm only, with no outcome evidence for any fixed time. Sources: Ringel's 15 minutes [30], Intercom's 15 minutes [31], the "Hard Code" column's 20 minutes and its assumed 2.5-fold cost of help [32], SRE's one hour [24].
- *[people]:*
  - Feedback that enforced deliberate help use changed the behavior of 58 and 67 students, without better domain learning [7, 8].
  - Problem solving before instruction helped learning: g = 0.36, 53 studies [34].
  - In 8 of the 12 incidents of resident uncertainty with compromised care, the harm was a delayed procedure or escalation [22].
- *[LLM]:* no test of a fixed budget. Removing search tools cut one model's accuracy from 43.1 % to 2.4 % [46].
- *Conditions:*
  - school geometry tutoring;
  - learning outcomes in 53 studies, favoring instruction first for grades 2–5;
  - qualitative clinical incidents;
  - one deep-search benchmark.
- *Refuted for an agent if,* across budgets of zero, short and long on tasks with a person:
  - a fixed budget does not lower the avoidable questions, or the sum of the person's minutes and the agent's time to a correct result, compared with no budget; or
  - it delays questions on which harm depends.

**5. Decide what is yours; do not pass a decision back to escape blame**

- *Instruction:* "If a step lies within your authority, can be undone, and your sources settle it, take it and report it; put a decision to the person only when it lies outside your authority, cannot be undone, or turns on the person's intent."
- *Standing:* the norm comes from Oncken and Wass [37] and completed staff work [1]. Tests on people describe the driver. None tests a remedy.
- *[people]:*
  - People passed choices affecting others to someone else to shed responsibility and blame, and only to someone who could assume it [35].
  - Responsibility aversion was driven by a higher demand for certainty when others were affected, and it predicted leadership scores out of sample (r = 0.44) [36].
- *[LLM] and agent sessions:*
  - In one operator's sessions, 18 of 79 questions (23 %) were the agent's own to decide. He approved 13 and changed the plan in 2 [49].
  - A baseline told to ask asked on 496 of 500 tasks [45].
  - Under strong encouragement one model asked on 0.93 of fully specified tasks [44].
- *Conditions:*
  - choice experiments: Steffel's stakes were not seen beyond the abstract, and Edelson's choices carried monetary payoffs;
  - one operator's sessions classified by one language model, with no control;
  - SWE-bench variants with simulated users.
- *Refuted for an agent if:*
  - the person reverses decisions taken under the rule more often than he would have answered the replaced questions against the agent's stated default; or
  - undoing those decisions costs more than the person's time the rule saves.

**6. Make the record of what was searched specific**

- *Instruction:* "When you ask after a search, name each place you looked, what you found there, and why it did not settle the question; a field filled with a general sentence does not count as a record."
- *Standing:* norm. Sources: Raymond and Moen [25], Ringel [30], the "Hard Code" column [32]. The evidence is descriptive only.
- *[people]:*
  - Most developers counted steps to reproduce, stack traces and test cases as helpful, and these were the hardest for users to provide (466 responses) [26].
  - A help-queue form that asked for the steps taken drew brief and vague descriptions [33] (search listing only).
- *[LLM]:* none found.
- *Conditions:* developer and reporter surveys of three open-source projects; one university's programming courses.
- *Refuted for an agent if,* compared with a bare question:
  - a specific record does not shorten the person's time to an answer; or
  - it does not raise the rate at which the person points to a source the agent missed.

**7. Keep the person's answers where the next search will find them**

- *Instruction:* "Record each answer the person gives, with its date and the question it answered, and search those records first before the next question."
- *Standing:* weak test on people; no test on models.
- *[people]:*
  - In one course, duplicate posts fell from 25.6 % to 17.8 % across two semesters after a tool began suggesting earlier posts as students typed (p = 0.0392; different cohorts) [42].
  - Repeated questions are common where earlier answers are kept but not found [38, 40, 41].
- *[LLM]:* none found in this cluster.
- *Conditions:* one online master's course; one assignment per semester.
- *Refuted for an agent if:*
  - reusing recorded answers leads the agent to act on an answer that no longer holds more often than it removes repeated questions; or
  - the person spends more time correcting stale answers than answering repeats.

## 7. Sources

Each entry gives the citation, the locator, what was opened, and the main limit.

1. Lerch, A. L. (memorandum for the Provost Marshal General, U.S. Army) — "Completed Staff Work" — *Army and Navy Journal*, January 1942, as reproduced by GovLeaders · https://govleaders.org/completed-staff-work.php · opened: full text of the reproduction (quoted in short passages) — limit: a reproduction; the page gives January 29, 1942 and "Archer J. Lerch"; the original journal page was not opened.
2. U.S. Army — "Lesson 2: Staff Work" (action-officer course material; content "derives largely from US Army staff doctrine advanced by the Command and General College at Fort Leavenworth") · https://bootcampmilitaryfitnessinstitute.com/wp-content/uploads/2015/07/11-lesson-2-staff-work-walt-2002.pdf · opened: full text, pp. 2-1 to 2-4, 2-9 to 2-10, 2-17 to 2-20, 2-23 — limit: hosted by a third party; issuing school and date not stated in the pages opened; prints the 1942 memorandum "condensed and edited", citing *Army and Navy Journal* 79 (January 1942): 582.
3. Headquarters, Department of the Army — FM 6-0, *Commander and Staff Organization and Operations*, May 2022 · https://www.regsovereasy.com/viewer/fm-6-0 · opened: the preface through part of Chapter 2 (first 100,000 characters of a third-party viewer); para. 2-20 quoted — limit: not the official armypubs PDF; Appendix A on staff studies not opened.
4. Wikipedia — "Completed staff work" · https://en.wikipedia.org/wiki/Completed_staff_work · opened: full page — limit: a tertiary source; used for origin accounts and carriers only.
5. U.S. Air Force — AFH 33-337, *The Tongue and Quill*, 30 June 1997 · https://ia801607.us.archive.org/1/items/the-tongue-and-quill/The%20Tongue%20and%20Quill.pdf · opened: search listing only — limit: the quoted sentence was not seen in the document.
6. Aleven, V., McLaren, B., Roll, I., & Koedinger, K. — Toward meta-cognitive tutoring: a model of help seeking with a Cognitive Tutor — *International Journal of Artificial Intelligence in Education* 16(2), 101–128, 2006 · https://www.cs.cmu.edu/~bmclaren/pubs/AlevenEtAl-TowardMetaCognitiveTutoring-IJAIED2006.pdf · opened: full text, pp. 116–121 — limit: one tutor, high-school geometry, logs of 49 students; correlational, as the authors state.
7. Roll, I., Aleven, V., McLaren, B. M., & Koedinger, K. R. — Improving students' help-seeking skills using metacognitive feedback in an intelligent tutoring system — *Learning and Instruction* 21(2), 267–280, 2011 · https://eric.ed.gov/?id=EJ908875 · opened: abstract — limit: no effect sizes in the abstract.
8. Aleven, V., Roll, I., McLaren, B. M., & Koedinger, K. R. — Help helps, but only so much: research on help seeking with intelligent tutoring systems — *IJAIED* 26(1), 205–223, 2016 · https://eric.ed.gov/?id=EJ1091255 · opened: abstract (the publisher and the author's copy refused the fetch) — limit: no numbers in the abstract.
9. Aleven, V., Stahl, E., Schworm, S., Fischer, F., & Wallace, R. — Help seeking and help design in interactive learning environments — *Review of Educational Research* 73(3), 277–320, 2003 · https://eric.ed.gov/?id=EJ782605 · opened: search listing only — limit: a selective review.
10. Fong, C. J., Gonzales, C., Hill-Troglin Cox, C., & Shinn, H. B. — Academic help-seeking and achievement of postsecondary students: a meta-analytic investigation — *Journal of Educational Psychology* 115(1), 1–21, 2023 · doi:10.1037/edu0000725 · opened: search listing only (abstract text in listings, and an interview with the first author) — limit: correlation values not seen; self-reported help seeking; bivariate correlations.
11. Nelson-Le Gall, S. — help seeking as a problem-solving skill (1981, 1985; ERIC ED275741) · https://files.eric.ed.gov/fulltext/ED275741.pdf · opened: search listing only — limit: the definitions are taken from the listing's quotations.
12. Flynn, F. J., & Lake, V. K. B. — If you need help, just ask: underestimating compliance with direct requests for help — *Journal of Personality and Social Psychology* 95(1), 128–143, 2008 · https://ecommons.cornell.edu/handle/1813/75652 · opened: abstract (repository record) — limit: small requests; effect sizes per study not seen.
13. Brooks, A. W., Gino, F., & Schweitzer, M. E. — Smart people ask for (my) advice: seeking advice boosts perceptions of competence — *Management Science* 61(6), 1421–1435, 2015 · https://ideas.repec.org/a/inm/ormnsc/v61y2015i6p1421-1435.html · opened: abstract (RePEc record) — limit: number of studies, settings and effect sizes not seen.
14. Mueller, J., & Kamdar, D. — Why seeking help from teammates is a blessing and a curse — *Journal of Applied Psychology* 96(2), 263–276, 2011 · https://mackinstitute.wharton.upenn.edu/2011/why-seeking-help-from-teammates-is-a-blessing-and-a-curse-a-theory-of-help-seeking-and-individual-creativity-in-team-contexts/ · opened: abstract summary page — limit: one division of one company; field survey.
15. Perlow, L. A. — The time famine: toward a sociology of work time — *Administrative Science Quarterly* 44(1), 57–81, 1999 · https://eric.ed.gov/?id=EJ585628 · opened: abstract — limit: one software team; the intervention's design and figures not opened.
16. Chong, J., & Siino, R. — Interruptions on software teams: a comparison of paired and solo programmers — CSCW 2006 · https://interruptions.net/literature/Chong-CSCW06.pdf · opened: full text, pp. 29–32 — limit: two teams at one startup; 242 interruptions.
17. Begel, A., & Simon, B. — Novice software developers, all over again — ICER 2008 · https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/icer-begel-2008.pdf · opened: full text, pp. 7–10 — limit: a qualitative case study of a few new hires at one company.
18. Ko, A. J., DeLine, R., & Venolia, G. — Information needs in collocated software development teams — ICSE 2007 · https://www.microsoft.com/en-us/research/wp-content/uploads/2007/05/icse07_ko.pdf · opened: full text, pp. 5–7 (§§ 5.4–6.1, Figure 3) — limit: 17 developers at one company; search times per search, not time before asking.
19. Parnin, C., & Rugaber, S. — Resumption strategies for interrupted programming tasks — *Software Quality Journal* 19(1), 5–34, 2011 · https://www.academia.edu/30032806/Resumption_strategies_for_interrupted_programming_tasks · opened: search listing only — limit: the figures were taken from the listing's quotation of the abstract.
20. Kennedy, T. J. T., Regehr, G., Baker, G. R., & Lingard, L. — Preserving professional credibility: grounded theory study of medical trainees' requests for clinical support — *BMJ* 338:b128, 2009 · Europe PMC record, PMID 19204035 · opened: abstract — limit: qualitative; three Canadian teaching hospitals.
21. Kennedy, T. J. T., Regehr, G., Baker, G. R., & Lingard, L. — "It's a cultural expectation…": the pressure on medical trainees to work independently in clinical practice — *Medical Education* 43(7), 645–653, 2009 · Europe PMC record, PMID 19573187 · opened: abstract — limit: qualitative; no patient outcomes.
22. Farnan, J. M., Johnson, J. K., Meltzer, D. O., Humphrey, H. J., & Arora, V. M. — Resident uncertainty in clinical decision making and impact on patient care: a qualitative study — *Quality & Safety in Health Care* 17(2), 122–126, 2008 · Europe PMC record, PMID 18385406 · opened: abstract — limit: 18 self-reported critical incidents; no comparison group.
23. Müller, M., Jürgens, J., Redaèlli, M., Klingberg, K., Hautz, W. E., & Stock, S. — Impact of the communication and patient hand-off tool SBAR on patient safety: a systematic review — *BMJ Open* 8:e022202, 2018 · Europe PMC record, PMID 30139905 · opened: abstract (the full text on the Bern repository returned an error) — limit: mostly before–after designs; the recommendation step not isolated.
24. Stribblehill, A. (ed. Guliani, K.) — "Managing Incidents", ch. 14 of *Site Reliability Engineering*, Google / O'Reilly, 2017 · https://sre.google/sre-book/managing-incidents/ · opened: full chapter — limit: one company's practice; no outcome data.
25. Raymond, E. S., & Moen, R. — *How To Ask Questions The Smart Way* · https://github.com/selfteaching/How-To-Ask-Questions-The-Smart-Way/blob/master/How-To-Ask-Questions-The-Smart-Way.md · opened: full text of a copy (the catb.org original refused the fetch) — limit: an essay; the copy's revision date was not checked.
26. Bettenburg, N., Just, S., Schröter, A., Weiss, C., Premraj, R., & Zimmermann, T. — What makes a good bug report? — FSE 2008 · https://thomas-zimmermann.com/publications/files/bettenburg-fse-2008.pdf · opened: first page (abstract and introduction) — limit: preference surveys; the outcome facts mined in its § 6 were not opened.
27. Shattuck, L. G. — "Communicating Intent and Imparting Presence" · https://www.coloradofirecamp.com/safety-drill/commanders-intent-study.htm · opened: full text on a third-party page — limit: original venue not stated on the page; 32 episodes in a garrison exercise.
28. Detert, J. R., & Edmondson, A. C. — Implicit voice theories: taken-for-granted rules of self-censorship at work — *Academy of Management Journal* 54(3), 461–488, 2011 · https://explore.psychsafety.com/n/detert-edmondson-2011/ · opened: a secondary summary page only — limit: self-report; the paper itself was not opened.
29. Whiting, S. W., Maynes, T. D., Podsakoff, N. P., & Podsakoff, P. M. — Effects of message, source, and context on evaluations of employee voice behavior — *Journal of Applied Psychology* 97(1), 159–182, 2012 · https://psycnet.apa.org/record/2011-18050-001 · opened: search listing only — limit: the effect of offering a solution was seen only in secondary summaries.
30. Ringel, M. — "You Must Try, and Then You Must Ask" (Akamai blog, October 2013 by its URL), as reported by Frank, T., College Info Geek · https://collegeinfogeek.com/corson-technique/ · opened: a secondary page — limit: the original post was not opened.
31. Brennan, M. — "The 15-minute rule: how and why it accelerates your learning" — Intercom blog, 29 November 2021 · https://www.intercom.com/blog/15-minute-rule · opened: full post — limit: practitioner advice; no data.
32. Wright, I. M. (pen name) — "When to ask for help" — *Hard Code*, 1 May 2019 · https://imwrightshardcode.com/2019/05/when-to-ask-for-help/ · opened: full post — limit: the cost model rests on an assumed pay ratio.
33. Smith, A. J., et al. — My Digital Hand (SIGCSE 2017, doi:10.1145/3017680.3017800), with later analyses of its help requests (Gao et al., EDM 2022, https://files.eric.ed.gov/fulltext/ED624046.pdf; *Journal of Educational Data Mining*, "You asked, now what?") · opened: search listing only; the title page and abstract of Gao et al. — limit: the findings on vague descriptions were seen only in listings.
34. Sinha, T., & Kapur, M. — When problem solving followed by instruction works: evidence for productive failure — *Review of Educational Research* 91(5), 761–798, 2021 · https://eric.ed.gov/?id=EJ1308129 · opened: abstract — limit: learning outcomes; effects by outcome type not in the abstract.
35. Steffel, M., Williams, E. F., & Perrmann-Graham, J. — Passing the buck: delegating choices to others to avoid responsibility and blame — *Organizational Behavior and Human Decision Processes* 135, 32–44, 2016 · PDF on the author's site https://static1.squarespace.com/static/5399fab2e4b083bff5af4518/t/579a52d7725e256831e59d72/1469731544476/Passing+the+Buck.pdf and press release https://www.sciencedaily.com/releases/2016/08/160803124433.htm · opened: first page with the abstract; full press release — limit: experiment-level rates and stakes not opened.
36. Edelson, M. G., Polania, R., Ruff, C. C., Fehr, E., & Hare, T. A. — Computational and neurobiological foundations of leadership decisions — *Science* 361, eaat0036, 2018 · https://econ.uzh.ch/dam/jcr:dc335207-5414-4f2e-80bc-e283d282a96b/Edelson_et_al_Science_2018.pdf · opened: the research article summary page — limit: laboratory choices with monetary payoffs; sample sizes not on the summary page.
37. Oncken, W., Jr., & Wass, D. L. — Management time: who's got the monkey? — *Harvard Business Review* 52 (1974); reprinted November–December 1999 · https://hbr.org/1999/11/management-time-whos-got-the-monkey · opened: introduction only — limit: a prescriptive essay.
38. Ahasanuzzaman, M., Asaduzzaman, M., Roy, C. K., & Schneider, K. A. — Mining duplicate questions in Stack Overflow — MSR 2016 · https://clones.usask.ca/pubfiles/articles/AhasanuzzamanDuplicateMSR2016.pdf · opened: full text, pp. 1–5 — limit: counts only questions closed as duplicates; its text ("4-5%") and its table (2.2 %) disagree; reputation is from the data dump, not from the time of asking.
39. Correa, D., & Sureka, A. — Fit or unfit: analysis and prediction of 'closed questions' on Stack Overflow — 2013 · arXiv:1307.7291 · opened: search listing only — limit: the share of each close reason was not seen.
40. Anvik, J., Hiew, L., & Murphy, G. C. — Coping with an open bug repository — Eclipse Technology eXchange, OOPSLA 2005 · https://www.cs.ubc.ca/~murphy/papers/other/coping.pdf · opened: full text, pp. 1–3 — limit: duplicates of reports, which are not necessarily answers.
41. Mohania, M., Zhou, L., & Gedeon, T. — Improving student forum responsiveness: detecting duplicate questions in educational forums — ICONIP 2019, LNCS 11955, 410–421 · https://users.cecs.anu.edu.au/~Tom.Gedeon/pdfs/Improving%20Student%20Forum%20Responsiveness%20Detecting%20Duplicate%20Questions%20in%20Educational%20Forums.pdf · opened: full text, pp. 410–416 — limit: one course; lenient duplicate definition; the CQADupStack figures are this paper's citation of the dataset.
42. Bilgrien, N., et al. — PARQR: augmenting the Piazza online forum to better support degree seeking online masters students — 2019 · arXiv:1909.02043 · opened: full text, pp. 1–4 — limit: two semesters with different cohorts; one assignment each.
43. Grand, G., Pepe, V., Andreas, J., & Tenenbaum, J. B. — Loose LIPS sink ships: asking questions in Battleship with language-informed program sampling — 2024 · arXiv:2402.19471 · opened: full text (HTML, §§ Informativity, Groundedness, Sample efficiency) — limit: one game, 18 boards.
44. Vijayvargiya, S., Zhou, X., Yerukola, A., Sap, M., & Neubig, G. — Ambig-SWE: interactive agents to overcome underspecificity in software engineering — 2025, v3 2026 · arXiv:2502.13069 · opened: full text (HTML v3, §§ 2.2–2.3, 3.3, 4.2, 5.2–5.3, Tables 2 and 6, App. A.2.2) — limit: GPT-4o user proxy capped at three turns; the comparison across models is observational.
45. Edwards, N., & Schuster, S. — Ask or assume? Uncertainty-aware clarification-seeking in coding agents — 2026 · arXiv:2603.26233 · opened: full text (HTML v3, Table 1 and results) — limit: GPT-5.1 simulated user with the full issue, three turns; synthetic underspecification.
46. Tao, Y., Deng, S., Tao, M., Wei, P., Hu, Z., & Zhu, Z. — DiscoBench: clarification-aware deep search — 2026 · arXiv:2606.27669 · opened: full text (HTML, first 100,000 of about 140,000 characters, including Tables 1–5 and Appendices B.3 and E) — limit: language-model user and judge; profiles assigned after the fact.
47. Chen, B., et al. — MuddleBench: benchmarking LLM agents across surface ambiguity and information completeness — 2026 · arXiv:2612.05041 · opened: full text (HTML, first 100,000 of about 252,000 characters) — limit: per-model zero-shot over-asking rates not in the part read.
48. Stoisser, J. L., Boubnovski Martell, M., Boldsen, S., Märtens, K., & Kitchen, R. — Ambig-DS: a benchmark for task-framing ambiguity in data-science agents — 2026 · arXiv:2605.09698 · opened: abstract — limit: rates not in the abstract.
49. This repository — "Reader intake and the question gate — evidence report", § "A measurement on one operator's past sessions", 2026-11-07 · `research/2026-11-07_reader-intake-and-question-gate.md` · opened: full text — limit: one operator; one language model as the only rater; "could have decided" judged from the agent's message alone.
50. Sutcliffe, A., & Sawyer, P. — Requirements elicitation: towards the unknown unknowns — RE 2013, 92–104 · https://eprints.lancs.ac.uk/id/eprint/66712/ · opened: abstract (repository record, no full text) — limit: a review; the abstract gives no tests.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route researches questions 1–8 of the map's "Help seeking, self-reliance and completed staff work" cluster as dispatched -->
<!-- COMPLETE -->
