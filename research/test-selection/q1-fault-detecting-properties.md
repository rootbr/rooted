# Q1 — Which test properties predict fault detection, and which only add cost

## Answer

The property that most consistently predicts whether a test detects real faults is whether its oracle notices a change to the behaviour it executes, measured as mutants killed on that code; how much code the test runs and how many tests the suite holds predict little once that is known. Mutant detection correlates with real-fault detection independently of statement coverage over 357 real faults (F6), and live mutants on code the existing tests already covered were coupled to 70% of 1,502 high-priority Google bugs (F8). Suites ranked highest by mutation score detect 8–46% more real faults than random suites of the same size, although the correlation of mutation score with real faults is weak once size is fixed (F5, F7), so mutants guide what to add better than they grade a whole suite. Coverage separates executed from unexecuted code and little more: with size controlled its correlation with mutant detection falls to low–moderate and to about zero in some projects (F1), coverage-directed generated suites found up to 40.6% fewer faults than random suites of equal size (F4), and covered methods whose body can be deleted without any test failing are 9% of methods across 21 projects and over a third under system tests (F13, F14); one cross-project study contradicts the weak correlation (F2). Test count predicts neither value nor cost: the number of test methods is an unreliable proxy for both (F3), and for LLM-generated suites size correlates only weakly with mutation score, while tests generated from buggy code assert the bug (F15). Redundancy measured by coverage is not redundancy for faults: coverage-based reduction loses much fault detection while mutant-based reduction mostly keeps it (F16), and on 1,478 real failed CI builds reduced suites missed 10–26% of the builds even under the most favourable failure-to-fault mapping (F17). Industrial data show that most executed tests add run time without signal: 91% of 5.5 million affected Google test targets never failed, and targets more than 10 dependency edges from the change hardly ever broke (F18); almost 99.9% of Meta's dependency-selected tests pass (F19). Flakiness, the second cost, grows with test size more than with tool: 14% of Google's large tests flaked against 0.5% of small ones, and binary size and memory predicted flakiness better than the use of WebDriver (F22). Asynchronous waiting causes about 45% of flaky tests in both general and UI suites, and 78% of flaky tests were flaky from the commit that added them (F24, F25). Larger tests did not buy different detection: in 17 Java projects unit and integration tests showed no significant difference in killing mutants of any of five defect types (F26), and not every surviving mutant deserves a test, because a test pinning an unproductive mutant is a change detector (F9).

## Findings

### F1 Coverage predicts mutant detection weakly once suite size is held fixed

Once the number of test methods is controlled, the correlation between coverage and mutant detection drops to low–moderate, and in some projects to about zero; stronger coverage criteria add nothing.

- **Source:** Laura Inozemtseva, Reid Holmes, "Coverage Is Not Strongly Correlated with Test Suite Effectiveness", ICSE 2014, https://www.cs.ubc.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf — Abstract; § 4.3 and Answer 3; Tables 3–5. Also in the prior note `unit-testing-and-test-quality.md`, which had the abstract only.
- **Quote:** "Joda Time was at one extreme: the correlation between coverage and effectiveness ranged from 0.80 to 0.85 when suite size was ignored, but dropped to essentially zero when suite size was controlled for." (§ 4.3)
- **Kind:** observational study on open-source projects. It samples random subsets of each project's own test methods and counts mutants killed with PIT.
- **Numbers:**
  - The sample was 5 Java systems of up to 724,000 SLOC and 31,000 suites, 1,000 per size from 3 to the largest power-of-ten pattern.
  - With size ignored, Kendall τ between coverage and normalized effectiveness was 0.50–0.84 for four projects and −0.35 for HSQLDB (Table 3), and 0.79–0.95 for raw effectiveness (Table 4). All entries were significant at 99.9%.
  - With size controlled, the correlation was "low to moderate". For Apache POI the raw measure stayed at 0.46–0.85.
  - Statement, decision and MC coverage correlate with each other at τ 0.91–0.92 (Table 5).
  - Suite size versus effectiveness gives r² 0.26–0.97 normalized and 0.69–0.99 raw (Answer 1).
  - In HSQLDB "the suites with higher coverage contain test cases that run a lot of code but do not kill many mutants in that code" (§ 4.2).
- **Strength:** moderate. The measure is mutants on 5 systems, not real faults, and the random-subset design is the one F3 and F11 criticise.
- **Contradicted by:**
  - F2: across projects, statement coverage predicts mutation kills with R² 0.94, and suite size is unimportant.
  - F3: size is not a confounder, and random-subset selection is a flawed design.
  - F15: for LLM-generated suites, size is not a dominant confounder.

### F2 Across projects, statement coverage predicts mutation kills well

When each project's single real suite is the unit, statement coverage predicts mutation kills with R² 0.94, and suite size does not matter.

- **Source:** Rahul Gopinath, Carlos Jensen, Alex Groce, "Code Coverage for Suite Evaluation by Developers", ICSE 2014, https://raw.githubusercontent.com/rahulgopinath/rahulgopinath.github.io/master/resources/icse2014/gopinath2014code.pdf — § 7 Conclusion; § 4 on project counts. From the prior note, reopened here for the numbers.
- **Quote:** "For both original and generated suites, statement coverage is the best predictor for mutation kills, and in fact does a relatively good (R2 = 0.94 for original tests and 0.72 for generated tests) job of predicting suite quality. SUT size, code complexity, and suite size do not turn out to be important." (§ 7)
- **Kind:** observational study on open-source projects. The sample was GitHub Maven projects; PIT produced results for 259 original suites, and Randoop suites came from 437 projects.
- **Numbers:**
  - Statement coverage gives R² 0.94 on original suites and 0.72 on generated suites.
  - For suites with branch coverage of at least 80%, statement coverage gives R² 0.98.
  - The measure is mutants (PIT), not real faults.
- **Strength:** moderate. The sample is large and the suites are real, but the study uses mutants only and one mutation tool. It answers "which project's suite is better", not "which test within a project".
- **Contradicted by:** F1, within projects with size controlled.

### F3 Suite size is neither a confounder nor a cost measure, and coverage stops paying off early

Test-set size is neither a confounder nor a valid cost proxy. Coverage-adequate selection exhausts its usefulness before mutation-adequate selection does, so mutation pays after coverage is met.

- **Source:** Yiqun T. Chen, Rahul Gopinath, Anita Tadakamalla, Michael D. Ernst, Reid Holmes, Gordon Fraser, Paul Ammann, René Just, "Revisiting the Relationship Between Fault Detection, Test Adequacy Criteria, and Test Set Size", ASE 2020, https://www.cs.ubc.ca/~rtholmes/papers/ase_2020_chen.pdf — Abstract; § 6.2–6.3; § 7 Discussion; § 8 Conclusions.
- **Quote:** "Test set size, however, is an imperfect and unreliable proxy for such quantities." (§ 7, on execution and construction cost) "Using the proposed methodology, this paper concludes that adequacy-based test selection is superior to random selection and that mutation-based test selection is most effective when employed after coverage has exhausted its usefulness." (§ 8)
- **Kind:** observational study on open-source projects. It simulates adequacy-based selection over 231 Defects4J real faults with their developer-written tests and uses Major mutants, 100 trials per fault.
- **Numbers:**
  - The data are 231 real faults.
  - Up to coverage adequacy, coverage-based and mutation-based selection of equal size perform about the same, and both beat random selection (Fig. 5).
  - The hybrid "Coverage-Mutation" selection achieves the highest fault-detection probability at each step (Fig. 6).
  - § 7 adds two points:
    - A test method can be "unit tests to system tests, executing just a few instructions or millions of instructions".
    - "Test execution cost can and should be directly measured as run time of a test".
- **Strength:** moderate. The faults are real and the analysis is careful, but the data are one benchmark and the results are simulated selections rather than developer behaviour.
- **Contradicted by:**
  - F1 and F7 treat size as a confounder.
  - F3 argues that their random-selection design produces the effect.

### F4 Tests generated to satisfy coverage can find fewer faults than random tests of the same size

Test suites generated specifically to satisfy a structural coverage criterion often find fewer faults than random suites of equal size. Coverage works better as a filter than as a target.

- **Source:** Gregory Gay, Matt Staats, Michael Whalen, Mats P. E. Heimdahl, "The Risks of Coverage-Directed Test Case Generation", IEEE TSE 41(8), 2015 (author preprint), https://greg4cr.github.io/pdf/15covrisks.pdf — Abstract; § 1.
- **Quote:** "Our results show that for three of the four coverage criteria—in four of our industrial systems—the automatically generated test suites perform significantly worse than randomly generated test suites of equal size (up to 40.6% fewer faults found when coupled with an output-only oracle)." (§ 1)
- **Kind:** controlled experiment. The subjects were seven industrial and NASA models (Rockwell Collins, NASA, infusion pumps) with condition, decision, MC/DC and OMC/DC criteria. Faults were mutants, plus real faults for two systems, under output-only and maximal oracles.
- **Numbers:**
  - Coverage-directed suites found up to 40.6% fewer faults than equal-size random suites.
  - Random suites reduced to a coverage-providing subset found up to 13.5% more faults than coverage-generated suites.
  - Even the better criterion generally found "fewer than 50% of the faults with the standard output-only oracle".
- **Strength:** moderate. It is a controlled design, but the domain is synchronous critical-system models, so transfer to application code is not shown.
- **Contradicted by:** none found.

### F5 Only strong mutation raises fault revelation much above random selection, and only near the top

Among statement, branch, weak and strong mutation, only strong mutation raises real-fault revelation substantially above random suites of equal size. It does so only at the highest adequacy levels.

- **Source:** Thierry Titcheu Chekam, Mike Papadakis, Yves Le Traon, Mark Harman, "An Empirical Study on Mutation, Statement and Branch Coverage Fault Revelation that Avoids the Unreliable Clean Program Assumption", ICSE 2017, https://discovery.ucl.ac.uk/10058915/7/Chekam_ICSE17.pdf — Abstract; § V.B (RQ2); Table on coverage thresholds.
- **Quote:** "Our findings also revealed that fault revelation starts to increase significantly only once relatively high levels of coverage are attained." (Abstract) "Furthermore, for strong mutation, the average fault revelation rate was 5% higher than the arbitrary test sets (for the highest 20%). This increases to approximately 13% and 18% when considering the test suites that had the highest 10% and 5% coverage attainment." (§ V.B)
- **Kind:** observational study on open-source projects. The data are 61 real faults in 4 C programs (145,000 LOC) with test pools augmented by KLEE and by hand. Coverage was recomputed on each faulty version.
- **Numbers:**
  - At the top 5%, average fault revelation was 0.553 for statement, 0.564 for branch, 0.555 for weak mutation and 0.684 for strong mutation.
  - Strong mutation versus random at the top 5% gives Â12 = 0.340 with p = 1.6e−7.
  - Statement and branch differ from random by only 0.9–5.5 points.
  - 21 faults are coupled only to strong mutation.
- **Strength:** moderate. The faults are real and the method avoids the clean-program assumption, but there are 4 C utilities and 61 faults.
- **Contradicted by:** none found. F7 agrees on the threshold behaviour.

### F6 Mutant detection tracks real-fault detection independently of coverage

A suite's mutant detection correlates with its real-fault detection independently of statement coverage, and more strongly than coverage does. 73% of real faults are coupled to common mutants.

- **Source:** René Just, Darioush Jalali, Laura Inozemtseva, Michael D. Ernst, Reid Holmes, Gordon Fraser, "Are Mutants a Valid Substitute for Real Faults in Software Testing?", FSE 2014, https://homes.cs.washington.edu/~rjust/publ/mutants_real_faults_fse_2014.pdf — § 1 contributions; § 3.3; § 5 Conclusion; Table 5.
- **Quote:** "This correlation exists even if code coverage is controlled, and this correlation is stronger than the correlation between statement coverage and real fault detection." (§ 5)
- **Kind:** observational study on open-source projects. The data are 357 real faults in 5 Java programs (321,000 LOC) and 230,000 mutants, with developer-written and generated suites.
- **Numbers:**
  - 73% of real faults are coupled to at least one mutant, 10% need a new or stronger operator, and 17% are coupled to no mutant.
  - The mutation-score correlation is significantly higher than the statement-coverage correlation, by Wilcoxon test with p < 0.05, for all programs except Time (p > 0.2).
  - With coverage controlled, T̃fail has a significantly higher mutation score for 21/22, 27/32, 76/80 and 18/18 faults (Table 5).
  - Conditional-operator, relational-operator and statement-deletion mutants are most often coupled to real faults.
- **Strength:** strong for coupling and moderate for correlation. The faults are real and many, but suite size was not controlled (F7).
- **Contradicted by:** F7, where correlations become weak when suite size is controlled.

### F7 Mutation score correlates weakly with real faults at fixed size, but its top suites find more

With test-suite size controlled, mutation score correlates only weakly with real-fault detection. The suites ranked highest by mutation score still detect significantly more real faults than random suites of equal size.

- **Source:** Mike Papadakis, Donghwan Shin, Shin Yoo, Doo-Hwan Bae, "Are Mutation Scores Correlated with Real Fault Detection? A Large Scale Empirical Study on the Relationship Between Mutants and Real Faults", ICSE 2018, https://mpapad.github.io/publications/pdfs/ICSE2018.pdf — Abstract; § 4 (Fig. 3 and the paragraph after it); § 5.1.
- **Quote:** "Taken together, our data suggest that mutants provide good guidance for improving the fault detection of test suites, but their correlation with fault detection are weak." (Abstract) "Specifically, the average improvements on fault detection for the top ranked 25% and 10% of the test suites are 8% and 11% for Defects4J and 18% and 46% for CoreBench." (§ 4)
- **Kind:** observational study on open-source projects. The data are Defects4J (5 Java programs) and CoREBench (4 C programs), real faults and developer plus generated test pools (1,375,341 generated tests).
- **Numbers:**
  - Top-ranked suites improve detection by 8% and 11% (Defects4J) and 18% and 46% (CoREBench).
  - About 1% of all mutants have behaviour similarity to a fault above 0.5 (Ochiai). The authors attribute the weak correlation to "irrelevant mutants".
- **Strength:** moderate–strong. The faults are real, two languages are covered, and the design is size-controlled.
- **Contradicted by:**
  - F6, a correlation that holds independently of coverage but without size control.
  - F3, which disputes size as a confounder.

### F8 At Google, live mutants on covered code anticipated most high-priority bugs

At Google, mutants on code the existing tests already covered would have flagged 70% of high-priority bugs at the bug-introducing change. Developers shown mutants wrote more and stronger tests.

- **Source:** Goran Petrović, Marko Ivanković, Gordon Fraser, René Just, "Does mutation testing improve testing practices?", arXiv 2103.07189 (2021; the search listing names ICSE 2021), https://arxiv.org/pdf/2103.07189 — Abstract; § III (RQ1, RQ2); § IV.C (RQ3); § IV.D (RQ4).
- **Quote:** "RQ3: Mutants are coupled with 70% of high-priority bugs, for which mutation testing would have reported a live, fault-coupled mutant on the bug-introducing change." "Recall that each bug-introducing change was covered by the existing tests, suggesting that code coverage had exhausted its usefulness." (§ IV.C)
- **Kind:** industrial measurement. The data are almost 15 million mutants over six years and 662,584 code changes. The design is interventional but not randomized.
- **Numbers:**
  - 1,043 of 1,502 high-priority bugs (70%) were coupled; 459 (30%) were not.
  - Of 50 sampled uncoupled bugs, 14 involved a weak operator, 13 a missing operator and 23 had no such operator.
  - RQ1: "As exposure to mutation testing increases, developers tend to write more tests".
  - RQ2: they "write stronger tests in response to mutants".
  - RQ4: "In more than 90% of cases, either all mutants in a line are killed, or none are."
- **Strength:** strong for industrial relevance. It is one company and one operator set, and it is observational.
- **Contradicted by:** none found.

### F9 Most raw surviving mutants are unproductive, and tests written to kill them are change detectors

Most raw surviving mutants are unproductive: killing them would not improve the suite. A test written for one pins the implementation rather than the specification.

- **Source:**
  - Goran Petrović, Marko Ivanković, Gordon Fraser, René Just, "Practical Mutation Testing at Scale: A view from Google", arXiv 2102.11378v2 (IEEE TSE per the search listing), https://arxiv.org/pdf/2102.11378 — § 1.
  - Goran Petrović, Marko Ivanković, "State of Mutation Testing at Google", ICSE-SEIP 2018, https://research.google.com/pubs/archive/46584.pdf — Abstract; § 4; § 5.4.
- **Quote:** "An unproductive mutant is either trivially equivalent to the original program or it is detectable, but adding a test for it would not improve the test suite [11]." "In fact, it is conceivable that these tests, if written and added, would even have a negative impact because their change-detector nature (specifically testing the current implementation rather than the specification) violates testing best practices and causes brittle tests and false alarms." (TSE § 1)
- **Kind:** industrial measurement.
- **Numbers:**
  - Developers "initially classified 85% of reported mutants as unproductive". Suppression rules raised productive mutants "from 15% to 89%" (TSE § 1).
  - The 2018 system covered 70,000+ diffs and tested 1.1 million mutants, surfacing 150,000. 75% of findings with feedback were judged useful (§ 5.4).
  - Examples of unproductive mutants are collection capacity (`new ArrayList(64)` → `16`), logging and network deadlines (TSE § 1; 2018 § 4–5.4).
- **Strength:** moderate. The data are industrial and large, but usefulness is developer-reported.
- **Contradicted by:** none found.

### F10 In sampled suites, assertion count and assertion coverage track mutant detection

In suites sampled from five Java projects, the number of assertions correlates very strongly with mutant detection even at fixed suite size. Assertion (checked) coverage is a more sensitive predictor than statement coverage.

- **Source:** Yucheng Zhang, Ali Mesbah, "Assertions Are Strongly Correlated with Test Suite Effectiveness", ESEC/FSE 2015, https://people.ece.ubc.ca/amesbah/resources/papers/fse15.pdf — Abstract; § 4 Findings 2, 5, 6, 7, 8; Tables 1, 5.
- **Quote:** "Finding 2: Our results suggest that, there is a very strong correlation between the effectiveness of a test suite and the number of assertions it contains, when the influence of test suite size is controlled for." (§ 4.1) "Finding 6: Our results indicate that, human-written test assertions are far more effective than automatically generated test assertions." (§ 4.3)
- **Kind:** observational study on open-source projects. The data are 5 Java projects, 6,700 sampled suites and about 24,000 assertions, with PIT mutants as the measure.
- **Numbers:**
  - At fixed size, Pearson 0.928–0.976 and Kendall 0.781–0.970, p < 2.2e−16 (Table 5).
  - For JFreeChart, about +4% assertion coverage gave about +12.4% mutation score.
  - Content type ranks string < number < boolean/object (Finding 7).
  - Method type ranks assert(Not)Null < assert(Not)Equals < assertTrue/False (Finding 8).
  - Randoop assertions are far less effective than human assertions.
- **Strength:** weak–moderate. The data are 5 projects, mutants only, and the pseudo-suite design is shown to inflate correlations (F11).
- **Contradicted by:** F11, where statement coverage beats assertion coverage and assertion count correlates weakly in original suites.

### F11 Sampled pseudo-suites inflate coverage correlations, and in real suites statement coverage beats assertion coverage

Correlations computed on suites sampled from one project's tests are inflated. On 123 projects' original suites, statement coverage correlates with mutation score more strongly than assertion coverage, and assertion count only weakly.

- **Source:** Jie M. Zhang, Lingming Zhang, Dan Hao, Meng Wang, Lu Zhang, "Do Pseudo Test Suites Lead to Inflated Correlation in Measuring Test Effectiveness?", author accepted manuscript at UCL Discovery (2019; the copy does not name its venue), https://discovery.ucl.ac.uk/id/eprint/10075196/7/Zhang_Do%20Pseudo%20Test%20Suites%20Lead%20to%20Inflated%20Correlation%20in%20Measuring%20Test%20Effectiveness_AAM.pdf — Abstract; § V; § VI Conclusions.
- **Quote:** "The results reveal that 1) the correlation (between coverage criteria and mutation score) derived from pseudo test suites is much higher than from original test suites (from 0.21 to 0.39 higher in Kendall τb value); 2) contrary to previously reported, statement coverage has a stronger correlation with mutation score than assertion coverage." (Abstract)
- **Kind:** observational study on open-source projects. The data are 123 Java projects with pseudo suites and original suites, using direct and partial correlation.
- **Numbers:**
  - Pseudo-suite inflation is +0.21 to +0.39 Kendall τb.
  - On original suites, assertion count gives Pearson 0.56 direct and 0.185 partial (§ V).
  - With original suites and partial correlation, test-suite size correlates 0.25 with fault-revealing ability.
- **Strength:** moderate. The study covers many projects but uses mutants only.
- **Contradicted by:** F10.

### F12 Oracle quality is invisible to coverage, and implicit checks such as exceptions detect much

Checked coverage, the statements that actually influence an oracle, drops faster than mutation score when assertions are removed. Statement coverage does not drop at all. About half of killed mutants are detected by implicit checks such as exceptions rather than by assertions.

- **Source:** David Schuler, Andreas Zeller, "Checked coverage: an indicator for oracle quality", Software Testing, Verification and Reliability 23:531–551, 2013, https://www.st.cs.uni-saarland.de/publications/files/schuler-stvr-2013.pdf — Summary; § 3 (oracle-decay experiment, Fig. 8, Table IV).
- **Quote:** "On average, when 75% of the tests are removed, the checked coverage score decreases by 36%, whereas the mutation score only decreases by 29%." (§ 3, the text means removed checks) "The test suites with all checks removed still detect 54% of the mutations that are detected by the original test suite; on average, 21% of the detected mutations are found by explicit checks." (§ 3)
- **Kind:** controlled experiment. The subjects were 7 open-source Java projects with assertions removed systematically.
- **Numbers:**
  - Removing 75% of checks lowered checked coverage by 36%, mutation score by 29% and statement coverage least.
  - Implicit checks detected 32–65% of mutations in the original suites, 45% on average.
- **Strength:** moderate. The design is controlled, but the oracle loss is artificial and the projects are few.
- **Contradicted by:** F11 on assertion-oriented coverage versus statement coverage as a predictor in original suites.

### F13 Covered methods often go unchecked, and much more often under system tests

Covered methods whose whole body can be removed without any test failing ("pseudo-tested") are common, and they are three times as frequent under system tests as under unit tests.

- **Source:** Rainer Niedermayr, Elmar Juergens, Stefan Wagner, "Will My Tests Tell Me If I Break This Code?", CSED'16 (workshop), arXiv 1611.07163, https://arxiv.org/pdf/1611.07163 — Abstract; § 5 RQ1–RQ3; Table 4.
- **Quote:** "The mean ratio was 11.41% for unit tests and 35.48% for system tests." (§ 5, RQ2) "Therefore, we conclude that the coverage metric is only a valid effectiveness indicator for unit tests." (Abstract)
- **Kind:** observational study on open-source projects. The sample is 14 Java projects of 7,000–500,000 LOC, using extreme mutation that removes method bodies.
- **Numbers:**
  - The pseudo-tested ratio is 6%–53% for most projects and under 2% for Apache Commons Lang.
  - The SD is 6.42% for unit tests and 20.60% for system tests.
- **Strength:** weak. It is a workshop paper with 14 projects.
- **Contradicted by:** none found. F14 replicates it.

### F14 Pseudo-tested methods recur in every project, are weakly tested, and developers judge few worth a test

Pseudo-tested methods occur in every project studied and are significantly less tested than other methods. Developers judge fewer than a third of them worth a new test.

- **Source:** Oscar Luis Vera-Pérez, Benjamin Danglot, Martin Monperrus, Benoit Baudry, "A Comprehensive Study of Pseudo-tested Methods", arXiv 1807.05030v2 (Empirical Software Engineering 2019 per the search listing), https://arxiv.org/pdf/1807.05030 — Abstract; § 1; § 4.1 (RQ1, Table 3); § 4.2 (RQ2).
- **Quote:** "In average the mutation score of required methods is 52% above that of pseudo-tested methods. With the Wilcoxon statistical test, this is a significant evidence of a difference with a p-value p < 0.01." (§ 4.2)
- **Kind:** observational study on open-source projects. It covers 21 Java projects and 28,808 methods under analysis, with a manual review of 101 methods with developers.
- **Numbers:**
  - The pseudo-tested rate ranges from 1% to 46% and is 9% overall, 2,540 methods.
  - The rate is below 7% in 14 projects.
  - The effect size is 1.5, large.
  - Developers considered 30 of 101 sampled methods worth extra testing.
- **Strength:** moderate. It replicates F13 on new subjects with new tools.
- **Contradicted by:** none found.

### F15 For LLM-generated tests, suite size barely predicts mutant detection, and tests from buggy code encode the bug

For LLM-generated tests, suite size barely predicts mutant detection. When the code under test is already buggy, coverage no longer indicates whether the tests detect the bug, because the model asserts the buggy behaviour.

- **Source:** Junda Zhao, Shurui Zhou, Eldan Cohen, "Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate with Their Effectiveness? (Replicability Study)", Proc. ACM Softw. Eng. 3, ISSTA, Article ISSTA002, 2026, https://arxiv.org/pdf/2607.22880 — Abstract; § 4.4–4.5 (RQ1); § 5.4–5.5 (RQ2); § 6.3 (RQ3).
- **Quote:** "A major reason is that LLMs can be misled by the buggy implementation and generate tests that assert the erroneous behavior of the buggy code rather than the intended behavior." (§ 5.4) "(1) Test suite size vs. mutation score. For LLM-generated tests, suite size is only weakly correlated with both raw and normalized mutation score, suggesting that generating more tests does not necessarily improve mutant-killing capability." (§ 4.5)
- **Kind:** observational study on open-source projects. The study had 11 LLMs generate 101,123 tests for 318 focal methods from Defects4J v3.0, in bug-free and buggy settings.
- **Numbers:**
  - Size versus mutation score is weak to negligible in the combined, intra-model and inter-model views.
  - From bug-free code, coverage versus real-bug detection is moderate to strong between models.
  - From buggy code it is "uniformly weak across all three views" (§ 5.5).
  - Mutation score versus bug detection is at most moderate in the combined view and weak within a model (§ 6.3).
- **Strength:** moderate. The study is large and recent, but it covers one benchmark and unit-level generation for single methods.
- **Contradicted by:** F1 and F7, where size dominates for human-written suites.

### F16 Reduction by mutants keeps fault detection, and reduction by coverage loses it

Reducing a fault-detecting test set to a coverage-adequate subset loses substantial real-fault detection. Reducing it to a mutation-adequate subset mostly keeps it.

- **Source:** Chen et al., ASE 2020 (as in F3), https://www.cs.ubc.ca/~rtholmes/papers/ase_2020_chen.pdf — § 6.4, Fig. 7.
- **Quote:** "The black dots indicate medians, showing that most test sets reduced based on mutants maintain their fault-detection capability, whereas test sets reduced based on coverage see a substantial loss of fault-detection capability." (§ 6.4)
- **Kind:** observational study on open-source projects (simulated reduction over 231 Defects4J faults).
- **Numbers:** These are medians in Fig. 7; the text gives no point estimates.
- **Strength:** moderate.
- **Contradicted by:** Wong et al. 1995/1998, which reports little loss under coverage-preserving minimisation. I did not open that paper (see Not opened). F17 partly qualifies this finding, because mutant-based reduction also loses real failures.

### F17 Reduced suites miss real CI failures, and traditional metrics do not predict how many

On real CI history, test suites reduced by coverage or by mutants fail to reveal a sizeable share of later real failed builds. The traditional reduction metrics do not predict that loss.

- **Source:** August Shi, Alex Gyori, Suleman Mahmood, Peiyuan Zhao, Darko Marinov, "Evaluating Test-Suite Reduction in Real Software Evolution", ISSTA 2018, https://mir.cs.illinois.edu/awshi2/publications/ISSTA2018.pdf — Abstract; § 4.6; § 5.1, Table 3.
- **Quote:** "We find that FBDL can be up to 52.2%, which is higher than suggested by traditional TSR metrics. Moreover, traditional TSR metrics are not good predictors of FBDL, making it difficult for developers to decide whether to use reduced test suites." (Abstract)
- **Kind:** observational study on open-source projects. The data are 32 Java/Maven GitHub projects and 1,478 failed builds out of 27,461 on Travis.
- **Numbers:**
  - Coverage-based reduction kept 51.9% of tests on average and mutant-based reduction kept 61.1% (§ 4.6): "almost half of the tests are redundant with respect to those criteria".
  - Under the most favourable failure-to-fault mapping, FBDL_S is 21.3–26.1% for coverage-based and 10.5–13.1% for mutant-based reduction.
  - Under the least favourable mapping it reaches 52.2% (Table 3).
  - The mutant-detection loss of coverage-reduced suites was only 2.7%.
- **Strength:** strong–moderate. The failures are real across many projects, but the projects are Java only.
- **Contradicted by:** none found. It qualifies F16.

### F18 At Google, very few affected tests ever fail, and far-away tests hardly ever break

At Google, very few affected test targets ever fail. Those that break are close to the changed code in the dependency graph.

- **Source:** Atif Memon, Zebao Gao, Bao Nguyen, Sanjeev Dhanda, Eric Nickell, Rob Siemborski, John Micco, "Taming Google-Scale Continuous Testing", ICSE-SEIP 2017, https://huang.isis.vanderbilt.edu/cs8395/paper/google-testing-icse-seip-17.pdf — § I (findings list); § III, Table II; § IV (MinDist).
- **Quote:** "looking at the overall test history of 5.5 Million affected tests in a given time period, only 63K ever failed; the rest never failed even once." "modeling our codebase as a code dependency graph, we found that test targets that are more than a distance of 10 (in terms of number of dependency edges) from the changed code hardly ever break." (§ I)
- **Kind:** industrial measurement (Google TAP, one month, Feb–Mar 2016).
- **Numbers:**
  - 5,562,881 affected targets, of which 91.3% passed at least once and never failed.
  - 2.07% both passed and failed; after removing flakes, 1.23% found a breakage or fix.
  - Pass-to-fail ratio per change is 99:1.
  - Frequently modified files and changes by more than 3 developers break more often.
- **Strength:** strong. The data are industrial and very large, but from one company and one month.
- **Contradicted by:** none found.

### F19 At Meta, almost every selected test passes, and a learned third of them catches nearly all faulty changes

At Meta, almost every test selected by build dependencies passes. A learned selection of under a third of those tests still reports over 99.9% of faulty changes.

- **Source:** Mateusz Machalica, Alex Samylkin, Meredith Porth, Satish Chandra, "Predictive Test Selection", arXiv 1810.05286v2 (2019), https://arxiv.org/pdf/1810.05286 — Abstract; § I key results; § III.
- **Quote:** "Since almost 99.9% of test targets selected by build-dependency-based selection strategy pass, selecting fewer passing tests could greatly reduce the resources consumed by testing." (§ III)
- **Kind:** industrial measurement (Facebook mobile monorepo).
- **Numbers:**
  - Over 95% of individual test failures and over 99.9% of faulty changes are caught.
  - Fewer than a third of dependency-selected tests are run, halving infrastructure cost.
- **Strength:** moderate. The data are industrial but from one company, and the paper evaluates the selector rather than test properties.
- **Contradicted by:** none found.

### F20 At Microsoft, skipping about half of test executions only delayed a small share of defects

At Microsoft, a cost model skipped 35–50% of test executions on three products and let 0.2–13.4% of defects escape at least one stage. Those defects were caught later, not lost. System and compliance tests "rarely find a defect".

- **Source:** Kim Herzig, Michaela Greiler, Jacek Czerwonka, Brendan Murphy, "The Art of Testing Less without Sacrificing Quality", ICSE 2015, https://www.microsoft.com/en-us/research/wp-content/uploads/2015/05/The-Art-of-Testing-Less-without-Sacrificing-Quality.pdf — Abstract; § I; Tables III–IV.
- **Quote:** "By nature, system and compliance tests are complex and time-consuming although they rarely find a defect." (§ I)
- **Kind:** industrial measurement. It replays historic data for Windows, Office and Dynamics, covering 26+ months and 37+ million test executions.
- **Numbers:**
  - Executions skipped: Windows 40.58%, Office 34.9%, Dynamics 50.36%.
  - Escaped defects: 0.20%, 8.7% and 13.40%.
  - 71% of escaped Windows defects were caught at the next branch (Table IV).
- **Strength:** moderate. It is a simulation on real history, and it assumes skipped tests run before release.
- **Contradicted by:** none found.

### F21 In open-source CI, many failures are flaky or caused by the tests themselves

In open-source CI, 18% of suite runs fail and 13% of those failures are flaky. A quarter of the rest come from broken or obsolete tests rather than bugs, and in failing builds only 0.38% of test executions fail.

- **Source:** Adriaan Labuschagne, Laura Inozemtseva, Reid Holmes, "Measuring the Cost of Regression Testing in Practice: A Study of Java Projects using Continuous Integration", ESEC/FSE 2017, https://www.cs.ubc.ca/~rtholmes/papers/fse_2017_labuschange.pdf — Abstract.
- **Quote:** "We found that 18% of test suite executions fail and that 13% of these failures are flaky. Of the non-flaky failures, only 74% were caused by a bug in the system under test; the remaining 26% were due to incorrect or obsolete tests." (Abstract)
- **Kind:** observational study on open-source projects (61 Travis CI Java projects).
- **Numbers:**
  - 64% of failed builds had more than one failed test.
  - "over 99% of the test case executions could have been eliminated with a perfect oracle" (Abstract).
- **Strength:** moderate.
- **Contradicted by:** none found.

### F22 At Google, flakiness grows with test size, and size predicts it better than the tool

At Google, the probability that a test is flaky rises continuously with its size, measured by binary size and RAM. Size explains more of the flakiness of WebDriver and emulator tests than the tool does.

- **Source:** Jeff Listfield, "Where do our flaky tests come from?", Google Testing Blog, 17 April 2017, https://testing.googleblog.com/2017/04/where-do-our-flaky-tests-come-from.html — sections "Test size - Large tests are more likely to be flaky", "Certain tools correlate with a higher rate of flaky tests", "Size is more predictive than tool", "Conclusions".
- **Quote:** "Over the course of a week, 0.5% of our small tests were flaky, 1.6% of our medium tests were flaky, and 14% of our large tests were flaky [1]." "Tests written with certain tools exhibit a higher rate of flakiness. But much of that can be explained by the generally larger size of these tests." (sections on test size and Conclusions)
- **Kind:** industrial measurement (practitioner blog, no peer review).
- **Numbers:**
  - About 4.2 million CI tests, of which about 63,000 flaked in a week (under 2%).
  - Linear fit of flaky share per bucket: r² 0.82 for binary size and 0.76 for RAM, rising to 0.94 for the smallest 96% of tests.
  - Share of tests that flake: Java WebDriver 10.45%, Python WebDriver 18.72%, an internal integration tool 14.94%, Android emulator 25.46%, all tests 1.65%.
  - Java WebDriver makes up 20.3% of all flaky tests.
  - The author closes: "We need to be more careful before we decide to write large tests."
- **Strength:** moderate. The data are very large, but the method is described briefly and the fit is on bucketed data.
- **Contradicted by:** none found.

### F23 At Google, flaky results dominate pass-to-fail transitions

At Google, about 1.5% of all test runs are flaky, yet flaky tests account for 84% of the observed pass-to-fail transitions in post-submit testing.

- **Source:** John Micco, "Flaky Tests at Google and How We Mitigate Them", Google Testing Blog, May 2016, https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html — body text.
- **Quote:** "What we find in practice is that about 84% of the transitions we observe from pass to fail involve a flaky test!" "Almost 16% of our tests have some level of flakiness associated with them!"
- **Kind:** industrial measurement (practitioner blog, method not described).
- **Numbers:** 1.5% of test runs are flaky. About 16% of tests have some flakiness. The post estimates about 15 flaky failures per release run for a project of about 1,000 tests.
- **Strength:** weak–moderate. The figures are first-hand but the method is undocumented.
- **Contradicted by:** none found.

### F24 Flaky tests come mainly from async waits, concurrency and test order, and are flaky from the start

The leading root causes of flaky tests are async waits, concurrency and test-order dependency. Most flaky tests were flaky from the commit that added them.

- **Source:** Qingzhou Luo, Farah Hariri, Lamyaa Eloussi, Darko Marinov, "An Empirical Analysis of Flaky Tests", FSE 2014, https://mir.cs.illinois.edu/marinov/publications/LuoETAL14FlakyTestsAnalysis.pdf — findings table (F.1–F.10); § 3 root-cause counts. The prior note held this from memory and unfetched; it was opened here.
- **Quote:** "F.2 Most flaky tests (78%) are flaky the first time they are written." "F.8 Many Async Wait flaky tests (54%) are fixed using waitFor, which often completely removes the flakiness rather than just reducing its chance." (findings table)
- **Kind:** observational study on open-source projects (201 commits that fix flaky tests, from 51 Apache-hosted projects).
- **Numbers:**
  - Of 161 commits with a classified cause, 45% were Async Wait, 20% Concurrency and 12% Test Order Dependency.
  - 96% of flaky tests are independent of the platform.
  - 74% of test-order fixes clean shared state.
  - The paper cites a personal communication on Google TAP: 73,000 of 1.6 million daily failures (4.56%) were flaky.
- **Strength:** moderate. The data are older and limited to Apache projects.
- **Contradicted by:** none found.

### F25 Async wait is also the largest cause of flaky UI tests, especially on the web

In web and Android UI tests, async wait is again the largest root cause of flakiness, and it is more common on the web.

- **Source:** Alan Romano, Zihe Song, Sampath Grandhi, Wei Yang, Weihang Wang, "An Empirical Analysis of UI-based Flaky Tests", arXiv 2103.02669 (2021; the copy does not name its venue), https://arxiv.org/pdf/2103.02669 — Abstract; Table I (Summary of Findings).
- **Quote:** "Of the observed flaky tests collected, 105 tests of the 235 (45.1%) dataset are caused by an Async Wait issue." "Async Wait issues are more prevalent in web projects rather than mobile projects (W 52.0 % vs M 32.5%)." (Table I)
- **Kind:** observational study on open-source projects (235 flaky UI tests from 62 web and Android projects).
- **Numbers:**
  - Besides removing the test, the commonest fixes are refactoring logic (46.0%) and fixing delays (39.3%).
  - Delay fixes are more common on the web: 32.2% against 17.9% on mobile.
- **Strength:** moderate.
- **Contradicted by:** none found.

### F26 Unit and integration tests detect the same kinds of defects

Unit and integration tests show no significant difference in which kinds of defect, measured as mutant classes, they detect. Hard-to-kill mutants are on average killed more effectively by unit tests.

- **Source:** Fabian Trautsch, Steffen Herbold, Jens Grabowski, "Are Unit and Integration Test Definitions Still Valid for Modern Java Projects? An Empirical Study on Open-Source Projects", preprint submitted to the Journal of Systems and Software (2019), https://www.swe.informatik.uni-goettingen.de/sites/default/files/publications/main2_0.pdf — Abstract; § 4 Discussion.
- **Quote:** "Overall, we could not find any significant differences in the effectiveness between unit and integration tests for any of the data sets that we tested." "Moreover, our results highlight that mutants that are hard to kill are (on average) more effectively killed by unit tests, as the results with the DISJ data set depict." (§ 4)
- **Kind:** observational study on open-source projects. The data are 17 Java projects and 38,782 tests classified by the IEEE definition, with mutants grouped into 5 defect types.
- **Numbers:**
  - No defect type differed significantly in detection between unit and integration tests.
  - "nearly all projects have more integration than unit tests".
  - Some defects were detected only by one level.
- **Strength:** moderate. It uses mutants only. Its "integration test" means a test covering more than one unit, not a browser end-to-end test.
- **Contradicted by:** none found. F13 complements it: system tests leave more covered methods unchecked.

## Candidate rules

1. **Kill a mutant on every changed line.** Every changed line of production logic has a test that fails when the line is mutated. The check is mutation analysis restricted to the diff, using statement deletion and conditional and relational operator replacement. Each surviving mutant on a changed, non-arid line is either killed by a new or edited test or named in the change as deliberately untested. (F5, F6, F7, F8)
2. **Add a test only when it kills a mutant the suite leaves alive.** A new test is added only when it kills a mutant on the changed code that the suite without it leaves alive, or when it reproduces a reported failure. A test that only raises coverage, or only kills mutants other tests already kill, adds cost without detection. This criterion governs additions; removing existing tests by it alone still lost 10–13% of real failed builds. (F3, F8, F16, F17)
3. **Do not test unproductive mutants.** No test is written to kill an unproductive mutant, meaning a value or call the specification leaves open, such as an initial capacity, a log text, or a timeout or retry constant. Such a test detects no fault and fails on harmless changes. (F9)
4. **Take expected values from the specification.** Every expected value in a new assertion comes from the specification, the issue or the caller's contract, never from the output of the code under change. A test whose expected value was obtained by running that code shows that the code is consistent with itself, not that it is correct. (F15, F10)
5. **Report pseudo-tested methods as untested.** A changed method counts as untested when the tests cover it but its body can be replaced by an empty or default return without any test failing, whatever its line coverage. (F12, F13, F14, F1)
6. **Use coverage as a pointer, not a target.** Coverage of the changed lines points to code no test executes. It is never a pass threshold or a goal for generating tests. (F1, F3, F4, F15)
7. **Measure cost as run time and flakiness, not test count.** The cost of the tests a change adds is reported as their measured run time and their flakiness under repeated runs, not as their number. A review rejects a test on that measured cost or under rule 2, never on a count limit. (F3, F15, F11)
8. **Test at the smallest level that can observe the behaviour.** A browser, emulator or multi-process test is added only for a fault that smaller tests cannot exercise. The test is admitted once a mutant or reproduced failure shows that the smaller tests miss that fault. Flakiness grows with test size, while unit and integration tests detect the same defect types. (F13, F22, F25, F26)
9. **Repeat new tests before accepting them.** A new test runs repeatedly, including in shuffled order, before it is accepted. A test that passes and fails on unchanged code is fixed or quarantined before it can gate a merge. Most flaky tests are flaky when written, and flaky results make up most pass-to-fail transitions. (F21, F23, F24)
10. **Wait on conditions, not time.** An asynchronous test, including every UI test, waits for the condition it asserts rather than for elapsed time, because async wait is the largest flaky-test root cause in both unit and UI suites. (F24, F25)
11. **Gate each change on nearby, historically failing tests.** The per-change run takes tests close to the changed code in the dependency graph and tests with a history of failing. Tests more than about 10 dependency edges away, and tests that have never failed, move to a later and less frequent stage. Delaying them delayed a small share of defects rather than losing them. (F18, F19, F20)
12. **Do not prune by coverage alone.** An existing test is removed as redundant only when no mutant it kills is left alive without it, never because its coverage is duplicated. The removal names the expected loss, since coverage-based reduction lost the most real-fault detection. (F16, F17)

## Not opened

- Pavneet Singh Kochhar, Ferdian Thung, David Lo, "Code Coverage and Test Suite Effectiveness: Empirical Study with Real Bugs in Large Systems", SANER 2015. The Singapore Management University InK repository (`ink.library.smu.edu.sg`, article 3974) answered with an Incapsula bot-protection page, and WebFetch returned empty content.
- Gregg Rothermel, Mary Jean Harrold, Jeffery Ostrin, Christie Hong, "An Empirical Study of the Effects of Minimization on the Fault Detection Capabilities of Test Suites", ICSM 1998, and Rothermel, Harrold, von Ronne, Hong, "Empirical Studies of Test-Suite Reduction", STVR 12(4), 2002. No free full text was found, and the Wiley page is paywalled.
- W. Eric Wong, Joseph R. Horgan, Saul London, Aditya P. Mathur, "Effect of Test Set Minimization on Fault Detection Effectiveness", ICSE 1995 and SPE 1998. The ACM PDF (`dl.acm.org/doi/pdf/10.1145/225014.225018`) returned HTTP 403.
- Akbar Siami Namin, James H. Andrews, "The Influence of Size and Coverage on Test Suite Effectiveness", ISSTA 2009. I found no open PDF link and did not open the paper.
- Zeyu Lu et al., "Understanding the Potentially Confounding Effect of Test Suite Size in Test Effectiveness Evaluation", ACM TOSEM 2025/2026 (DOI 10.1145/3748504). The full text at ACM returned HTTP 403, and no preprint was found. A search summary says that it finds the size confounding real on Defects4J and that mutation score predicts best after size is removed; this is unverified and not used above.
