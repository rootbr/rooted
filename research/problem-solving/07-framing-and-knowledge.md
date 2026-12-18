# Framing of the topic, power and the knowledge base

This unit studies how the topic is framed: where delegation without a manager comes from, what automation leaves to the human, how a decision is judged apart from its outcome, who holds power over the criteria, and how far a knowledge base can serve as a source of truth. Research date: 2026-12-09; 40 searches and page loads. The bracketed numbers point to the sources in section 7.

The study was written for an agent that reviews recorded decisions. When a new fact (a "finding") bears on a recorded decision, the agent chooses a remedy from a closed list (keep the decision with a reason, add a condition for its review, bring its record into line with a later decision or with the shipped work, or open a task) or passes the question to a person. Sections 4 and 5 use these words.

## 1. Consolidated finding

"Deciding without a manager" is a new name for management by exception, from Taylor's "exception principle" (1903) to the levels of automation of Parasuraman, Sheridan and Wickens (2000). In all these frameworks an exception is defined against a standard, and the owner of the criteria sets the standard. So the agent does not remove management. It moves management into the decision model and the closed list of remedies, and this power has to be recorded and made contestable. The literature on human oversight (Bainbridge 1983; Elish 2019; Green 2022) does not allow passing a question to a person to count as a safeguard. The person is left with the hardest cases and the least practice, and the blame goes to whoever pressed the button last. Outdated documentation references to code occurred in most of the projects checked, and the knowledge behind decisions is largely tacit. So a significant share of findings will probably turn out to be maintenance of records, and the agent should first determine the direction of the discrepancy. The claims that support delegation are the cost curve of late correction and the "doors". They are empirically weak or admit survivorship bias themselves, and LLM judges prefer their own texts. So the reversibility threshold and the quality of automatic resolutions have to be measured on the history of one's own record of decisions, with an external check.

## 2. How the evidence is labeled

- **Confirmed**: the source was opened and supports the statement; for a group of sources, the label may name the kind of support (for example, a review of many studies).
- **One source**: the statement rests on a single source; the note in brackets may say how much of it was read (for example, excerpts of a PDF, official documentation).
- **Primary source**: the statement is quoted from the original document itself.
- **Common opinion**: a widely held view; the sources are secondary.
- **From a secondary account**: the analyst saw only a retelling of the source, not the source itself.
- **Analyst's proposal**: an inference of the analyst that no source states; "analyst's proposal on applicability" marks a transfer of a finding to the agent.
- **My analysis, my synthesis, my proposal**: the analyst's own reasoning over the cited findings.
- **High, medium, low** (in section 4): the analyst's confidence in a candidate rule; "medium (analogy)" marks a rule carried over by analogy.

A statement in the first person ("I did not find", "my assumption") is the analyst's own and rests on no source.

## 3. Findings per question group

### 3.1. The lineage of delegation and the choice of metaphor

**Finding.** Each earlier framework answered its own question:
- Taylor: where to look, namely at the exception relative to a standard;
- Vroom and Yetton: how much participation a decision needs;
- mission command: how to act without an order within the intent;
- jidoka: when to stop the flow and call a person;
- contestability: how an affected party contests an automated decision;
- SPC: when one must not react.

The agent continues Taylor and jidoka. It silently drops the questions of Vroom and Yetton (whether the people who carry out the decision accept it) and of mission command (trust and a shared intent as the condition of initiative).

**Evidence.**
- Taylor requires for the manager "condensed, summarized, and invariably comparative reports" that mark deviations from averages or standards ([1](https://ia800104.us.archive.org/33/items/TaylorShopManagementGood/Taylor%20shop%20management%20good.pdf); [1a](https://egrove.olemiss.edu/cgi/viewcontent.cgi?article=1136&context=aah_journal)). *Confirmed.*
- Vroom and Yetton (1973) have five styles with participation weights: AI = 0, AII = 0.625, CI = 5, CII = 8.125, GII = 10. One of the diagnostic questions is whether the subordinates need to accept the decision. The acceptance priority rule excludes the autocratic styles when fairness is at stake ([2](https://en.wikipedia.org/wiki/Vroom%E2%80%93Yetton_decision_model); [2a](https://www.researchgate.net/profile/Philip-Yetton/publication/37708348_Leadership_and_Decision-Making/links/0046351b8d43cf238f000000/Leadership-and-Decision-Making.pdf)). *Structure confirmed; I did not find the validation results.*
- ADP 6-0 (2019) builds mission command on seven principles, among them mutual trust, shared understanding and the commander's intent; the intent bounds initiative ([3](https://adamdrake.com/static/ADP-6-0-Mission-Command.pdf); [3a](https://www.army.mil/article/106872/understanding_mission_command)). On the Marne in 1914, a corps trained in Auftragstaktik lost because of gaps in applying the principles ([3b](https://www.armyupress.army.mil/Journals/Military-Review/English-Edition-Archives/March-April-2022/Jaksha/)). *Confirmed.*
- Agile: 18 interviews in five organizations found six obstacles to decisions within an iteration, among them the lack of a decision owner and of authority ([4](https://www.sciencedirect.com/science/article/pii/S0164121212000374)). *One source.*
- Jidoka: the machine stops itself on a deviation, and the andon cord is the human's reserve. A pull of the cord does not stop the line at once. It calls the team leader, and a false alarm is not punished ([5](https://www.vorne.com/learn/key-concepts/andon/lean/); [5a](https://en.wikipedia.org/wiki/Autonomation)). *Common opinion: the sources are secondary.*
- Contestation has to be built in at every stage of a system's life cycle ([7](https://www.semanticscholar.org/paper/Human-Intervention-in-Automated-Decision-Making:-of-Almada/2d3ea95160f675568d093b1d0d4dcbacb3fb4dec)). It resembles the contestation of human decisions, although its nature is disputed ([8](https://arxiv.org/pdf/2103.01774)). *Confirmed.*
- In Deming's funnel experiment, a correction after each drop doubles the variance compared with no intervention ([6](https://www.spcforexcel.com/knowledge/variation/overcontrolling-process-funnel-experiment/); [6a](https://sites.ualberta.ca/~yreshef/orga432/funnel.html)). *Confirmed.*

**For the agent** (*my analysis*). Each name for passing a question to a person carries its own metrics:
- the andon makes the person a fast responder in the flow: measure the response time; false alarms are acceptable;
- an appeal makes the agent the first instance and the engineers parties with the right to contest: measure the share of resolutions that are revised;
- a referral to a specialist makes the agent a triage step: measure the accuracy of the routing.

Deming's experiment argues against reacting to each single finding. The topic becomes a special case of SPC if findings are numerous, homogeneous and measured by one metric. It becomes a special case of law if the affected parties get the right to contest and resolutions begin to bind later ones as precedent (*analyst's proposal*).

**Against.** Mission command requires trust and a shared understanding of the intent. An LLM agent's understanding of the intent has not been verified, so the doctrine cannot be carried over to the agent directly.

### 3.2. Automation that leaves the human a remainder

**Finding.** The self-managing systems of the 2000s did not replace the administrator. Adoption ran into trust, and administrators kept situational awareness, the rehearsal of procedures and their own tools for themselves. I did not find direct evidence on the fate of the "policy layer".

**Evidence.**
- Kephart and Chess (2003) described MAPE-K: the system manages itself by goals that the administrator sets. The authors expect that it will be trusted with low-level decisions, and they declare trust a subject of research ([9](https://jmvidal.cse.sc.edu/library/kephart03a.pdf)). *One source (excerpts of the PDF).*
- IBM field studies (2004) showed that administrators need situational awareness, planning and the rehearsal of complex procedures, and that they build their own tools. Separately, they ask what is needed to trust the automation ([10](https://dl.acm.org/doi/10.1145/1031607.1031672); [10a](https://www.researchgate.net/publication/4076036_Usable_autonomic_computing_systems_The_administrator's_perspective)). A retrospective of the decade calls for more attention to the human ([11](https://www.researchgate.net/publication/221210744_Autonomic_computing_the_first_decade)). SEI (2006) requires "increased initiative without losing the users' trust" ([12](https://www.sei.cmu.edu/documents/2099/2006_004_001_14666.pdf)). *Confirmed.*
- Bainbridge (1983): the operator is left with what was not automated and with tiring monitoring, and a skill without practice fades ([13](https://en.wikipedia.org/wiki/Ironies_of_Automation)). *Confirmed.*
- Parasuraman and co-authors (2000) show that automation changes the human's work and adds coordination. In risky domains they advise keeping the automation of decision selection at a moderate level ([14](https://www.cs.uml.edu/~holly/91.549/readings/sheridan-autonomy.pdf)). *One source.*
- On drift, HCP Terraform offers two outcomes: return the infrastructure to the configuration, or accept the change into the configuration. The documentation separates drift that invalidates the configuration from drift that does not affect it ([15](https://www.terraform.io/cloud-docs/workspaces/settings/drift-detection)). *One source (official documentation).*

**For the agent.** The questions to the person that wait for an answer are a predictable remainder. When the agent closes most of them, the operator will get the hard questions while practice fades. A discrepancy first requires deciding what is authoritative: the record or reality. Correcting the record to match the shipped work corresponds to accepting the drift; opening a task to bring the work back to the record corresponds to returning to the configuration. Findings that undermine a decision are worth separating from those that do not affect it. At the level of institutions, the topic becomes oversight of government algorithms (subsection 3.4); the engineering case is narrower, because the team itself is the affected party (*analyst's proposal*).

### 3.3. The quality of a decision apart from its outcome, and who judges

**Finding** (*my synthesis*). The distinction between decision and outcome came from decision analysis. Psychology measured how persistently people violate it. Incident review added hindsight bias. LLM evaluation added judge biases, but lost the criterion "what was known at the moment of choice". I did not find why these traditions rarely cite one another.

**Evidence.**
- Howard: "One of the most basic concepts in decision analysis is the distinction between a good decision and a good outcome" ([16](https://gwern.net/doc/statistics/decision/1983-howard-readingsondecisionanalysis-v1.pdf), 1983). *One source (primary source).*
- Baron and Hershey (1988) showed in five experiments that a decision is rated higher when its outcome is favorable, including one's own decision. The bias persists even in those who think the outcome should not be taken into account ([17](https://www.sas.upenn.edu/~baron/papers/outcomebias.pdf)). A 2023 replication with N = 692 (20 in the original) found d = 1.10 and 0.77, and d = 0.64 among those who reject taking the outcome into account ([18](https://pmc.ncbi.nlm.nih.gov/articles/PMC12372742/)). The outcome is indirectly informative when the decider's probabilities are unknown ([17](https://www.sas.upenn.edu/~baron/papers/outcomebias.pdf)). *Confirmed.*
- "Resulting" in Duke (2018) is equating the quality of a decision with its outcome ([19](https://grahammann.net/book-notes/thinking-in-bets-annie-duke)). *Common opinion: I saw only a secondary account.*
- Dekker: people overestimate what could have been known without knowing the outcome. PagerDuty advises building the timeline of an incident forward from a moment before it ([20](https://www.mosh.co.za/component/jdownloads/send/428-documents/1507-sid-dekker-the-hindsight-bias?Itemid=101); [21](https://postmortems.pagerduty.com/culture/blameless/)). *Confirmed.*
- GPT-4 as a judge agrees with humans in more than 80 % of cases, at the level of agreement between humans (85 % against 81 % in one setup). It has biases toward position, verbosity and its own answers ([22](https://arxiv.org/abs/2306.05685)). The better a model recognizes its own text, the more strongly it prefers it, and the relation is linear ([23](https://neurips.cc/virtual/2024/oral/97998)). *Confirmed.*

**For the agent.** A finding "the decision now does harm" is evidence about an outcome, while the question of the record of decisions faces forward. The judge needs separate answers to "what has changed" and "was the decision reasonable given the knowledge of the time"; a review rests on the first. The judge should be a different model from the author of the proposal, and the options should be shuffled. Outcome bias also acts when one evaluates one's own decisions, so the self-assessment of the agent's author is inflated.

### 3.4. Power: who sets the criteria, who gains, who pays

**Finding.** Setting the criteria is the main instrument of algorithmic control. Human oversight without institutional support legitimizes the system, and the blame goes to the nearest human. I did not find where architects would draw the boundary of reversibility.

**Evidence.**
- Algorithmic control works through six mechanisms: restricting, recommending, recording, rating, replacing, rewarding. It is "contested terrain", where management introduces the technology and workers resist ([24](https://wto.stanford.edu/s/annals2020.pdf)). *Confirmed: a review of many studies.*
- "Moral crumple zone": responsibility is wrongly attributed to a human who had little control over the automation ([25](https://estsjournal.org/index.php/ests/article/view/260)). An analysis of 41 policies showed that people are unable to provide the required oversight. The policies themselves legitimize flawed algorithms and let vendors and agencies escape responsibility; the author proposes institutional oversight ([26](https://arxiv.org/pdf/2109.05067)). *Confirmed.*
- Cost reduction is the motive for adopting such systems in government ([43](https://datajusticelab.org/project/automating-public-services-learning-from-cancelled-systems/)). *One source.*
- In one company (21 interviews, 3 architects), architectural decisions stayed with humans, and the architects' identity suffered less than that of other roles ([27](https://arxiv.org/html/2609.03456v1)). A programmatic paper calls architects "lonesome decision-makers" ([28](https://arxiv.org/html/2602.18190)). *One source each; the samples are small.*
- Bezos: "Type 2 decisions can and should be made quickly by high judgment individuals or small groups" ([29](https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm)). The "doors" metaphor gives reversible decisions to people, not to a procedure. *Primary source.*

**For the agent.** Power is concentrated in the decision model: the constraints, the stated order of criteria, the map of who decides. The agent "records" and "rates" the engineers' practice. Without a right to contest, the engineers become a source of data and an object of inspection. The savings go to the operator and the organization. The cost of an error is paid by the engineer who relies on a record wrongly "kept", and by the operator whom the trace will name as the author of the rule. The trace of reversals records this distribution, and only the affected parties' right to trigger a review changes it ([8](https://arxiv.org/pdf/2103.01774)). Defensive routines keep closed the question "is this a goal, or a cut in the work of management" ([41](https://onlinelibrary.wiley.com/doi/10.1111/emre.12615)) (*analyst's proposal on applicability*).

### 3.5. The knowledge base as a source of truth

**Finding.** Outdated documentation is the norm. The knowledge behind decisions is partly inexpressible. A "decision" as a separate record is an abstraction over a network of commitments and actions. The claims about the cost of correction and about reversibility are weak.

**Evidence.**
- In most of more than 3,000 GitHub projects there was at least once an outdated documentation reference to code ([35](https://arxiv.org/abs/2212.01479)). The taxonomy of Aghajani et al. is cited when incomplete and outdated architecture documentation is discussed ([36](https://www.semanticscholar.org/paper/Software-Documentation-Issues-Unveiled-Aghajani-Nagy/55b6029411225a6eee4f88b3fc4bf3869e667e01)). *Confirmed.*
- From a secondary account, about half of more than 900 repositories with ADRs have fewer than five records ([33](https://www.researchgate.net/publication/371709784_Using_Architecture_Decision_Records_in_Open_Source_Projects-An_MSR_Study_on_GitHub); [33a](https://arxiv.org/html/2604.03826)). Practitioners fear recording too much or too little and do not always see whether a decision is significant ([34](https://rebekkaa.github.io/files/2024_ECSA.pdf)). *One source; the primary source of the number was not opened.*
- The "evaporation" of knowledge: decisions are implicitly embedded in the architecture, and architectural knowledge lives mostly in people's heads ([32](https://www.researchgate.net/publication/220864796_Software_Architecture_as_a_Set_of_Architectural_Design_Decisions); [32a](https://research.rug.nl/en/publications/architectural-design-decisions/)). Tsoukas: the "translation" of tacit knowledge into explicit knowledge ignores its inexpressibility ("we can know more than we can tell", Polanyi 1966) ([37](https://mba.eci.ufmg.br/downloads/dowereally.pdf); [37a](https://informationr.net/ir/18-2/paper577.html)). *Confirmed.*
- Langley, Mintzberg and co-authors (1995) call the concept of a decision reified: the link between commitment and action is ambiguous, and decisions are networks of issues ([38](https://pubsonline.informs.org/doi/abs/10.1287/orsc.6.3.260)). In the garbage can model, "important choices are made by oversight and flight", and important choices resolve problems less often ([39](https://www.researchgate.net/publication/235616360_A_Garbage_Can_Model_of_Organizational_Choice)). The criticism of the model is known from a secondary account; the primary source was not opened. Sensemaking is driven by plausibility, not accuracy ([40](http://choo.fis.utoronto.ca/FIS/Courses/LIS2102/SM.chap3.html)). *Confirmed for the first two; Weick from one secondary source.*
- Single-loop learning corrects actions, double-loop learning changes the governing variables, and defensive routines block the second loop ([41](https://onlinelibrary.wiley.com/doi/10.1111/emre.12615)). *Confirmed by a review.*
- On 171 projects from 2006–2014, the delayed issue effect was not found ([30](https://arxiv.org/abs/1609.04886)). Bossavit writes that the evidence for Boehm's curve "isn't up to any reasonable standard" ([31](https://www.techwell.com/techwell-insights/2013/10/what-does-it-really-cost-fix-software-defect)). The letter on the "doors" gives no data and admits in a footnote "undoubtedly some survivorship bias" ([29](https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm)). *Confirmed.*
- Programmers' beliefs form from personal experience and do not match the evidence of their own project ([42](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/06/devanbu-icse-2016-2.pdf)). *One source.*

**For the agent.** If most discrepancies are outdated records, the agent's main work is the maintenance of records. Then a cheap step that classifies the finding should come first: the record is outdated, the practice has changed, or the ground has been withdrawn. The expensive judges are left for the rare real conflicts. A correction: the practice may have drifted away "by oversight", and then correcting the record will legitimize a decision that nobody made. So the remedy should mark "observed, not decided". These claims have to be checked on the history of one's own record of decisions at each review: the effect depends on the project ([30](https://arxiv.org/abs/1609.04886)).

### 3.6. Method and survivorship bias

**Evidence.**
- Data Justice Lab (2022) counted 61 canceled systems: 32 in justice, 12 in benefit fraud detection. This is the first consolidated review of cancellations in Western democracies, and some of the facts had to be obtained through freedom of information requests ([43](https://datajusticelab.org/project/automating-public-services-learning-from-cancelled-systems/)). *One source.*
- The author of the "doors" framework admits its survivorship bias ([29](https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm)).

**For the agent** (*my proposal based on [18], [40], [42]*). If sources contradict one another, trust depends on the question:
- how people judge: trust replicated psychology;
- whether a claim holds for us: trust the measured history of the record of decisions, not the narrative fields of the records;
- practitioners' posts are hypotheses.

Reversed automatic resolutions have to be counted together with the denominator.

## 4. Candidate rules

| Mechanism | Rule | Source | Confidence | What would refute it |
|--|--|--|--|--|
| Exception against a recorded standard | A finding arises only against a recorded ground, and the author of the ground is stored next to it | [1]; [24] | high | A significant share of correct findings without a recorded ground |
| Protection against fitting to noise | A review or a new condition only on a repeated signal | [6] | medium (analogy) | Reviews after single findings are reversed no more often than after repeated ones |
| Decision apart from outcome | The judge answers separately "what has changed" and "was it reasonable then" | [16]; [17]; [18]; [20] | high | Experts do not distinguish these questions on the history of the record of decisions |
| Independent judge | The judge is a different model, and the options are shuffled | [22]; [23] | high | A judge of the same model is no worse in a blind check |
| Passing to a person is not oversight | A sample of automatic resolutions passes an external check, and the share reversed is published | [26]; [13] | high | The operator finds errors in the sample no less often than an independent checker |
| Level of automation per area | For each area it is recorded whether the agent recommends, acts with a veto window, or acts and reports | [14] | medium | The error rate does not depend on the level |
| A trace against the "crumple zone" | The trace names the author of the rule and the agent's authority | [25] | medium | Blame is put on the operator as often as without such a trace |
| Contestability | An affected engineer can trigger a review of an automatic resolution | [7]; [8] | medium | There are no complaints, yet the sample finds errors |
| Direction of the discrepancy first | Before a remedy is chosen, the finding is classified: the record is outdated, the practice has changed, or the ground has been withdrawn | [35]; [15]; [32] | medium | The classification changes neither the remedy nor the cost of the review |
| "Observed, not decided" | Correcting a record to match practice marks that no choice was made | [39]; [38] | low (*my proposal*) | No such change is contested later |
| Single loop for the agent | The agent corrects records; the person changes the stated order of criteria and the constraints | [41] | medium | People reverse a learned order of criteria no more often than one they set |
| Delegation claims are hypotheses | A rule on reversibility or on the cost of late correction carries a measurement on one's own record of decisions | [29]; [30]; [31]; [42] | medium | The measurement confirms the claim without corrections |
| Register of reversals | Reversed automatic resolutions are stored with the reason and the denominator | [43] | low (*my proposal*) | Boundaries of authority without such a register are no worse |

## 5. Risks for an agent that decides on its own

1. **Passing a question to a person as a safeguard.** A requirement of human oversight legitimizes the system but does not improve it ([26](https://arxiv.org/pdf/2109.05067)), and practice on rare hard cases fades ([13](https://en.wikipedia.org/wiki/Ironies_of_Automation)).
2. **The hidden manager is the owner of the decision model.** Someone selects the conflicts from which the stated order of criteria is "learned" and records them after the fact, and the record is plausible but not necessarily accurate ([40](http://choo.fis.utoronto.ca/FIS/Courses/LIS2102/SM.chap3.html)). Changing the stated order of criteria is the second loop of learning, and it has to be discussed openly ([41](https://onlinelibrary.wiley.com/doi/10.1111/emre.12615)). The evaluation criteria are the main channel of control ([24](https://wto.stanford.edu/s/annals2020.pdf)).
3. **A reversibility boundary without a measured threshold** rests on a framework with admitted survivorship bias and on an unconfirmed cost curve ([29](https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm); [30](https://arxiv.org/abs/1609.04886)).
4. **LLM judges of rules** are biased toward position, verbosity and their own texts ([22](https://arxiv.org/abs/2306.05685); [23](https://neurips.cc/virtual/2024/oral/97998)).
5. **Correcting the record to match the shipped work** legitimizes decisions made by oversight ([39](https://www.researchgate.net/publication/235616360_A_Garbage_Can_Model_of_Organizational_Choice)).
6. **Rechecking grounds against the code does not see unrecorded** tacit knowledge ([32a](https://research.rug.nl/en/publications/architectural-design-decisions/); [37](https://mba.eci.ufmg.br/downloads/dowereally.pdf)).
7. **A trace of reversals without a right to contest** is an archive for finding someone to blame ([25](https://estsjournal.org/index.php/ests/article/view/260)).
8. **The agent's author evaluates their own work**, and outcome bias and practitioners' beliefs distort such an evaluation ([17](https://www.sas.upenn.edu/~baron/papers/outcomebias.pdf); [42](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/06/devanbu-icse-2016-2.pdf)).
9. **Reacting to every finding** fits the record of decisions to noise ([6](https://www.spcforexcel.com/knowledge/variation/overcontrolling-process-funnel-experiment/)).

## 6. Open questions

1. The fate of the "policy layer" of autonomic computing. I searched retrospectives and IBM's work on administrators; there are no direct data.
2. The share of outdated records among the findings on a record of decisions. There is no external base rate; it has to be measured on one's own record of decisions.
3. Where architects and tech leads draw the boundary of reversibility. Only small samples were found ([27](https://arxiv.org/html/2609.03456v1); [28](https://arxiv.org/html/2602.18190)).
4. Who in an engineering team gets the savings and who pays for errors. Data were found only for the public sector.
5. Why decision analysis, incident review and LLM evaluation rarely cite one another. There is no bibliometric study.
6. The validation results of the Vroom–Yetton model: I did not find figures.
7. Whether to study methods, criteria and the search for a solution separately, or as one end-to-end cycle on a single discrepancy. There are no comparative data.
8. Precedent in law as a model for binding automatic resolutions has not been studied.
9. I saw Duke's "resulting" only in a secondary account.

## 7. Sources

1. Taylor, F. W. Shop Management. 1903. https://ia800104.us.archive.org/33/items/TaylorShopManagementGood/Taylor%20shop%20management%20good.pdf; 1a. Accounting Historians Journal. https://egrove.olemiss.edu/cgi/viewcontent.cgi?article=1136&context=aah_journal
2. Wikipedia. Vroom–Yetton decision model. https://en.wikipedia.org/wiki/Vroom%E2%80%93Yetton_decision_model; 2a. Vroom, Jago. Leadership and Decision Making. https://www.researchgate.net/profile/Philip-Yetton/publication/37708348_Leadership_and_Decision-Making/links/0046351b8d43cf238f000000/Leadership-and-Decision-Making.pdf
3. U.S. Army. ADP 6-0 Mission Command. 2019. https://adamdrake.com/static/ADP-6-0-Mission-Command.pdf; 3a. https://www.army.mil/article/106872/understanding_mission_command; 3b. Jaksha. Military Review, 2022. https://www.armyupress.army.mil/Journals/Military-Review/English-Edition-Archives/March-April-2022/Jaksha/
4. Drury, Conboy, Power. Obstacles to decision making in Agile teams. JSS, 2012. https://www.sciencedirect.com/science/article/pii/S0164121212000374
5. Vorne. Andons in Lean Manufacturing. https://www.vorne.com/learn/key-concepts/andon/lean/; 5a. Wikipedia. Autonomation. https://en.wikipedia.org/wiki/Autonomation
6. SPC for Excel. The Funnel Experiment. https://www.spcforexcel.com/knowledge/variation/overcontrolling-process-funnel-experiment/; 6a. Reshef. https://sites.ualberta.ca/~yreshef/orga432/funnel.html
7. Almada, M. Human Intervention in Automated Decision-Making. 2019. https://www.semanticscholar.org/paper/Human-Intervention-in-Automated-Decision-Making:-of-Almada/2d3ea95160f675568d093b1d0d4dcbacb3fb4dec
8. Lyons, Velloso, Miller. "Conceptualising Contestability". 2021. https://arxiv.org/pdf/2103.01774
9. Kephart, Chess. The Vision of Autonomic Computing. 2003. https://jmvidal.cse.sc.edu/library/kephart03a.pdf
10. Barrett et al. Field studies of computer system administrators. CSCW 2004. https://dl.acm.org/doi/10.1145/1031607.1031672; 10a. Usable autonomic computing systems. ICAC 2004. https://www.researchgate.net/publication/4076036_Usable_autonomic_computing_systems_The_administrator's_perspective
11. Kephart. Autonomic computing: the first decade (year not checked). https://www.researchgate.net/publication/221210744_Autonomic_computing_the_first_decade
12. Müller et al. Autonomic Computing. SEI, 2006. https://www.sei.cmu.edu/documents/2099/2006_004_001_14666.pdf
13. Bainbridge. Ironies of automation. 1983 (overview article). https://en.wikipedia.org/wiki/Ironies_of_Automation
14. Parasuraman, Sheridan, Wickens. Types and levels of human interaction with automation. 2000. https://www.cs.uml.edu/~holly/91.549/readings/sheridan-autonomy.pdf
15. HashiCorp. HCP Terraform drift detection. https://www.terraform.io/cloud-docs/workspaces/settings/drift-detection
16. Howard. Readings on Decision Analysis, vol. 1. 1983. https://gwern.net/doc/statistics/decision/1983-howard-readingsondecisionanalysis-v1.pdf
17. Baron, Hershey. Outcome bias in decision evaluation. 1988. https://www.sas.upenn.edu/~baron/papers/outcomebias.pdf
18. Aiyer et al. Replication of Baron and Hershey. IRSP, 2023. https://pmc.ncbi.nlm.nih.gov/articles/PMC12372742/
19. Mann, G. Notes on Duke, Thinking in Bets (2018). https://grahammann.net/book-notes/thinking-in-bets-annie-duke
20. Dekker. The hindsight bias is not a bias. 2004. https://www.mosh.co.za/component/jdownloads/send/428-documents/1507-sid-dekker-the-hindsight-bias?Itemid=101
21. PagerDuty. The Blameless Postmortem. https://postmortems.pagerduty.com/culture/blameless/
22. Zheng et al. Judging LLM-as-a-Judge. 2023. https://arxiv.org/abs/2306.05685
23. Panickssery, Bowman, Feng. LLM Evaluators Favor Their Own Generations. 2024. https://neurips.cc/virtual/2024/oral/97998
24. Kellogg, Valentine, Christin. Algorithms at Work. 2020. https://wto.stanford.edu/s/annals2020.pdf
25. Elish. Moral Crumple Zones. 2019. https://estsjournal.org/index.php/ests/article/view/260
26. Green. The flaws of policies requiring human oversight. 2022. https://arxiv.org/pdf/2109.05067
27. Psychological Costs of AI Adoption in Software Engineering. 2026. https://arxiv.org/html/2609.03456v1
28. Role and Identity Work of SE Professionals in the GenAI Era. 2026. https://arxiv.org/html/2602.18190
29. Bezos. 2015 Letter to Shareholders. 2016. https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm
30. Menzies, Nichols, Shull, Layman. Are delayed issues harder to resolve? 2017. https://arxiv.org/abs/1609.04886
31. Bossavit (interview). TechWell, 2013. https://www.techwell.com/techwell-insights/2013/10/what-does-it-really-cost-fix-software-defect
32. Jansen, Bosch. Architecture as a Set of Design Decisions. 2005. https://www.researchgate.net/publication/220864796_Software_Architecture_as_a_Set_of_Architectural_Design_Decisions; 32a. Jansen. PhD thesis. https://research.rug.nl/en/publications/architectural-design-decisions/
33. Buchgeher et al. ADRs in Open Source Projects. 2023. https://www.researchgate.net/publication/371709784_Using_Architecture_Decision_Records_in_Open_Source_Projects-An_MSR_Study_on_GitHub; 33a. Context Matters (secondary account). 2026. https://arxiv.org/html/2604.03826
34. ADRs in Practice: An Action Research Study. ECSA 2024. https://rebekkaa.github.io/files/2024_ECSA.pdf
35. Tan, Wagner, Treude. Detecting Outdated Code Element References. 2022. https://arxiv.org/abs/2212.01479
36. Aghajani et al. Software Documentation Issues Unveiled. 2019. https://www.semanticscholar.org/paper/Software-Documentation-Issues-Unveiled-Aghajani-Nagy/55b6029411225a6eee4f88b3fc4bf3869e667e01
37. Tsoukas. Do we really understand tacit knowledge? 2003. https://mba.eci.ufmg.br/downloads/dowereally.pdf; 37a. Information Research 18(2), 2013. https://informationr.net/ir/18-2/paper577.html
38. Langley, Mintzberg et al. Opening up Decision Making. 1995. https://pubsonline.informs.org/doi/abs/10.1287/orsc.6.3.260
39. Cohen, March, Olsen. A Garbage Can Model. 1972. https://www.researchgate.net/publication/235616360_A_Garbage_Can_Model_of_Organizational_Choice
40. Choo. Organizational Sensemaking (on Weick 1995). http://choo.fis.utoronto.ca/FIS/Courses/LIS2102/SM.chap3.html
41. Auqui-Caceres. Revitalizing double-loop learning. 2023. https://onlinelibrary.wiley.com/doi/10.1111/emre.12615
42. Devanbu, Zimmermann, Bird. Belief & Evidence in Empirical SE. 2016. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/06/devanbu-icse-2016-2.pdf
43. Redden et al. (Data Justice Lab). Learning from Cancelled Systems. 2022. https://datajusticelab.org/project/automating-public-services-learning-from-cancelled-systems/

<!-- carried: translated from a research unit written in Russian; passages that applied the findings to a private system were generalized or removed -->
<!-- COMPLETE -->
