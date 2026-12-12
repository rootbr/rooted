# Systematic invention and its contested record: what tests stand behind TRIZ and its descendants

Cluster report for the question map *Evidence-backed methods for generating ideas, inventing, and exercising curiosity and creativity, and how to teach them to an AI agent* (cluster "Systematic invention and its contested record", nine questions). Researched 2026-12-12 in English and Russian. Evidence from tests on people is the primary layer; evidence from tests on language models is labelled **[LLM]**. A claim marked *(search extract)* was seen only in a search engine's extract of the page, because the page itself refused the fetch or arrived with unreadable Cyrillic. Such claims carry less weight, and where a conclusion leans mainly on them the text says so.

## Summary

- **Few, small tests, many run by the method's own teachers.** Controlled tests of TRIZ on people are few and small. Most ran on engineering students in a single session, and many were run by people who teach the method or build tools derived from it. Rated novelty rose at two of three US sites: from 0.241 to 0.560 (p = .0004, 21 against 9 students) and from 0.095 to 0.186 (p = .0145, 20 against 21). It did not rise at the third site, and the number of ideas never rose [1]. In the one test that kept the principles and took the matrix away, randomly assigned principles did as well as the ones the matrix chose [2].
- **The cleanest tests concern descendants of TRIZ.** Belski's list of eight physical fields (MATCEMIB) raised the number of ideas in several countries [5][6]. A second TRIZ heuristic, the Size-Time-Cost operator, did nothing: 5.03 against 5.04 ideas, n = 79 [5]. Creativity templates derived from a corpus of award-winning ads beat a free-association training of the same length, 3.60–4.02 against 2.08–2.81 on a 5-point creativity scale, p < .01, 20 people per group [20].
- **Large parts of the method were never tested.** No controlled test was found of ARIZ as a whole, the ideal final result, the 76 standards, or the laws of evolution used as forecasts. The TRIZ literature describes several competing systems of laws and no agreed one [30][31].
- **[LLM] No blind expert test of TRIZ prompting.** No study compares TRIZ prompting of a language model with a no-TRIZ baseline under blind expert ratings. One study scored novelty by embedding distance: TRIZ prompts reached 0.490–0.542 against 0.468–0.474 and gave 9.3–12.4 ideas against 19.2–24.2 [8]. Another used an LLM judge: novelty 6.8 against 7.0, with no statistical test [9]. Models recover the improving and worsening pair of a contradiction poorly (pair F1 at most 0.45 on cases, Hit@3 at most 0.28 on patents), and that pair is the step every TRIZ pipeline rests on [14].
- **The matrix's patent basis is claimed, not shown.** Its derivation from patents is asserted, not documented. Later analysts report that it fits modern patents less well. Biology resolves contradictions with principles that overlap only 12% with technology's [2][17][19].
- **What this leaves for an agent.** The evidence supports at most a handful of cheap moves taken from TRIZ, each a hypothesis to test on the agent: state the trade-off, sweep the physical fields, apply templates derived from a corpus, check for compromise. It does not support TRIZ as a validated method.

## Consolidated finding

TRIZ's public reputation rests on two claims: that its tools were distilled from a large patent corpus, and that applying them produces stronger inventions than unaided search. Neither claim has been tested to the standard the rest of this map applies.

**The derivation was never published in checkable form.** The figures for it range from "about 40 thousand" selected patents to "2.5 million" in Western seminars *(search extracts)*. The tools that grew out of it were refined by seminar trials on difficult worked problems, with no comparison group [24][26][34][41].

**Controlled comparisons find small effects that depend on the outcome measure.** Where they exist, TRIZ-style prompts tend to raise rated novelty and variety while lowering or not changing the number of ideas [1][2][8]. These effects disappear at the team level or against a brainstorming team [1][2]. In the only test that removed the matrix, they survive equally well when the principles are chosen at random [2]. That pattern fits a simpler account than the official one. The active ingredient may be a short list of abstract transformation prompts, which redirect search away from the first idea. It may not be the contradiction-to-principle lookup that TRIZ teaches as its core.

**The positive results with active controls concern descendants.** The two strongest tests that used an active control are a list of physical fields [5][6] and templates derived from a corpus of rated ads [20][21]. Both are short, concrete and cheap to apply.

**For a language-model agent, the literature offers pipelines and case studies, not tests.** Its one benchmark finding concerns the method's foundation. On TRIZBench, the best F1 for recovering a contradiction's improving and worsening pair is 0.45 [14]. AutoTRIZ diverges from textbook experts on identifying contradictions [10]. The matrix lookup recovers inventors' principles better than unaided prompting does, and plain text retrieval does as well as the matrix [14]. Whether any of this helps an agent invent is untested.

## Evidence by question

### Q1. Patent corpus or seminar experience

**Consolidated finding.** By Altshuller's own account, the information base of TRIZ came from patent analysis: the principles, the matrix, the standards and the tables of effects [1]. ARIZ, the procedure that uses that base, came from teaching and from trials on worked problems. The patent analysis is described only in round numbers. Tools were dropped on practitioners' judgement, never on test results, because no tool was ever tested against a comparison. The evidence for which tools were dropped comes largely from search extracts.

- *Patent-derived parts.* Altshuller's 1979 book is quoted as saying the principle table rests on "over 40 thousand" patents and author's certificates. These were selected, by an inventive-level cut-off, from an array of "hundreds of thousands" *(search extract of [24]; only the book's first three pages were opened)*. An altshuller.ru article gives "about 40 thousand" strong solutions. It says the standards, the tables of substance-field transformations and of physical effects, and the principle lists were all obtained by analysing large arrays of patent information *(search extract of [41])*. No opened source describes how patents were sampled or coded, or how many supported each principle.
- *Doubts inside the community.* A 2006 metodolog.ru series by L. Shub reports Altshuller citing 80–100 strong examples per principle. Forty principles at that rate make 3,200–4,000 examples, not 40,000 *(search extract of [34]; the fetched page's broken encoding still shows the fragments "(80 ? 100) ? 40" and "3.000-4.000")*. The series quotes Altshuller's letter of 31 January 1985: "Сейчас 40 приемов имеют лишь историческое значение" ("The 40 principles now have only historical significance"). It also quotes a Western trainer's claim that the 39 parameters and 40 principles came from 2.5 million patents *(search extract of [34]; the word lengths in the garbled fetched page match the quoted letter)*.
- *Seminar-derived parts.* The preface of the 1979 book says that from the 1960s, public institutes and schools arose "в которых можно было испытывать и отшлифовывать новую технологию" ("in which the new technology could be tested and polished"), about 100 of them in 80 cities. The book presents ARIZ-77 [24]. A 2016 metodolog.ru discussion counts 20 versions of ARIZ over about 30 years. A participant quotes Altshuller's note that ARIZ-85-V "опробован на многих задачах" ("has been tried on many problems") and that any change must be tried on at least 20–25 sufficiently difficult problems [26]. That was the school's standard of test: a set of worked problems, with no comparison group and no measured outcome.
- *What fell out of use.* In 1987 Altshuller said that teaching actively used no more than 1/3 of the TRIZ tools, mentioned another 1/3 in passing and left out the last 1/3. He judged the neglected 2/3 "only slightly weaker" than the third in use. He said teaching ran mainly to test new developments, and that mass invention went on without TRIZ [23]. These quotes come from two search extracts. The fetched page is dated 1987 and shows the fractions 1/3, 2/3 and 9/10, but its Cyrillic was unreadable. The Encyclopedia of TRIZ is quoted on three further points *(search extracts of [35]; pages unreadable when fetched)*:
  - Altshuller stopped improving ARIZ with ARIZ-85V.
  - In practice two ARIZes coexisted: an orthodox ARIZ-85V for teaching and private modifications for one's own use.
  - Because theoretical novelties were never tried out broadly, the theory stagnated.

  Petrov and Rubin (2009) are quoted as saying that parts 6–8 of ARIZ-85V go unused because they are poorly formalised and ineffective *(search extract of [35])*. A trizhub introduction says Altshuller was disappointed by experiments at the Dnepropetrovsk pipe plant. He then held that ARIZ-85V and the 76 standards had completed technical TRIZ *(search extract of [36]; not found in the part of the page that loaded)*.
- *The laws of evolution.* Petrov dates a five-statement list to 1956. A second system followed in 1975–1977: eight laws in three groups (statics, kinematics, dynamics), published in the 1979 book [30][31]. Neither history says how the laws were derived [30][31]. Petrov names several competing systems: Altshuller's, Zlotin and Zusman's, Litvin and Lyubomirsky's, Salamatov's and his own. He writes that no unified view of the laws has formed [30].

### Q2. Controlled tests of TRIZ against other ideation

**Consolidated finding.** The English-language tests on people are classroom studies of engineering students plus one field study in industry. In the classroom studies TRIZ raised novelty at the individual level in some samples. It never raised the number of ideas. It lost on novelty to one brainstorming team. It was no better when its matrix was replaced by random principles. The Russian-language tests examined are quasi-experiments with composite or unreported measures. No test against morphological analysis or Design Heuristics was found.

| Study | Design and sample | Comparison | Result | Bounds |
|--|--|--|--|--|
| Vargas Hernandez, Schmidt and Okudan Kremer 2012 [1] | Three US universities, Fall 2010. Individuals at UTEP: 21 control, 9 TRIZ seniors. Individuals at Maryland: 20 control, 21 TRIZ graduate students. Teams at Penn State: 120 students in 4 sections. One PowerPoint lecture and handouts of the principles and matrix. Traffic-light snow problem. | Same course, no formal method | Ideas per person: 2.050 against 1.667 (p = .2879), 4.100 against 3.800 (p = .5409), 15.000 against 16.286 (p = .6291). Novelty: 0.241 → 0.560 (+132%, p = .0004), 0.095 → 0.186 (+96%, p = .0145), and 0.683 → 0.651 at Penn State (p = .5786). Variety 1.610 against 4.200, 0.805 against 1.111 and 0.912 against 0.920, with no test. | Groups came from different sections, not randomised. Novelty is scored as the rarity of an idea's branch within each group's own pool of ideas. The text is ambiguous about which session was scored. NSF-funded. No interval reported. |
| Chulvi et al. 2013, as relayed by Du et al. 2015 [2] | 16 design teams: 7 TRIZ, 7 SCAMPER, 1 brainstorming, 1 no method | Each against each | TRIZ was more novel than SCAMPER and than no method, and less novel than the brainstorming team. TRIZ and SCAMPER had similar utility, both above brainstorming and no method. | One team per control; the review flags this. The numbers (novelty 0.404 TRIZ, 0.247 no method, 0.836 brainstorming) were seen only in a search extract. |
| Arlitt, Nix and Stone 2012, as relayed by [2] | Concept generation with a TRIZ matrix | Correct matrix against a matrix "imbedded with randomly populated inventive principles" | "No significant advantage" for the correct matrix | Sample and test not seen. The full paper is behind a paywall. |
| Ogot and Okudan 2006; González-Cruz et al. 2008; León-Rovira et al. 2008, as relayed by [2] | First-year and undergraduate design classes | Sections without TRIZ or with brainstorming | More unique feasible ideas per section and group. "115% more unique design solutions". Freshmen given TRIZ scored as more creative. | Only the review's one-line summaries were seen |
| Birdi, Leach and Magadley 2012 [2][3][4] | Design engineers in a multinational engineering firm, TRIZ course. Trainees n = 123, non-trainees n = 96 *(search extract of [4])*. Follow-up survey about 33 months after training [2]. | Non-trainees | Trainees reported more creative problem-solving skill, idea generation and motivation. Patent applications: 41% of trainees against 28% of non-trainees. Ideas per person: two against one [2]. Implementation improved significantly only on self-report [3]. | Self-selected trainees. Mostly self-report. The review notes that other events could have intervened. The only test outside a classroom. |
| Yasin and Yunus 2014, meta-analysis, as relayed by Birdi 2016 [3] | 16 studies, 42 effect sizes, engineering and technology education 2000–2012, control groups required | Control groups | Overall effect size 1.02. TRIZ 1.05. Creative problem solving 1.41. | The authors caution that the sample of articles was small. The relay mentions no adjustment for publication bias. |
| Valentine, Belski and Hamilton 2017 [5] | 79 third-year engineering students in three tutorial classes. 10 minutes. Glass-of-water problem. | Size-Time-Cost worksheet (paper n = 26, computer n = 30) against a blank sheet (n = 23) | Fluency 5.03, 5.04 and 4.20. Flexibility 3.10, 2.99 and 2.68. No significant difference (Mann–Whitney). Control against paper, fluency: d = 0.00. | Classes, not individuals, were allocated. No prior instruction. Ideas converged on about 12 concepts. Reported as a null by a group that teaches TRIZ. |

**Where TRIZ produced no more, or worse.** The cases found:

- **Number of ideas.** TRIZ never produced more ideas than control at any of the three US sites [1], and TRIZ prompts cut a model's idea count by roughly half [8].
- **Team-level novelty.** At Penn State, where teams were the unit, TRIZ did not raise novelty (0.683 against 0.651) [1].
- **Against brainstorming.** TRIZ teams were less novel than the one brainstorming team [2].
- **Against random principles.** The correct matrix gave no advantage over randomly populated principles [2].
- **A second TRIZ heuristic.** The Size-Time-Cost operator changed nothing [5].

**Russian-language classroom studies.** Examined in Q3. All are quasi-experiments without randomisation, run by the course's own teachers [27][28].

**Who would run the decisive trial.** On metodolog.ru, A. Kudryavtsev wrote in October 2010 that the effectiveness of the matrix remains an open question, because "проведение контрольных экспериментов - дело сложное и муторное" ("running control experiments is complicated and tedious") [25]. The tests found so far were run by four kinds of group: teachers of TRIZ [5][6], developers of TRIZ-derived tools [20][21], engineering-education projects funded by a science agency (the NSF grant CCLI-II 0920446 acknowledged in [1]), and analysts building updated matrices [17]. Two kinds of group have both the means and the interest to run a trial with an active control and blind raters: grant-funded design-education researchers, and builders of AI agents, for whom a prompt ablation costs little. This is a judgement from who has run tests so far, not a finding.

### Q3. Russian-language channels and what they hold

**Consolidated finding.** The Russian-language record of TRIZ is mostly practitioners' publishing: forums and encyclopedias, the Altshuller archive, his correspondence and teachers' reports. The empirical work it holds is quasi-experimental classroom research in TRIZ pedagogy. Its own critics name the matrix's effectiveness, the system of laws and the stagnation of ARIZ as unresolved.

- *Channels searched and reached.* The following were reached:
  - metodolog.ru: a forum and articles. The newer node and comment pages load; the older numbered pages are in an encoding that arrived unreadable [25][26][27][34].
  - triz-summit.ru, which hosts Petrov's histories [30].
  - triz.org.ua (Энциклопедия ТРИЗ), unreadable when fetched [35].
  - altshuller.ru, the official archive, also unreadable when fetched [23].
  - trizhub.com, which holds the Altshuller–Zlotin–Zusman correspondence of 1982–1989 [36].
  - Dissertation aggregators [28].

  CyberLeninka was found but refused automated fetches [29]. eLIBRARY was not reached. The terms searched were ТРИЗ, АРИЗ, ТРИЗ-педагогика, контрольная группа and кризис ТРИЗ; ИКР, вепольный анализ and РТВ were not searched, so this channel list is partial.
- *Empirical work found.*
  - Fedorova's 2009 candidate dissertation (Ulyanovsk) taught a "Programming + TRIZ" course over three semesters to 180 students and compared them with 72 control students in parallel groups. Creative activity was a composite of questionnaires, tests and observation. The share at the high level went from 17.92% to 25.28% in the experimental group and from 18.06% to 17.01% in the control group. The groups did not differ at the start (t = 0.243) and differed at the end (t = 2.69, critical value 2.592 at p = .01). Groups were not randomised and no interval is reported [28].
  - Paklina (2012, a Berdsk lyceum) compared one TRIZ class with one non-TRIZ class on the Torrance figural test, October 2010 to May 2011. 83.5% of the TRIZ class improved against 65% of the control class. No group sizes and no test are reported [27].
  - A Krasnoyarsk State Technical University experiment (1995–2005) reports that the originality of thinking improved over four months in 70% of the experimental group and 10% of the control group *(search extract of [29]; page refused the fetch)*.

  None measures invention or the quality of solutions. All were run by the teachers of the course.
- *What these channels list as unresolved.*
  - **The matrix.** Kudryavtsev holds that its effectiveness is still an open question, while calling the fact that it "помогает" (helps) a medical fact. L. Shub calls it, in every version from 1961 to Matrix 2003, "самым бессмысленным из всех декларируемых инструментов ТРИЗ" ("the most pointless of all the declared TRIZ tools") [25].
  - **The laws of evolution.** They have no unified system [30].
  - **ARIZ.** Its development stalled [35].
- *English-language tests missed because the method is named differently.* Several tests of TRIZ material carry other names:
  - "Creativity templates", from Systematic Inventive Thinking [20][21].
  - "Simple ideation techniques" and "Fields of MATCEMIB", from substance-field analysis [5][6].
  - The "Size-Time-Cost operator" [5].
  - "Systematic creativity" [2].
  - "Function-Based TRIZ" [2].
  - "Tendências de evolução" (trends of evolution) in a Brazilian journal [22].

  A search on "TRIZ" alone misses most of them.

### Q4. Which tools carry the effect, and can a language model run the ablation

**Consolidated finding.** No study ablated the steps of ARIZ. The partial ablations that exist point away from the matrix lookup. A random set of principles worked as well as the matrix's choice [2]. Random words also raised idea counts, while the physical-field list added breadth on top [6]. A second heuristic did nothing [5]. A language model can run such ablations at scale, but it is unreliable at the contradiction step that most tools depend on [14].

- *Which tools are used.* Altshuller's 1987 remark is covered in Q1 [23]. A survey of more than 200 industrial case papers from 1997 to 2014 found contradictions and inventive principles the most used tools (summary fetched [38]). Function analysis was mentioned in 16% of cases and the system operator in 13% *(search extract of [38])*. Use is not effectiveness: the case papers report applications, not comparisons.
- *Ablation evidence on people.*
  - **Random principles.** Arlitt et al. replaced the matrix's recommendations with random principles and found no significant loss [2].
  - **Physical-field list (MATCEMIB).** 64 Italian master's students were randomly assigned to four groups: no prompt, random keywords, the eight field names, or the field names with sub-field examples. All three prompted groups produced significantly more ideas than the unprompted group. Only the two field groups produced ideas of significantly greater breadth [6]. Earlier experiments in Australia, the Czech Republic, Finland and Russia reported at least twice as many ideas with the field names as without [6]. In the Australian study, means were about 2, 3 and 5 distinct ideas for control (21 students), random words (17) and fields (18) *(search extract of [7])*.
  - **Size-Time-Cost.** The operator changed nothing [5].
  - **Training packages.** The packages show effects [3][28], but a package cannot isolate a tool.
- *What this suggests about the active ingredient.* A short list of abstract prompts seems to carry part of the effect on the number of ideas. Content that spans distinct physical mechanisms adds breadth. The contradiction-to-principle lookup has not been shown to add anything. This is an inference from three small studies.
- **[LLM] Can a model apply the tools reliably?**
  - *TRIZBench* (Wang and Uzzi, ACL Findings 2026) built 1,354 TRIZ cases from papers and TRIZ web publications, plus 429 US patents, a subset of them labelled by humans [14].
    - Contradiction step: the best F1 for recovering the improving and worsening pair was 0.42–0.45 (Gemini-2.5-Pro). On patents, the gold pair was among the top three predictions in 24–26% of cases, and in 28% after LoRA fine-tuning.
    - Principle step on cases: the classical matrix lookup put a gold principle in the top three for 0.67 of cases, plain TF-IDF retrieval for 0.69, and LLM prompting for 0.39–0.52. An LLM reranking the matrix's candidates reached 0.71.
    - Principle step on patents: matrix 0.48, TF-IDF 0.56, LLM prompting 0.25–0.35, reranking 0.59.
    - A five-case calibration with six human participants found the same pattern: detecting a contradiction was easier than mapping the improving and worsening pair, "even for participants familiar with TRIZ" [14].
  - *AutoTRIZ* (GPT-4, 10 textbook cases, 100 runs each) matched or half-matched the textbook's contradiction within its top three detections in 7 of 10 cases [10].
  - *Contradiction extraction.* Trapp and Warschat call off-the-shelf GPT-4 "a serious alternative" for extracting contradictions from patents. The numbers were not seen [15].
  - *Error propagation.* A nine-model pipeline notes that misidentified parameters anchor every later solution to the wrong contradiction [9].
- *Implication.* An agent can run thousands of tool ablations cheaply. But with the contradiction step this unreliable, such runs would test TRIZ as a model applies it, not TRIZ. A clean ablation would take the contradiction from human labels (such as TRIZBench's labelled patents) and the principles from the matrix table by deterministic lookup. Only then should it vary which downstream tool is present.

### Q5. Laws of technical-system evolution: prediction or classification

**Consolidated finding.** No prospective test was found: no study wrote down a forecast from the laws or trends, waited, and scored it. The work that exists falls into two kinds. Some classifies past patents into stages of a trend after the fact. Some uses the trends as prompts for ideation. By the TRIZ literature's own account, there is no single agreed system of laws to test.

- *Stated requirements, no test.* Petrov's history cites requirements, drawn from Polovinkin, that a law of technology "должен допускать эмпирическую проверку" (must admit empirical checking) and must have a predictive function. It reports no test of either for any system of laws. Petrov's own forecasting method for welding rested on a study of 80,000 patents [30].
- *Retrospective fit.* De Carvalho et al. checked 16 trends against the 68 highest-generality US patents. For each trend they asked whether it could have produced the patent's solution and whether the patent contradicted it. They found that the trends often gave a valid direction, with no guarantees *(search extract of [37]; the counts of contradicting patents were not seen)*. Mann's 2003 forecasting paper illustrates the trends on a single bearing patent *(search extract of [42])*. A 2025 study sorted sewing-machine patents into the stages of one trend with 83% cross-validated accuracy. That is the accuracy of sorting, not of prediction *(search extract of [43])*.
- *Trends as ideation prompts (people).* Ibarra González, Ogliari and Scalice (2026) studied 22 teams of three Mobility Engineering students at UFSC. Each team first did traditional brainwriting for 30 minutes. It then received training and did brainwriting guided by two trends ("segment the space" and "combine with diverse systems", 15 minutes each) on the other of two problems, a backpack and a desk. Results by Mann–Whitney test, without the trends against with them [22]:

  | Measure (count of ideas) | Backpack | Desk |
  |--|--|--|
  | Original ideas | 3.727 → 9.273 (p = .017) | 4.00 → 13.36 (p < .001) |
  | All ideas (fluency) | 32.18 → 39.18 (p = .153) | 20.36 → 31.27 (p = .027) |
  | Ideas fit for the market | 25.09 → 36.00 (p = .037) | 14.00 → 27.09 (p = .001) |

  Bounds:
  - As the procedure is described, the trend session always came second, after a first session and further training, so the method is confounded with practice and training time.
  - A test for independent groups was applied to what appear to be the same teams.
  - The raters were experts, and their blinding is not stated.
  - There were two problems and two trends. The authors name these last limits.
- *Answer.* The laws and trends classify past systems. Whether they predict was not tested in any source found. No opened source states the practitioners' claim that the laws are inconsistent with one another. The nearest is Petrov's statement that several systems coexist and no unified view has formed [30].

### Q6. Checking that a solution resolves the contradiction rather than compromising

**Consolidated finding.** TRIZ's own check is a question that solvers put to themselves.

- **ARIZ-85-V, Part 7.** Step 7.2(b) asks "Какое физическое противоречие устранено (и устранено ли) полученным решением?" ("Which physical contradiction has the solution removed, and has it removed it at all?"). The part's goal is that the physical contradiction be removed "почти идеально" (almost ideally) [32].
- **MATRIZ wiki.** It adds a check on the contradiction itself: "if one of the required parameter states cannot be justified, then there is no physical contradiction", and one has a solution instead [33].

No study was found that tests whether these checks catch compromises. None was found on parameters mistranslated from Russian.

- *The step the check depends on is the weakest one in tests.* The evidence:
  - Recovering the contradiction pair reaches an F1 of at most 0.45 in models. In a five-case calibration it was harder than detecting the contradiction, even for people familiar with TRIZ [14].
  - AutoTRIZ diverged from textbook experts in identifying contradictions, and it returns one contradiction per run [10].
  - Čok et al. (2026) tested 113 students working with and without an LLM assistant. Students with the assistant rated defining contradictions as less difficult: 3.18 against 4.37 on their scale, t(111) = −4.123, p < .001, d = −0.78. Their solutions were not better on the two specialised problems (p = .479 and p = .809) [12].
- *Definitions are not tests.* Rousselot, Zanni-Merk and Cavallucci (2012) formalise technical and physical contradictions so that software can implement them *(search extract of [39])*. A definition does not show that people or models apply the check correctly.
- *What a test would need.* An external criterion: the two requirement values written down before solving, and each solution shown to meet both in full. Then judges blind to the method would have to tell resolved solutions from compromises at a rate above chance. No such test was found.

### Q7. TRIZ prompting of language models

**Consolidated finding.** [LLM] No study found compares a TRIZ-prompted model with the same model unprompted under blind expert rating. The comparisons that exist take three forms. Some measure novelty by embedding distance or with an LLM judge. Some compare a model with human TRIZ experts' textbook solutions. One tests people with and without an LLM. The studies that describe their TRIZ content use the contradiction matrix and the 40 principles; one adds an environment-based functional analysis. None uses ARIZ, substance-field analysis or the trends of evolution. The wording of IDEAFix's TRIZ prompts was not seen.

| Study | Models and task | Comparison | Measure | Result | Bounds |
|--|--|--|--|--|--|
| Carichon et al. 2026, IDEAFix [8] | Llama-3.1-70B, Qwen3-30B-A3B, Gemini-2.5-Flash, GPT-4o and Grok-4.1-fast-reasoning. Short design briefs. Four TRIZ prompt variants among 25 strategies. | Two control prompts | Distances between BERT sentence embeddings; novelty is measured against the control prompts' ideas | Ideas per prompt: 9.300–12.431 against 24.244 and 19.231, a fall of 35–62% (p = 2.65×10^-255). Novelty: 0.490–0.542 against 0.468–0.474, +3% to +16% (p = 2.24×10^-44). Diversity: 0.446–0.466 against 0.433 and 0.420 (p = .194). Rarity: p = 3.87×10^-20. | No human ratings. Preprint. Top-5 novelty is 0.563–0.597 for TRIZ against 0.571–0.586 for control, so the higher mean may partly reflect fewer ideas (my reading of their Table 8). |
| Gusarov et al. 2026 [9] | Nine small local models, run on a desktop with an 8 GB GPU. 11 chemistry problems, 99 outcomes. The model picks the parameters, a deterministic matrix lookup returns the principles, and the model writes one solution per principle. | Direct prompt for several solutions | GPT-5.2 as judge, 10-point scales | Quality 7.2 against 6.8. Novelty 6.8 against 7.0. Efficiency 7.2 against 6.8. About 25% fewer tokens. | No statistical test; the authors call the differences "indicative tendencies rather than statistically established improvements". A single LLM judge. A Perspective article. |
| Mohammadi and Zeng 2025 [11] | GPT-3.5 in a pipeline that combines environment-based design with TRIZ. Three textbook problems. One prompt per principle (40). | TRIZ experts' textbook solutions | Two graduate-student evaluators using the metrics of Shah et al. | The model exceeded the experts in variety and quantity. Its ideas varied widely in quality. | No tests. Blinding not stated. The authors note that static textbook solutions bias the comparison of quantity. |
| Jiang and Luo, AutoTRIZ [10] | GPT-4. 10 textbook cases. | None (consistency with the textbooks) | Agreement on the contradiction | 7 of 10 within the top three | No baseline without TRIZ. The authors say there is "no objective mechanism to evaluate the effectiveness of generated solutions". |
| Chen et al., TRIZ-GPT [13] | GPT-4. One case study. | Original solution | Resemblance | Solutions "closely resonate" with the original | One case |
| Čok et al. 2026 (people) [12] | 113 students analysed (62 with an LLM, 51 without), randomly assigned. Three problems. | Contradiction matrix with an LLM against the matrix alone | Design quality rated by PhD experts (two per solution on two problems, one on the third) | Method effect F(1,108) = 3.21, p = .076. Interaction with problem F(2,108) = 7.58, p = .001. Higher with the LLM only on the easier wind-turbine problem (F = 34.67, p < .001), whose students had more prompting experience. | Tests the LLM, not TRIZ. Blinding not stated. Prompting skill was not controlled. |

### Q8. Transfer beyond engineering

**Consolidated finding.** The one controlled test of a TRIZ-derived method outside engineering is strong. Systematic Inventive Thinking's creativity templates in advertising beat a free-association training of equal length, with blind judges [20]. The overlap analysis between biology and technology contradicts carrying the matrix itself over to biology [19]. Transfer to pedagogy rests only on quasi-experiments [27][28][29]. No opened source holds a controlled test of transfer to management or through OTSM-TRIZ.

- *Advertising.* Goldenberg, Mazursky and Solomon (1999, Marketing Science) ran three studies [20]:
  - **Study 1.** Six templates, inferred from 200 highly evaluated ads, explained 89% of them.
  - **Study 2.** The templates explained 50% of 200 One Show winners and finalists, against 2.5% of 200 ads that won nothing (Mann–Whitney p < .01).
  - **Study 3.** 60 paid participants, all with undergraduate degrees, were randomly assigned to no training, free-association training or template training. The two trainings took comparable time, under two hours. The template training used examples from products other than those tested. A creative director blind to the study picked the best five ideas per product. 36 further judges, blind to the origin of the ideas and randomly assigned to questionnaire versions, rated the 15 ideas on 5-point scales. Template training beat free-association training on creativity and on brand attitude for all three products, p < .01. Creativity scores:

    | Product | No training | Free association | Templates |
    |--|--|--|--|
    | Shampoo | 2.80 | 2.08 | 4.02 |
    | Diet products | 2.57 | 2.77 | 3.82 |
    | Sneakers | 2.24 | 2.81 | 3.60 |

  The working paper behind the authors' Science essay adds a test of a computer routine [21]. The routine applied the Replacement template to a database of 900 obvious symbols for 270 traits. 32 judges blind to the origin of the ads rated its ads not significantly differently from award-winning and magazine ads. All three sources beat the ads of 15 non-professionals: F(3,45) = 9.71, p < .0001, with the non-professionals lower at p < .04 in each comparison.

  Bounds:
  - These are the developers' own studies; the working paper thanks "SIT International company".
  - Groups were 20 people, and only the screened top ideas were judged.
  - The judges were lay graduates.
  - The studies covered three products and three templates. No independent replication was found.
- *Biology.* Vincent et al. (2006) report "only 12% similarity" between biology and technology in the principles their solutions illustrate. Technology works mostly by manipulating energy, biology by information and structure [19]. So the matrix's distribution of principles does not carry over to biology as it stands. The study is not a test of ideation.
- *Pedagogy.* Covered in Q3 [27][28][29].
- *Management and OTSM-TRIZ.* No controlled test was opened. A search found case studies and one 2024 "empirical study" of an "X-TRIZ" technique that ResearchGate marks as retracted *(search extract of [49])*.
- *Problems without a contradiction.* A metodolog.ru article is quoted as saying that no TRIZ practitioner, apart from the authors of the children's ARIZ, even tried to build a method for a broad range of problems that does without a contradiction *(search extract of [45])*. The framing of invention as resolving contradictions has thus not been tested against an alternative framing.
- *How transfer could be tested.* Copy Study 3's design in the target field [20]. Assign participants at random. Give the control group an active training of equal length. Have the screening blind, and the judges blind to origin. For an agent, run the same design with problems from the target field and with prompts instead of training.

### Q9. Does the matrix hold for new fields, and can its derivation be repeated

**Consolidated finding.** Critics date the patents behind the classical matrix to more than 50 years ago and describe them as mostly mechanical [2]. Tests of its fit to newer patents come from the developers of rival matrices and from a 2026 benchmark: the fit is partial, and plain text retrieval matches it [14][17][18]. The derivation has been repeated on new corpora: later patents (Matrix 2003 and its successors), software, biology and advertising. Only the advertising version was carried through to a controlled test of ideation [20].

- *Fit of the classical matrix.*
  - **Recent patents.** Du et al. relay Mann (2002) and Sheu, Chen and Yu (2012) as finding the matrix of "limited ability" to interpret recent patents and modern industries [2].
  - **Mann's follow-up.** The classical matrix scored almost 50% in Mann's 2002 study and just under 27% on patents published after July 2003. Matrix 2003 identified 198 of 206 recorded principles, or 96% *(search extracts of [18]; the article refused the fetch)*.
  - **TRIZBench.** On 429 patents spanning 83 CPC classes, the matrix's top three held a gold principle for 0.48 of patents, against 0.56 for TF-IDF retrieval [14].
  - **Determinism.** Borgianni et al. (2021) studied 161 solutions from 53 TRIZ Future Conference papers (2015–2019). They found the use of principles across kinds of contradiction close to random (probability 5.3%), which they read as rejecting a deterministic distribution. 35 of the 40 principles appeared [16].
- *Re-derivations.*
  - **Matrix 2003 and software (Mann and DeWulf, TRIZCON 2003).** They describe a matrix whose parameter list rose to 50, and a 22×22 software matrix built from patents and, outside the US, from journals and trade literature. They give no numerical accuracy test, noting that "Lack of data concerning the detailed make-up of the classical Matrix makes it impossible to fully understand" the comparison. An editor's note says about 150,000 patents were analysed after 2000 by 25 full-time analysts, at about 10 patents per analyst per day [17].
  - **Biology.** BioTRIZ [19].
  - **Advertising.** The templates from 200 ads [20].
  - **Scientific literature.** A 2025 thesis describes tools that extract inventive principles from scientific literature *(search extract of [46])*.
  - **Code changes.** No derivation was found.
- *For an agent.* One derivation sequence has been tested end to end, Goldenberg's [20][21]:
  1. Infer the transformations that recur among top-rated outputs.
  2. Check that they separate rated outputs from unrated ones (89% of the highly evaluated ads; 50% against 2.5%).
  3. Test generation with them against an active control.

  An agent could repeat it on a corpus from its own field, such as accepted against rejected changes or cited against uncited papers. No one has done so.

## Technique-by-technique test table

| Technique | Test on people | Test on language models |
|--|--|--|
| Contradiction matrix with the 40 principles | Novelty up at 2 of 3 sites, number of ideas not up [1]. More novel than SCAMPER and no method, less than one brainstorming team [2]. No better than random principles [2]. | Embedding novelty up 3–16%, ideas down 35–62% [8]. LLM-judge novelty 6.8 against 7.0, no test [9]. Pair recovery F1 ≤ 0.45 [14]. |
| The 40 principles drawn at random as provocations | As effective as the matrix's choice [2] | No test found |
| Full ARIZ (any version) | No test found; worked-problem trials only [26] | No test found |
| Ideal final result | No test found | No test found |
| 76 standards | No test found | No test found |
| List of physical fields from substance-field analysis (MATCEMIB) | More ideas than control in several countries; more breadth than random words [6][7] | No test found |
| Size-Time-Cost operator | Null: 5.03 against 5.04 ideas, n = 79 [5] | No test found |
| Trends of evolution as ideation prompts | Original ideas 3.727 → 9.273 and 4.00 → 13.36; order confounded [22] | No test found |
| Laws and trends as forecasts | No prospective test found; retrospective fit to 68 patents *(search extract)* [37] | No test found |
| Resolution-not-compromise check (ARIZ-85-V step 7.2) | No test found [32] | No test found; its prerequisite, pair recovery, is weak [14] |
| TRIZ training as a package | Field study: patent applications 41% against 28% [2]. Meta-analytic effect size 1.05 [3]. Quasi-experiments [28]. | Not applicable |
| Creativity templates from Systematic Inventive Thinking | Template training beat free association: creativity 3.60–4.02 against 2.08–2.81, p < .01 [20]. Routine ads matched award winners [21]. | No test found |
| BioTRIZ matrix | No test of ideation found; derivation only [19] | No test found |
| Matrix 2003 and the software matrix | The developers' own accuracy figures only [17][18] | No test found |
| LLM support for people applying TRIZ | Quality higher only on the easier problem; contradiction work felt easier, d = −0.78 [12] | — |
| Automated TRIZ pipelines (AutoTRIZ, TRIZ-GPT, LLM with environment-based design) | — | No comparison without TRIZ [10][13]; comparison with textbook experts, no tests [11] |

## Open questions / further work

- **Does the matrix lookup add anything** beyond the principles as stimuli? Arlitt et al.'s sample and test were not seen [2]. Settling it needs a replication with blind raters and a stated power. For agents the design is three arms at an equal number of ideas: principles chosen by the matrix, principles chosen at random, and no principles.
- **Do field sweeps of the MATCEMIB kind raise the breadth of a model's ideas,** as they do for students [6]? Untested on models.
- **Does TRIZ prompting raise the novelty of a model's ideas in blind human ratings,** or only in embedding distance? Does any gain survive when the comparison is made at an equal number of ideas, or on the top-k ideas [8]?
- **A prospective test of the laws or trends.** Forecasts would be written down and scored years later against patents. None was found.
- **A test of the resolution-not-compromise check,** on people or models. None was found.
- **The Russian-language record.** Several parts were not reached:
  - eLIBRARY was not searched.
  - The CyberLeninka full text of the Krasnoyarsk experiment refused the fetch [29].
  - Dissertations on TRIZ pedagogy and on the development of creative imagination were not searched with the terms ИКР, вепольный анализ and РТВ.
  - The Altshuller–Zlotin–Zusman correspondence (about 850,000 characters) was read only in part [36].
- **Leads not opened.** These full texts would change the weight of several rows:
  - Vargas Hernandez et al. 2013, *Journal of Mechanical Design* (doi:10.1115/1.4024976); its abstract was not available.
  - Arlitt et al. 2012 (doi:10.1115/IMECE2012-89500).
  - Dumas and Schmidt 2015 (*Journal of Engineering Design* 26:74–88). A search extract reports that TRIZ instruction raised novelty and that relational reasoning predicted the gain [40].
  - A 2025 Springer chapter comparing traditional TRIZ, a TRIZ–AI hybrid and an autonomous AI process on a lithium-ion cell production problem. Its abstract reports "significant differences in ideation productivity and solution diversity" [44].
  - Mysior and Cavallucci 2025 on LLM contradiction processing.
  - The full Spreafico and Russo survey [38].
  - Ilevbare, Probert and Phaal 2013 (*Technovation* 33:30–37).
  - The full de Carvalho et al. study [37].
  - Trapp and Warschat's numbers [15].

## How this report was made, and its limits

- **Searches and fetches.** One researcher, a Claude model, ran about 35 web searches and about 45 page fetches in English and Russian.
- **The earlier report.** The earlier report handed over for this run (2026-11-22, marked "start only") served as a set of starting sources [47]. Its TRIZ line rests on [1] and [8], and both were reopened here.
- **Pages that refused the fetch.** These publishers and sites refused automated fetches: ScienceDirect, Wiley, ASME, Springer, ResearchGate, the Royal Society, academia.edu and CyberLeninka.
- **Pages that loaded unreadable.** The pages of altshuller.ru, triz.org.ua and metodolog.ru's older section arrived with Cyrillic that could not be read.
- **Weight of search extracts.** Every claim that rests only on a search engine's extract is marked.
- **No independent check.** No test was run, and no second reader checked the sources.

## Sources

1. Vargas Hernandez N., Schmidt L.C., Okudan Kremer G.E. "Experimental Assessment of TRIZ Effectiveness in Idea Generation." ASEE Annual Conference 2012, AC 2012-4512. https://peer.asee.org/experimental-assessment-of-triz-effectiveness-in-idea-generation.pdf — full text read.
2. Du P., Miller C.G., MacDonald E.F., Gormley P. "Review of supporting and refuting evidence for Innovation Engineering practices." Design Science 1, e5, 2015. https://www.cambridge.org/core/journals/design-science/article/review-of-supporting-and-refuting-evidence-for-innovation-engineering-practices/213FA29D4BD75506887B7433655BBF5B — full text read; relays Chulvi et al. 2013, Arlitt et al. 2012, Birdi et al. 2012, Ogot and Okudan 2006, González-Cruz et al. 2008, León-Rovira et al. 2008, Mann 2002 and Sheu et al. 2012.
3. Birdi K. "Creativity training" (book chapter, 2016), White Rose eprint. https://eprints.whiterose.ac.uk/id/eprint/97334/1/Birdi%20%282016%29%20Creativity%20Training%20Book%20Chapter.pdf — pages 11–17 read; relays Yasin and Yunus 2014.
4. Birdi K., Leach D., Magadley W. "Evaluating the impact of TRIZ creativity training: an organizational field study." R&D Management 42(4):315–326, 2012. https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1467-9310.2012.00686.x — not opened (403); sample sizes from a search extract.
5. Valentine A., Belski I., Hamilton M. "Can Idea Generation Techniques Impede Effective Ideation?" AAEE 2017. https://aaee.net.au/wp-content/uploads/2018/09/AAEE2017-Valentine_Belski_Hamilton-Can_idea_generation_techniques_impede_effective_ideation.pdf — full text read.
6. Nakagawa T. Personal report on TRIZ Future Conference 2016 papers, section E (education), including Belski et al. on MATCEMIB in Italy. https://www.osaka-gu.ac.jp/php/nakagawa/TRIZ/eTRIZ/eforum/e2017Forum/eNaka-TFC2016-PersonalRep/eNaka-TFC2016-Report-E-170521.html — read.
7. Belski I., Livotov P., Mayer O. "Eight Fields of MATCEMIB Help Students to Generate More Ideas." Procedia CIRP, 2016. https://www.sciencedirect.com/science/article/pii/S2212827116001852 — not opened (403); group means from a search extract.
8. Carichon F., Sharma S., Girard M., Rampa R., Farnadi G. "IDEAFix: Evaluation Framework for Creative Defixation Prompting in LLMs." arXiv:2606.00875v1, 30 May 2026. https://arxiv.org/html/2606.00875v1 — read, including Tables 1, 8 and 9.
9. Gusarov S., Sapelnikova S., Valdes J.J., Hu A., Stoyanov S.R. "Integrating the Theory of Inventive Problem Solving with Large Language Models…" ChemEngineering 10(4):54, 21 April 2026. https://www.mdpi.com/2305-7084/10/4/54 — read.
10. Jiang S., Luo J. et al. "AutoTRIZ: Artificial Ideation with TRIZ and Large Language Models." arXiv:2403.13002v2. https://arxiv.org/html/2403.13002v2 — read.
11. Mohammadi and Zeng. "Enhancing TRIZ through environment-based design methodology supported by a large language model." AI EDAM 39, e12, 2025. https://www.cambridge.org/core/product/C3305E839793A17763076FF8BF510E08/core-reader — read in part.
12. Čok V., Motte D., Hmina K., El Hassani I., Demšar I., Tavčar J., Vukašinović N. "Evaluating TRIZ with and without LLM support: an experimental study on engineering problem-solving." Proceedings of the Design Society 6 (DESIGN 2026), 507–516. https://www.cambridge.org/core/journals/proceedings-of-the-design-society/article/evaluating-triz-with-and-without-llm-support-an-experimental-study-on-engineering-problemsolving/09B3955101E1013E73E8EB6C528DAE56 — read.
13. Chen L., Song Y., Ding S., Sun L., Childs P., Zuo H. "TRIZ-GPT: An LLM-augmented method for problem-solving." arXiv:2408.05897, 2024. https://arxiv.org/abs/2408.05897 — abstract read.
14. Wang Z., Uzzi B. "Inventive Problem Solving with LLMs: A Benchmark for TRIZ Reasoning." Findings of ACL 2026, 36084–36101. https://aclanthology.org/2026.findings-acl.1798.pdf — pages 1–2 and 5–7 read.
15. Trapp S., Warschat J. "LLM-based Extraction of Contradictions from Patents." arXiv:2403.14258, 2024. https://arxiv.org/abs/2403.14258 — abstract read.
16. Borgianni Y., Fiorineschi L., Frillici F.S., Rotini F. "The process for individuating TRIZ Inventive Principles: deterministic, stochastic or domain-oriented?" Design Science 7, e12, 2021. https://www.cambridge.org/core/journals/design-science/article/process-for-individuating-triz-inventive-principles-deterministic-stochastic-or-domainoriented/81CEAB2A6483D6A7D42010A22F5B9839 — read in part.
17. Mann D., DeWulf S. "Updating the TRIZ Contradiction Matrix." TRIZCON 2003, mirrored by T. Nakagawa. https://www.osaka-gu.ac.jp/php/nakagawa/TRIZ/eTRIZ/epapers/e2003Papers/eMannDeWulf0303/eMannMatrix030316.html — read.
18. Mann D. "Comparing the Classical and New Contradiction Matrix, Part 2: Zooming In." The TRIZ Journal. https://triz-journal.com/comparing-classical-new-contradiction-matrix-part-2-zooming/ — not opened (522/500); figures from search extracts.
19. Vincent J.F.V., Bogatyreva O.A., Bogatyrev N.R., Bowyer A., Pahl A.-K. "Biomimetics: its practice and theory." J. R. Soc. Interface 3(9):471–482, 2006. https://doi.org/10.1098/rsif.2006.0127 — abstract read through Europe PMC: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1098/rsif.2006.0127&resultType=core&format=json
20. Goldenberg J., Mazursky D., Solomon S. "The Fundamental Templates of Quality Ads." Marketing Science 18(3):333–351, 1999. https://business.columbia.edu/sites/default/files-efs/pubfiles/3384/fundamental.pdf — pages 345–347 read.
21. Goldenberg J., Mazursky D., Solomon S. "Templates in Creative Sparks" (the working paper behind "Creative Sparks", Science 285:1495–1496, 1999). https://faculty.runi.ac.il/jgoldenberg/pdf/sparks.pdf — pages 1–13 read.
22. Ibarra González C.J., Ogliari A., Scalice R.K. "Além da fluência criativa: efeitos das tendências de evolução da TRIZ na geração de ideias em sessões de Brainwriting." Revista Delos 19(81):1–17, 2026. https://ojs.revistadelos.com/ojs/index.php/delos/article/download/9556/5169/21364 — pages 1–2 and 8–12 read.
23. Altshuller G.S. "ТРИЗ: проблемы перехода к массовому внедрению. Конспект выступления." 1987. https://www.altshuller.ru/engineering/engineering15.asp — fetched, but the Cyrillic was unreadable; quotes from two search extracts.
24. Altshuller G.S. Творчество как точная наука. Moscow: Sovetskoe Radio, 1979. https://pqm-online.com/assets/files/lib/books/altshuller.pdf — pages 1–3 read; the patent-count quote is from a search extract.
25. metodolog.ru, comment thread "Что сделано и что предстоит", October 2010 (A. Kudryavtsev; L. Shub). https://www.metodolog.ru/comment/12108 — read.
26. metodolog.ru, comment thread "АРИЗ", August 2016 (Kaplan; Frenklach; Kudryavtsev). https://metodolog.ru/comment/38683 — read in part.
27. Paklina E.P. "Построение цели и контроль ее выполнения в ТРИЗ-педагогике." metodolog.ru, 15 January 2012. https://www.metodolog.ru/node/1296 — read.
28. Fedorova E.A. "Развитие творческой активности студентов средствами ТРИЗ-педагогики." Candidate dissertation, Ulyanovsk State Pedagogical University, 2009. https://nauka-pedagogika.com/pedagogika-13-00-01/dissertaciya-razvitie-tvorcheskoy-aktivnosti-studentov-sredstvami-triz-pedagogiki — read in part.
29. "Эксперимент как метод изучения эффективности практик и нововведений в высшем образовании." CyberLeninka. https://cyberleninka.ru/article/n/eksperiment-kak-metod-izucheniya-effektivnosti-praktik-i-novovvedeniy-v-vysshem-obrazovanii — not opened (403); figures from a search extract.
30. Petrov V. "История законов развития систем." TRIZ Summit. https://triz-summit.ru/triz/history/204833/ — read in part.
31. Wikibooks. "Теория решения изобретательских задач/История разработки законов развития технических систем." https://ru.wikibooks.org/wiki/%D0%98%D1%81%D1%82%D0%BE%D1%80%D0%B8%D1%8F_%D1%80%D0%B0%D0%B7%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B8_%D0%B7%D0%B0%D0%BA%D0%BE%D0%BD%D0%BE%D0%B2_%D1%80%D0%B0%D0%B7%D0%B2%D0%B8%D1%82%D0%B8%D1%8F_%D1%82%D0%B5%D1%85%D0%BD%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D1%85_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC — read in part.
32. Altshuller G.S. АРИЗ-85-В, Часть 7 (mirror). https://teorsm.narod.ru/index/0-53 — read; original at https://altshuller.ru/triz/ariz85v-7.asp
33. MATRIZ knowledge base. "Physical contradiction." https://wiki.matriz.org/knowledge-base/triz/problem-solving-tools-5890/contradictions/physical-contradiction-6056/ — read.
34. metodolog.ru, series "Осторожно! Таблица технических противоречий" (2006; part 8 signed by L. Shub). https://www.metodolog.ru/00652/00652.html and https://www.metodolog.ru/00782/00782.html — fetched, but the Cyrillic was unreadable; content from search extracts.
35. Энциклопедия ТРИЗ. "АРИЗ-85В: 15 лет спустя" (1999) and "Современные тенденции развития АРИЗ." https://triz.org.ua/data/w17.html and https://www.triz.org.ua/data/w55.html — fetched, but the Cyrillic was unreadable; content from search extracts.
36. TRIZHub. "Переписка Альтшуллера, Злотина, Зусман (1982–1989)." https://trizhub.com/ru/articles/92 — first part read; the quoted introduction is from a search extract.
37. de Carvalho M.A., da Rocha L.L.V., Zanoni A.P., Boell H.F., Back N., Ogliari A. "Validity of Technical System Evolution Trends – A Patent Study." https://www.researchgate.net/publication/255630082_VALIDITY_OF_TECHNICAL_SYSTEM_EVOLUTION_TRENDS_-_A_PATENT_STUDY — not opened; content from search extracts.
38. Spreafico C., Russo D. "TRIZ Industrial Case Studies: A Critical Survey." Procedia CIRP 39:51–56, 2016, doi:10.1016/j.procir.2016.01.165. Summary read at https://rosetta.vn/triz/triz-industrial-case-studies-a-critical-survey/; the percentages are from a search extract.
39. Rousselot F., Zanni-Merk C., Cavallucci D. "Towards a formal definition of contradiction in inventive design." 2012. https://www.researchgate.net/publication/232807818_Towards_a_Formal_Definition_of_Contradiction_in_Inventive_Design — not opened; search extract.
40. Dumas D., Schmidt L. "Relational reasoning as predictor for engineering ideation success using TRIZ." Journal of Engineering Design 26(1–3):74–88, 2015. https://www.researchgate.net/publication/303027076_Predicting_Creative_Problem_Solving_in_Engineering_Design — not opened; search extract.
41. Altshuller G.S. "Сила знания, или Как объять необъятную фантазию." https://www.altshuller.ru/triz/triz10.asp — not opened; search extract.
42. Mann D. "Better technology forecasting using systematic innovation methods." Technological Forecasting and Social Change, 2003. https://www.sciencedirect.com/science/article/abs/pii/S0040162502003578 — not opened; search extract.
43. Journal of Engineering Design, 2025, OTEC trend classification of sewing-machine patents. https://www.tandfonline.com/doi/pdf/10.1080/09544828.2025.2544108 — not opened; search extract.
44. "AI in TRIZ Problem Solving Study" (Springer chapter 978-3-032-08847-5_3, as uploaded to Scribd). https://www.scribd.com/document/954387438/978-3-032-08847-5-3 — abstract read.
45. metodolog.ru. "Как нам упростить ТРИЗ." https://www.metodolog.ru/node/2002 — not opened; search extract.
46. Douard N. "TRIZ-guided discovery of interdisciplinary innovation patterns…" PhD thesis, 2025. https://theses.hal.science/tel-05483506v1/file/DOUARD_Nicolas_2025_ED269.pdf — not opened; search extract.
47. Earlier report in this repository: research/2026-11-22_discovering-subtopics-evidence.md (2026-11-22, start only) — used as starting sources.
48. (not used)
49. "Solving organizational problems using 'X-TRIZ' technique: empirical study" (BIO Web of Conferences, 2024; marked retracted on ResearchGate). https://researchgate.net/publication/377183206_Solving_organizational_problems_using_X-TRIZ_technique_empirical_study — not opened; search extract.

## Candidate techniques

Each entry covers a technique that the evidence supports or leaves open. It gives the test on people, the test on language models, the technique as one instruction to an agent, and the outcome that would refute its usefulness for an agent. "Equal number of ideas" means the comparison holds the count of ideas fixed. Where it cannot, the comparison uses the top-k ideas, because a technique that cuts the count can raise mean novelty by itself [8].

**A. State the trade-off, then generate one solution per inventive principle chosen for it**
- *People:* Rated novelty rose from 0.241 to 0.560 (p = .0004) and from 0.095 to 0.186 (p = .0145) among individuals at two sites. It did not rise at the team site (p = .5786), and the number of ideas never rose [1]. TRIZ teams were more novel than SCAMPER teams and less novel than one brainstorming team [2]. The correct matrix gave no advantage over random principles [2].
- *Language models:* With embedding-based novelty, TRIZ prompts reached 0.490–0.542 against 0.468–0.474 but gave 35–62% fewer ideas, and no humans rated them [8]. With an LLM judge, novelty was 6.8 against 7.0 and quality 7.2 against 6.8, with no test [9]. The contradiction pair is recovered with F1 ≤ 0.45 [14].
- *As one instruction:* "Before proposing solutions, write the problem as 'improving A worsens B'. Take the 3–4 inventive principles the contradiction matrix lists for that pair, and write one solution per principle that improves A without worsening B."
- *Refuted if:* Take at least 20 design problems and have experts rate the ideas blind. The agent with the instruction produces ideas no more novel and no more feasible than the same agent without it, at an equal number of ideas (paired test, p ≥ .05). Or its ideas are no better than ideas from randomly drawn principles.

**B. Random inventive principles as provocations**
- *People:* Randomly populated principles matched the correct matrix ("no significant advantage" for the matrix). The sample size was not seen [2].
- *Language models:* None found.
- *As one instruction:* "Draw three of the 40 inventive principles at random and force one idea out of each."
- *Refuted if:* Ideas made under random principles are no more novel in blind ratings, and cover no more distinct mechanisms, than ideas made with no stimulus, at an equal number of ideas.

**C. Sweep the physical fields (MATCEMIB)**
- *People:* 64 master's students were randomly assigned to four groups. The field names and random keywords both raised the number of ideas over no prompt; only the field names raised breadth [6]. Earlier studies in four countries found at least twice as many ideas [6]. Not every TRIZ heuristic list works: Size-Time-Cost was null [5].
- *Language models:* None found.
- *As one instruction:* "Propose at least one mechanism from each field: mechanical, acoustic, thermal, chemical, electrical, magnetic, intermolecular, biological. Name the field each idea uses."
- *Refuted if:* Coders blind to the condition find that the agent's output covers no more distinct physical mechanisms than an unprompted output of equal length. Or the added ideas are infeasible at a higher rate.

**D. Generate by templates derived from a corpus of rated outputs**
- *People:* In a randomised test against free-association training of equal length, with blind screening and blind judges, template-trained groups of 20 scored creativity 3.60–4.02 against 2.08–2.81, p < .01 [20]. A mechanical template routine produced ads rated level with award winners [21]. Both studies are the developers' own and cover advertising only.
- *Language models:* None found.
- *As one instruction:* "Before generating, take the highest-rated past solutions in this field. Name the few transformations that recur among them and rarely among ordinary ones. Generate by applying each transformation to the present problem."
- *Refuted if:* On held-out data, the templates the agent infers explain no larger share of top-rated outputs than of ordinary ones. Or blind judges rate template-guided ideas no higher than free generation of equal length.

**E. Trends of evolution as ideation prompts**
- *People:* Original ideas rose from 3.727 to 9.273 and from 4.00 to 13.36 (p = .017 and p < .001, 22 teams), but the trend session always came second [22].
- *Language models:* None found.
- *As one instruction:* "Place the current system on a trend of evolution (from one system to two to many; segmenting the space) and propose the next stage."
- *Refuted if:* With the order counterbalanced, trend-guided ideas are no more original or fit for the market than ideas from an equally long second session without trends. As forecasts, the trends are refuted if forecasts written down in advance fare no better than chance against later patents; no such test exists.

**F. Check that a solution resolves the contradiction instead of compromising**
- *People:* No test found. The check exists as ARIZ-85-V step 7.2(b) [32] and as the MATRIZ justification test [33].
- *Language models:* None found. Its prerequisite, stating the contradiction pair, is weak in models (F1 ≤ 0.45) and harder than detection for people [14].
- *As one instruction:* "For each candidate, write the two conflicting requirements with target values and show that the solution meets both in full. If it meets either only in part, label it a compromise and keep searching."
- *Refuted if:* Judges blind to the label cannot tell solutions that pass the check from labelled compromises at a rate above chance. Or solutions that pass rate no higher in novelty or feasibility than those that fail.

**G. Look up principles in the matrix table instead of recalling them**
- *People:* The lookup added nothing over random principles [2].
- *Language models:* The lookup put a gold principle in the top three for 0.67 of cases and 0.48 of patents. LLM prompting reached 0.39–0.52 and 0.25–0.35, and TF-IDF retrieval 0.69 and 0.56 [14]. This measures fidelity to inventors' choices, not the value of ideas.
- *As one instruction:* "When a contradiction calls for inventive principles, take them from the contradiction-matrix table rather than from memory."
- *Refuted if:* Under blind rating, ideas from looked-up principles are no better than ideas from recalled or random principles.

**H. Size-Time-Cost operator (open; the one test was null)**
- *People:* 5.03 against 5.04 ideas, d = 0.00. 79 students, no prior instruction [5].
- *Language models:* None found.
- *As one instruction:* "Ask how you would solve the problem if the object were very large or very small, if time were unlimited or nearly zero, and if money were unlimited or nearly zero."
- *Refuted if:* The agent produces no more distinct ideas than with no prompt at equal length, as people did.

**I. Ideal final result (open)**
- *People:* No test found.
- *Language models:* None found.
- *As one instruction:* "Describe the ideal result, in which the function is achieved with nothing added ('the element does it itself'). Then work back to the nearest solution you can build."
- *Refuted if:* Blind-rated novelty and feasibility do not differ from the same agent without the instruction.

**J. Full ARIZ (open; too long for one instruction)**
- *People:* No controlled test found. The school's test was trial on 20–25 difficult worked problems [26].
- *Language models:* None found. None of the pipelines opened reports a comparison of ARIZ with anything [10][11][13].
- *As one instruction:* "Work through ARIZ-85-V parts 1–7 for this problem before proposing solutions."
- *Refuted if:* At equal time or tokens, the agent running ARIZ solves no more benchmark inventive problems, judged blind against reference solutions, than the same agent using technique A alone.

<!-- reused: none -->
<!-- route: direct; broader: no; reason: cluster route: the nine questions of one cluster of the question map were researched -->
<!-- COMPLETE -->
