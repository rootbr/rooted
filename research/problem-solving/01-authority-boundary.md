# The boundary of authority: reversibility, cost of an error and widening of authority

This unit studies where the boundary of an agent's authority lies: how reversibility, the cost of an error and what a measure touches divide what the agent does on its own from what goes to a person, and how authority is widened as it is earned. Research date: December 2026. A number in brackets is the number of a source in section 7.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

The literature supports dividing the agent's authority not by the kind of remedy but by the cost of its error, by what the remedy touches and by whether the error will be noticed later. Reverting an edit in git does not revert its consequences. The best-tested models are the ITIL "standard change" (a procedure is approved in advance, not an executor), the AWS IAM rule "an explicit deny wins over any allow", the Wikipedia bot policy and the SRE error budget. All four agree that the subject does not write its own boundary. Studies of automation show that the higher the automation at the stage of choosing an action, the better the routine work and the worse a human catches a failure. With a large flow of questions to the person, "pass to the person" degenerates into signing without looking. Hence the main threats to the design are "keep" as a silent error of omission and the agent's own estimate of the cost of its own error, although LLMs overrate themselves in verbal confidence. Authority should be widened on the data of a shadow mode with explicit statistics. With a small pool of cases, this statistic itself limits what can be entrusted to the agent.

## 2. How the evidence is labeled

- **confirmed** — two or more sources, at least one of them primary or peer-reviewed, support the statement.
- **one source** — a single source supports the statement.
- **from a secondary account** — the figure was seen only in another author's retelling, not in the primary text.
- **common opinion** — practitioners widely hold the view; no measurement stands behind it.
- **opinion without measurement** — an author's view that the author did not measure.
- **mathematical fact** — the statement follows by derivation and needs no empirical source.
- **analogy** — a model from another field carried over to the agent (transfer from another field).
- **my proposal** — the analyst's proposal, drawn from the named sources but not tested by them.
- **my assumption** — the analyst's assumption; no source tests it.
- **my inference** — the analyst's conclusion drawn from the named sources; no source states it directly.
- **high / medium / low** — the analyst's confidence in a candidate rule in section 4.
- **opened** — in section 7: I read the page myself; a source without this note was seen only in search-result excerpts.
- **n.d.** — in section 7: the source gives no year.

A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### 3.1. Where the boundary is written, what wins in a conflict, and whether the agent can widen its own authority

**Finding.** Mature access-control systems resolve a conflict of sources by the rule "deny wins". The effective permission is the intersection of all ceilings, and an explicit deny takes from the subject the right to change the ceiling itself. For the agent: the boundary is a set of deny rules that a script reads and the agent cannot edit. An authority is the intersection of the code, the record of decisions and the instruction.

**Evidence.**
- In AWS IAM, an explicit deny in any policy overrides any allow. For a user in an organization, an action must be allowed at the same time by the user's policy, the SCP and the RCP; that is, the intersection applies [[17]](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html).
- A permissions boundary lets administrators delegate the creation of roles without going beyond the limits they set [[18]](https://docs.aws.amazon.com/wellarchitected/latest/financial-services-industry-lens/fsisec03.html). The delegation is safe only if a role is created with the boundary attached (the condition `iam:PermissionsBoundary`) and deleting one's own boundary is explicitly denied. Otherwise the user removes the boundary and widens the permissions [[19]](https://tocconsulting.fr/blog/aws-iam-privilege-escalation-paths), [[20]](https://www.native.security/cloud-docs/aws-permission-boundary).
- The Wikipedia bot policy: approval by the BAG group for each task before launch; "entirely new tasks usually require a separate request"; only tasks "that have consensus"; the operator answers for the edits and the harm; a stop button; a bot with administrator rights is stopped "at the first sign of incorrect behavior" [[16]](https://en.wikipedia.org/wiki/Wikipedia:Bot_policy).
- The SRE error budget: when the budget is exhausted, all changes stop except P0 and security fixes until the service is back within the SLO. The CTO settles a dispute. An incident that consumed more than 20 % of the budget over four weeks requires a postmortem [[15]](https://sre.google/workbook/error-budget-policy/).
- A EuroPLoP 2026 focus group (22 participants): writing architectural guardrails stays a human task [[22]](https://arxiv.org/abs/2609.30334).
- Feng, McDonald and Zhang propose an "autonomy certificate" that a third party issues and that a change of model, prompts or tools cancels [[21]](https://arxiv.org/pdf/2506.12469).
- For personal data, security, payments and contracts, the closest model is the financial delegation-of-authority matrix: limits by amount, a different initiator and approver above a nominal threshold, separation of duties [[41]](https://loopfour.ai/articles/how-do-i-build-an-approval-matrix-delegation-of-authority-for-ap), [[40]](https://tallyfy.com/delegation-of-authority-matrix-template/).

**Against.** A heavy process on reversible decisions produces "slowness" [[1]](https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm). A broad deny overloads the person (3.4).

**Confidence.** "The subject does not write its own boundary": confirmed (AWS, Wikipedia, Feng et al.). "Deny wins": one primary source (AWS). The sources hold no external log of checks of the deny (section 6).

### 3.2. Measurable benefit when a manager attends only to irreversible and costly decisions

**Finding.** I did not find direct measurements of decision quality under such a concentration of attention. There is strong indirect evidence: approval of changes by an external body slows delivery and does not raise stability.

**Evidence.**
- Accelerate (Forsgren, Humble, Kim 2018): external approvals are negatively correlated with lead time, deployment frequency and time to restore, and are "not correlated with the change failure rate". Approval by a manager or a CAB is "worse than having no approval process at all" [[11]](https://en.wikipedia.org/wiki/Change-advisory_board).
- DORA: "no evidence was found" that a formal external review lowers the change failure rate. A heavy process makes batches larger and so raises risk. The recommendation is peer review, automation and early marking of risky changes for additional review [[12]](https://dora.dev/capabilities/streamlining-change-approval/).
- Bezos: a heavy process on Type 2 decisions produces slowness. In a footnote, companies that decide Type 1 questions with a light process "go extinct before they get large", with a caveat about survivorship bias [[1]](https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm).

**Against.** DORA is surveys and correlations about software delivery, not about decision quality. Accelerate and DORA are one program, not two independent sources.

**Confidence.** One research source in two publications. The Bezos view is opinion without measurement.

### 3.3. How the agent estimates reversibility and the cost of an error, and who checks its estimates

**Finding.** Reversibility is not a property of a decision: it depends on whose eyes one looks through and on who decided. LLM self-assessment is inflated. Hence the estimate on which the width of authority depends does not come from the agent itself. A script computes the cost of an error from what refers to the record. Independent judges assess the uncertainty. The asymmetry between the cost of a false alarm and the cost of a miss sets the threshold.

**Evidence.**
- Type 1 decisions are "consequential and irreversible or nearly irreversible — one-way doors" [[1]](https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm).
- Reversibility "can depend entirely on where you sit in the organization" [[37]](https://www.theengineeringmanager.com/).
- Personal responsibility for the original choice strengthens persistence in a failing course. In the meta-analysis by Sleesman and colleagues (2012, 166 samples), rho ≈ 0.28 for laboratory studies. In Staw (1976), those who chose themselves invested 11.08 million against 8.89 million for those who inherited the choice [[35]](http://www.iot.ntnu.no/innovation/norsi-pims-courses/huber/Sleesman,%20Conlon%20&%20McNamara%20(2012).pdf); the numbers are from a secondary account [[36]](https://conyso.com/biases/bias/escalation-of-commitment/). This supports the critique that the cost of a rollback depends on whose reputation is at stake.
- EuroPLoP 2026: "criticality, understood as the combination of uncertainty and the cost of change", is a "universal criterion" for calibrating oversight. The available text gives no thresholds [[22]](https://arxiv.org/abs/2609.30334).
- LLMs that state their confidence in words are overconfident. Calibration improves as the model grows but stays far from ideal. Consistency across several answers helps, but no method is best everywhere [[24]](https://arxiv.org/pdf/2306.13063).
- LLM judges prefer their own texts, and the strength of the preference is linearly related to the ability to recognize one's own text [[25]](https://arxiv.org/pdf/2404.13076).
- The Pauker and Kassirer threshold: treat when the probability is above Pt = H/(H+B), where H is the harm of treating a non-responder and B is the benefit of treating a responder [[26]](https://pubmed.ncbi.nlm.nih.gov/30575227/), [[27]](https://arxiv.org/html/2612.10970).
- Acceptance sampling sets a plan by two points: the producer's risk α at the AQL level and the consumer's risk β at the LTPD level, usually 5 % and 10 % [[28]](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc221.htm).
- Financial matrices limit the amount and set cumulative limits against splitting [[40]](https://tallyfy.com/delegation-of-authority-matrix-template/). An edit to a shared database schema that is safe for one consumer breaks another [[39]](https://performalytic.com/blog/database-change-management/).

**Against.** Verbal confidence together with an ensemble improves the prediction of errors [[24]](https://arxiv.org/pdf/2306.13063). Practitioners, not researchers, write about the matrices.

**Confidence.** Inflated LLM self-assessment and self-preference: confirmed (two peer-reviewed sources, 2024). The threshold formula: confirmed. Reversibility depending on the point of view: common opinion. Responsibility and persistence: one meta-analysis, numbers from a secondary account. I did not find peer-reviewed criticism of the Bezos framework.

### 3.4. Levels and stages of automation, signing without looking

**Finding.** A veto within a limited time holds only on the person's attention, and attention goes away under load. The costs of automation accumulate at the transition from analysis to the choice of action. Hence the division: give detection and analysis wholly to the agent, limit choice and execution by the cost of an error, and keep the person's queue short.

**Evidence.**
- The 1978 scale: level 5 executes if the human approves; level 6 gives the human a limited time to veto before execution; level 7 executes and then necessarily informs the human; level 8 informs only if asked. In the 2002 version the numbering is shifted, and the veto is level 5 [[3]](https://www.sciencedirect.com/topics/psychology/level-of-automation), [[2]](https://www.researchgate.net/publication/23882567_Human_and_Computer_Control_of_Undersea_Teleoperators). Shneiderman calls a one-dimensional scale a constraint on thinking [[8]](https://arxiv.org/pdf/2002.04087).
- Parasuraman, Sheridan, Wickens (2000): four classes of functions (information acquisition, analysis, decision selection, action implementation), each automated to its own degree [[4]](https://philpapers.org/rec/PARAMF-3).
- Onnasch and colleagues (2014), a meta-analysis of 18 experiments: as the degree of automation grows, routine performance improves, while performance under failure and situation awareness get worse. Negative consequences are most likely at the boundary between analysis and the choice of action [[5]](https://pubmed.ncbi.nlm.nih.gov/24930170/).
- Parasuraman and Manzey (2010): complacency arises under multitask load, occurs in experts and is not removed by practice. Automation bias produces errors of omission and of commission, is not prevented by training and appears in teams [[6]](https://pubmed.ncbi.nlm.nih.gov/21077562).
- Bainbridge (1983): skills that are not used degrade, and an operator who has watched the automation is inexperienced at the moment of intervention [[7]](https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf).
- van der Sijs and colleagues (2006, 17 studies): physicians overrode drug alerts in 49–96 % of cases, and rare alerts of a high overdose in 27 % [[9]](https://www.researchgate.net/publication/7413563_Overriding_of_Drug_Safety_Alerts_in_Computerized_Physician_Order_Entry).
- Green (2022), 41 policies of oversight of algorithms: people cannot perform the expected oversight, and the policies give "a false sense of security". In its place: institutional oversight with an empirical justification for the use [[10]](https://arxiv.org/pdf/2109.05067).
- Anthropic (2026): full auto-approval is about 20 % of sessions for new users (fewer than 50 sessions) and more than 40 % after 750 sessions. New users interrupt the agent in 5 % of turns, experienced users in about 9 %; that is, they move from approving steps to monitoring and intervening [[23]](https://www.anthropic.com/research/measuring-agent-autonomy).

**Against.** Experienced users intervene more often: oversight changes its form rather than disappearing [[23]](https://www.anthropic.com/research/measuring-agent-autonomy). I did not find a direct study of the veto window; the conclusion that it is weak is my inference from [6] and [9].

**Confidence.** The "analysis vs. choice" boundary: one large meta-analysis. Complacency and signing without looking: confirmed ([6], [9], [10]).

**Levels for the five remedies (my proposal from [5], [6], [9]).** "Keep with a reason" and "add a review condition": level 7 with sample checking, but not 8–9, because a silent omission must stay visible. "Open a task": level 7 after a script checks for duplicates. "Bring the record into line with a later decision": level 5 until the class has earned autonomy. "Pass to the person": level 4. Level 6 is not fit to be the main protection. The reverse division (the person finds, the agent executes) is justified, my assumption, when execution is mechanical and a script checks it.

### 3.5. Earned authority: shadow mode, thresholds, steps, who decides on the next step

**Finding.** Models exist: the ITIL standard change, the trial period and the separate request for each bot task, the "silent trial" of clinical models, the switching of inspection modes in MIL-STD-105D, the error budget. No source sets a general threshold of agreement for autonomous execution. Statistics give a lower bound on the volume: at least 3/p cases without error for an error rate no higher than p at 95 %.

**Evidence.**
- ITIL 4: standard changes (low risk, approved in advance), normal changes (risk assessment and approval) and emergency changes; approval authority is assigned by risk [[14]](https://itsm.tools/change-enablement/). According to a search excerpt from the AXELOS guide, the procedure of a standard change is approved after a full risk assessment when it is created or changed [[13]](https://s3.amazonaws.com/thinkific/file_uploads/381835/attachments/491/75a/635/Change-enablement.pdf); the PDF could not be read.
- Wikipedia: the BAG approves a short trial period under observation; a new task needs a new request [[16]](https://en.wikipedia.org/wiki/Wikipedia:Bot_policy).
- A silent trial: a frozen model runs on live data, and its predictions are hidden from clinicians. In the case described, it caught a drop in quality without harm to patients [[31]](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2022.929508/full). An example: 515 admissions, AUROC 0.82 [[32]](https://pmc.ncbi.nlm.nih.gov/articles/PMC13548145/). A review: 75 trials in 16 countries [[33]](https://www.researchgate.net/publication/400835127_A_scoping_review_of_silent_trials_for_medical_artificial_intelligence).
- The rule of three: with zero events in n cases, the probability of the event at 95 % confidence is no higher than 3/n; the approximation is good for n > 30 [[29]](https://jhanley.biostat.mcgill.ca/c607/ch08/zero_numerator.pdf), [[30]](https://en.wikipedia.org/wiki/Rule_of_three_(statistics)). A bound of 5 % needs 60 cases, 2 % needs 150, 1 % needs 300.
- MIL-STD-105D: normal, tightened and reduced plans plus switching rules [[28]](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc221.htm). This is a model of authority that narrows after errors.
- With experience, people widen an agent's autonomy [[23]](https://www.anthropic.com/research/measuring-agent-autonomy). A change of model cancels the certificate [[21]](https://arxiv.org/pdf/2506.12469).

**Against.** Silent trials measure accuracy against outcomes, not agreement with a human. Agreement with a human who signs without looking (3.4) will come out inflated. The part of the policy I read has no rule that "anyone may revert a bot's edit": complaints go to the operator, and the bot flag by default hides the bot's edits from the recent-changes feed [[16]](https://en.wikipedia.org/wiki/Wikipedia:Bot_policy).

**Confidence.** The rule of three is a mathematical fact. Stepwise approval by task class: confirmed (ITIL, Wikipedia). Carrying the switching rules over to the agent is an analogy, my proposal.

**What this means for the steps.** The ITIL model fits: what becomes "standard" is not a remedy but a procedure for the remedy within narrow bounds. To widen the list of standard procedures is to take a new procedure through risk assessment and approval by the owner, not through a decision of the executor.

### 3.6. Flags and the limit of universal reversibility

**Finding.** A flag makes the state of the code reversible, but not the consequences that went outside before detection. The division by reversibility keeps its sense: external side effects and the time to detection set its limit.

**Evidence.** Dropping a column destroys data irreversibly, and a reverse migration restores the definitions, not the rows [[38]](https://dbschema.com/blog/migrations/rolling-back-a-database-schema-change/), [[39]](https://performalytic.com/blog/database-change-management/). Knight Capital (2012): new code "repurposed a flag" of the long-unused Power Peg code; 4 million executions, more than 397 million shares in about 45 minutes, a loss of more than 460 million dollars [[34]](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf). About 0.8 % of agent actions are irreversible, for example an email to a customer [[23]](https://www.anthropic.com/research/measuring-agent-autonomy).

**Confidence.** Confirmed: the SEC and independent database guides.

### 3.7. Shared decisions of several teams

I did not find a direct answer. The adjacent finding: the CTO settles a dispute over the error budget [[15]](https://sre.google/workbook/error-budget-policy/). The question is in section 6.

## 4. Candidate rules

| Mechanism | The rule in one sentence | Source | Confidence | What would refute the rule |
|--|--|--|--|--|
| Deny wins | An authority is the intersection of the code, the record of decisions and the instruction, and an explicit deny in any of them overrides the allows | [17] | medium | The person's queue grows faster than with a single source |
| Boundary out of reach | The agent does not edit the file of its own boundary, and a new remedy or class needs a separate approval | [16], [18], [21] | high | A boundary open to the agent does not widen under the pressure of throughput |
| Approved procedure | A remedy executes on its own only as a procedure with bounds and exit conditions, approved after a risk assessment | [13], [14] | medium | Autonomous remedies err no less often than remedies approved one by one |
| Silent trial | The agent's proposal is hidden from the person and compared with an independent decision or an outcome | [31]–[33] | medium | Agreement in the shadow does not predict the share of reversals after switch-on |
| Volume by the rule of three | A class becomes autonomous after at least 3/p cases without a serious error | [29], [30] | high | Only a violation of the independence of cases |
| Mode switching | The authority of a class narrows after reversals and widens after a series of clean decisions | [28]; my proposal | low | Oscillation without a drop in the share of reversals |
| Error budget | A share of reversals above the budget stops autonomous execution of the class, and the owner settles a dispute | [15] | medium | The stop does not lower the share of reversals in the next window |
| Asymmetric threshold | A remedy is chosen when the probability of a shift is above H/(H+B), with the costs estimated for each remedy | [26]–[28] | medium | Estimates of H and B are unstable across estimators |
| Division by stage | Analysis goes wholly to the agent, choice and execution go by the cost of an error, and a veto window is not the main protection | [2], [5], [6] | medium | At level 6 the person catches errors no worse than at level 5 |
| Short queue | The person gets few, costly questions, and a share of approvals without an edit is a sign of signing without looking | [9], [10] | medium | The share of approvals does not grow with the length of the queue |
| Estimate not from the agent | A script computes the cost of an error from the references to the record, and the agreement of independent judges measures the uncertainty | [24], [25] | medium | The agent's verbal confidence is calibrated on reversed decisions |
| Radius of what is touched | An authority is limited by what the remedy touches, with a cumulative limit per record and per area | [39]–[41] | low | Reversals are not related to the number of references to the record |
| Labeled edits | An edit by the agent is labeled as machine-made, names the one responsible and can be stopped by a stop button | [16] | high | Labeled edits are reversed no more often than unlabeled ones |
| Change of model | A change of model, prompts or tools returns the class to the shadow mode | [21] | low | The share of reversals does not change after a change of model |
| Widest point of view | Reversibility is assessed for the widest affected circle, taking into account whose reputation depends on the rollback | [35], [37] | low | What is reversible for a team does not turn out costly for the organization |

## 5. Risks for an agent that decides on its own

1. **"Keep" is treated as safe, but it is an error of omission.** Automation bias also produces omissions [[6]](https://pubmed.ncbi.nlm.nih.gov/21077562). A light process on Type 1 decisions, according to Bezos, kills companies [[1]](https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm). A rejected finding does not surface again, so by observability it is the most irreversible of the five remedies.
2. **Authority is described by the kind of remedy, not by its radius.** Finance limits the amount and the splitting [[40]](https://tallyfy.com/delegation-of-authority-matrix-template/). A shared database schema breaks from a "safe" edit [[39]](https://performalytic.com/blog/database-change-management/). Bringing a record that cases and code refer to into line with a later decision touches more than an edit of a record without references.
3. **The agent estimates the cost of its own error.** LLMs overrate their confidence [[24]](https://arxiv.org/pdf/2306.13063) and prefer their own texts [[25]](https://arxiv.org/pdf/2404.13076). If a low estimate widens the authority, the system rewards an error in the dangerous direction.
4. **"Pass to the person" as a valve under a large flow.** People override frequent alerts in 49–96 % of cases [[9]](https://www.researchgate.net/publication/7413563_Overriding_of_Drug_Safety_Alerts_in_Computerized_Physician_Order_Entry). Human oversight gives a false sense of security [[10]](https://arxiv.org/pdf/2109.05067). My assumption: a stated order of criteria learned from conflicts will also learn the decisions signed without looking.
5. **A small pool of cases is too few for statistics per class.** If all 150 cases of a pool pass the shadow mode without an error, the upper bound is 2 % for the pool, and for a class among five remedies (about 30 cases) it is about 10 % [[29]](https://jhanley.biostat.mcgill.ca/c607/ch08/zero_numerator.pdf).
6. **A trail for reversal is a passive protection.** The bot flag hides edits from the recent-changes feed [[16]](https://en.wikipedia.org/wiki/Wikipedia:Bot_policy). An operator who only watches loses the skill of intervening [[7]](https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf). An active sample check of the trail is needed.
7. **"Open a task" has an external effect.** The task goes into someone else's queue with notifications, and a rollback of the record of decisions does not cancel them. Anthropic counts sending an email to a customer as irreversible [[23]](https://www.anthropic.com/research/measuring-agent-autonomy), and Knight Capital shows the cost of external effects before detection [[34]](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf).
8. **A change of the judge's model resets the ground of trust** [[21]](https://arxiv.org/pdf/2506.12469). The design does not say that, after a change of LLM, earned authority requires a new shadow run.

## 6. Open questions

1. What the agent relies on in its first weeks, and who, in what order, adds a review condition and a responsible person to old records. I did not find sources on filling in a record of decisions after the fact.
2. Whether the operator's decisions during the transition period take priority as precedent. There is no direct source. The closest model is the human's decision as the reference in silent trials.
3. Whose later decision serves as the ground when the agents of several teams diverge on a shared decision. Only models of escalation were found (the CTO in SRE).
4. What threshold of agreement with the person opens autonomous execution. Silent trials report AUROC against outcomes; the rule of three gives only the volume.
5. Whether there is a direct measurement of decision quality when a manager's attention is concentrated on the irreversible. There are only the DORA correlations.
6. Who checks from outside, and by what log, the deny on personal data, security, payments and contracts. Wikipedia's labeled edits and the SRE postmortem were found, but no scheme of an external audit of an agent.
7. Why the critique "reversibility depends on incentives" stayed in the shadow. I did not find peer-reviewed criticism of the Bezos framework; an answer to "why" would be an assumption.
8. At which combinations of uncertainty and cost of change to set the threshold for passing a question to the person. EuroPLoP 2026 gives no thresholds.
9. Whether the primary text of Parasuraman, Sheridan, Wickens (2000) includes the cost of consequences as a criterion for choosing the level: PubMed, Semantic Scholar and the PDF did not open.
10. The DORA 2019 figure "2.6 times more likely to be low performers" is visible only in a secondary account: the report's PDF was not read.

## 7. Sources

"Opened": I read the page myself; the rest is from search-result excerpts. "n.d.": no year is given.

1. Bezos, J. 2015 Letter to Shareholders. 2016. https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm — opened
2. Sheridan, T. B., Verplank, W. L. Human and Computer Control of Undersea Teleoperators. 1978. https://www.researchgate.net/publication/23882567_Human_and_Computer_Control_of_Undersea_Teleoperators
3. ScienceDirect Topics. Level of Automation. n.d. https://www.sciencedirect.com/topics/psychology/level-of-automation
4. Parasuraman, R. et al. A model for types and levels of human interaction with automation. 2000. https://philpapers.org/rec/PARAMF-3
5. Onnasch, L. et al. Human performance consequences of stages and levels of automation. 2014. https://pubmed.ncbi.nlm.nih.gov/24930170/
6. Parasuraman, R., Manzey, D. Complacency and bias in human use of automation. 2010. https://pubmed.ncbi.nlm.nih.gov/21077562
7. Bainbridge, L. Ironies of automation. 1983. https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf
8. Shneiderman, B. Human-Centered Artificial Intelligence. 2020. https://arxiv.org/pdf/2002.04087
9. van der Sijs, H. et al. Overriding of drug safety alerts in CPOE. 2006. https://www.researchgate.net/publication/7413563_Overriding_of_Drug_Safety_Alerts_in_Computerized_Physician_Order_Entry
10. Green, B. The flaws of policies requiring human oversight of government algorithms. 2022. https://arxiv.org/pdf/2109.05067
11. Wikipedia. Change-advisory board (quotes from Accelerate, 2018). n.d. https://en.wikipedia.org/wiki/Change-advisory_board — opened
12. DORA. Streamlining change approval. n.d. https://dora.dev/capabilities/streamlining-change-approval/ — opened
13. AXELOS. ITIL 4 Practice Guide: Change Enablement. 2020. https://s3.amazonaws.com/thinkific/file_uploads/381835/attachments/491/75a/635/Change-enablement.pdf
14. Danby, S. Change Enablement in ITIL 4. 2026. https://itsm.tools/change-enablement/ — opened
15. Google. Site Reliability Workbook: Error Budget Policy. 2018. https://sre.google/workbook/error-budget-policy/ — opened
16. Wikipedia. Bot policy. 2026. https://en.wikipedia.org/wiki/Wikipedia:Bot_policy — opened, the first 100,000 characters
17. AWS. IAM: Policy evaluation logic. n.d. https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html
18. AWS. Well-Architected FSI Lens, FSISEC03. n.d. https://docs.aws.amazon.com/wellarchitected/latest/financial-services-industry-lens/fsisec03.html
19. TOC Consulting. AWS IAM Privilege Escalation Paths. n.d. https://tocconsulting.fr/blog/aws-iam-privilege-escalation-paths
20. Native Security. AWS IAM Permission Boundaries Explained. n.d. https://www.native.security/cloud-docs/aws-permission-boundary
21. Feng, K. et al. Levels of Autonomy for AI Agents. 2025. https://arxiv.org/pdf/2506.12469
22. van Heesch, U. et al. What Will Remain Human in Software Architecture? 2026. https://arxiv.org/abs/2609.30334 — opened
23. Anthropic. Measuring AI agent autonomy in practice. 2026. https://www.anthropic.com/research/measuring-agent-autonomy — opened
24. Xiong, M. et al. Can LLMs Express Their Uncertainty? 2024. https://arxiv.org/pdf/2306.13063
25. Panickssery, A. et al. LLM Evaluators Recognize and Favor Their Own Generations. 2024. https://arxiv.org/pdf/2404.13076
26. Djulbegovic, B. et al. The threshold model revisited. 2019. https://pubmed.ncbi.nlm.nih.gov/30575227/
27. Whose Threshold? Ambiguity Aversion, Medical Testing, and Preventive Care. 2026. https://arxiv.org/html/2612.10970
28. NIST/SEMATECH. e-Handbook of Statistical Methods, 6.2. n.d. https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc221.htm
29. Hanley, J. A., Lippman-Hand, A. If nothing goes wrong, is everything all right? 1983. https://jhanley.biostat.mcgill.ca/c607/ch08/zero_numerator.pdf
30. Wikipedia. Rule of three (statistics). n.d. https://en.wikipedia.org/wiki/Rule_of_three_(statistics)
31. The silent trial — the bridge between bench-to-bedside clinical AI applications. 2022. https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2022.929508/full
32. "Prospective evaluation of a model for serious cardiac outcomes in paediatric inpatients." n.d. https://pmc.ncbi.nlm.nih.gov/articles/PMC13548145/
33. A scoping review of silent trials for medical AI. n.d. https://www.researchgate.net/publication/400835127_A_scoping_review_of_silent_trials_for_medical_artificial_intelligence
34. U.S. SEC. Knight Capital Americas LLC, Release 34-70694. 2013. https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf
35. Sleesman, D. J. et al. Cleaning up the big muddy. 2012. http://www.iot.ntnu.no/innovation/norsi-pims-courses/huber/Sleesman,%20Conlon%20&%20McNamara%20(2012).pdf
36. Conyso. Escalation of commitment. n.d. https://conyso.com/biases/bias/escalation-of-commitment/
37. The Engineering Manager (blog). n.d. https://www.theengineeringmanager.com/
38. DbSchema. Rolling Back a Database Schema Change. n.d. https://dbschema.com/blog/migrations/rolling-back-a-database-schema-change/
39. Performalytic. Database Change Management. 2026. https://performalytic.com/blog/database-change-management/
40. Tallyfy. Delegation of authority matrix. n.d. https://tallyfy.com/delegation-of-authority-matrix-template/
41. Loopfour. Approval matrix / delegation of authority for AP. n.d. https://loopfour.ai/articles/how-do-i-build-an-approval-matrix-delegation-of-authority-for-ap

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
