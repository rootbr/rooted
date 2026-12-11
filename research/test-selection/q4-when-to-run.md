## Answer

During development the agent should run the tests its edit can affect, run the whole suite once before it reports or commits, and never repeat an unchanged green run (F3, F9, F13, F26).
Selection is close to safe when the tool sees every dependency: class-level selection on Java projects ran about 20–35% of the tests on average (F1, F2), and in 935 replayed CI jobs 38 of the 39 failures it skipped were flaky (F3).
Selection becomes unsafe where a dependency is invisible to the tool — data files, configuration, reflection, network services, dynamic imports — and tools then fall back to the full suite or document the gap (F4, F15, F20, F21).
Picking tests by judgement is the least safe form: developers who chose tests by hand missed an affected test in 74% of 450 sessions (F6).
Industry runs a fast selected subset early and everything later: Meta's selection accepts missing under 5% of failing tests because a later stabilization stage runs everything, and Google runs all affected tests after submission (F9, F12, F13, F15, F16).
Selection saves time only on slow suites; on some suites of a few seconds both Ekstazi and static selection took longer than running everything (F1, F2).
Repeating a passing run checks stability poorly: the median flaky test fails in under 0.5% of runs (F28), ten reruns find at most a third of non-order-dependent flaky tests (F26), and in flaky suites up to half of full runs show a spurious failure (F25).
Reruns pay off after a failure, where one to five reruns of the failing test usually settle flakiness and a fresh process matters more than the count (F27, F29, F30).
Deliberate repetition belongs on tests the change adds or modifies, where 75–85% of flaky tests originate (F31).
Build tools already skip passing tests whose inputs are unchanged, and a comment-only edit needs no test run unless a test reads that text, as doctests do (F22, F23).

## Findings

### F1. Dynamic file-level selection halves testing time only for suites longer than about a minute

**Claim:** Ekstazi, which selects tests whose recorded file dependencies changed, cut end-to-end testing time by about a third on average and by about half for longer suites, and slowed down short suites.

**Source:** Milos Gligoric, Lamyaa Eloussi, Darko Marinov, "Practical Regression Test Selection with Dynamic File Dependencies", ISSTA 2015, https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf — abstract; §4.3 and Figure 4.

**Quote:** "The results show that Ekstazi reduced the end-to-end testing time 32% on average, and 54% for longer-running test suites, compared to executing all tests." … "In sum, Ekstazi appears useful for projects whose test suites take over a minute: Ekstazi on average roughly halves their testing time."

**Kind:** controlled experiment (replay of project histories).

**Numbers:** 615 revisions of 32 open-source Java projects (about 5M LOC). Per project, 5%–38% of test entities selected on average; end-to-end time 9%–138% of retest-all, 68% on average, 46% for long-running suites. Cucumber: 12% of entities selected, yet 99% of retest-all time. All slowdowns occurred in projects with short-running suites. Safety was argued, not measured against faults: "While we provide no formal proof that Ekstazi is safe, its safety follows directly from the proven safety for RTS based on class dependencies [52] and partial builds based on file dependencies [17]."

**Strength:** moderate — real revisions and end-to-end timing, but Java/JUnit only and safety unmeasured.

**Contradicted by:** Machalica et al. (F9) state that "all dynamic methods must be treated as approximate, in a sense that they may ignore tests that would detect regression in a particular change"; RTSCheck (F4) found a test's reads of `.txt` files that no tool, Ekstazi included, captured.

### F2. Static class-level selection matches dynamic selection; method-level static selection does not

**Claim:** Selecting tests through a compile-time class dependency graph was about as fast as Ekstazi and rarely missed a test Ekstazi selected, while method-level static analysis missed more and ran slower than retest-all.

**Source:** Owolabi Legunsen, Farah Hariri, August Shi, Yafeng Lu, Lingming Zhang, Darko Marinov, "An Extensive Study of Static Regression Test Selection in Modern Software Evolution", FSE 2016, https://www.cs.cornell.edu/~legunsen/pubs/LegunsenETAL16StaticRTSStudy.pdf — abstract; §4.2.1–4.2.3, Tables 2–3. Owolabi Legunsen, August Shi, Darko Marinov, "STARTS: STAtic Regression Test Selection", ASE 2017 tool demo, https://www.cs.cornell.edu/~legunsen/pubs/LegunsenETAL17STARTS.pdf — abstract, §I.

**Quote:** "The experimental results on 985 revisions of 22 open-source projects show that the class-level static RTS technique is comparable to Ekstazi, with similar performance benefits, but at the risk of being unsafe sometimes. In contrast, the method-level static RTS technique performs rather poorly."

**Kind:** controlled experiment.

**Numbers:** Tests selected on average: Ekstazi 20.6%, class-level static 29.4%, method-level static 43.8%. End-to-end time of class-level static and Ekstazi: 62.5%–68.2% of retest-all. Safety violations, measured as tests Ekstazi selected that the static technique missed (not as real faults): class-level in 0.2% of revisions (2 of 22 projects), method-level in 10.6% (14 projects); violations came from reflection and library exclusion. Projects where selection was slower than retest-all (2 for class-level static, 5 for Ekstazi) mostly had suites under 5 s. STARTS demo: 35.2% of tests selected and 81.0% of retest-all time on average; for 11 projects whose tests run over a minute, 40.5% selected and 68.2% of the time.

**Strength:** moderate — large revision count, but "safety" is agreement with Ekstazi rather than detection of real regressions.

**Contradicted by:** none found on the numbers; F3 measures smaller time savings inside cloud CI.

### F3. In replayed CI builds, the failures selection skipped were flaky

**Claim:** Module-, class- and hybrid-level selection in Travis CI saved less time than local studies reported, and almost every retest-all failure it skipped was a flaky failure.

**Source:** August Shi, Peiyuan Zhao, Darko Marinov, "Understanding and Improving Regression Test Selection in Continuous Integration", ISSRE 2019, https://mir.cs.illinois.edu/~marinov/publications/ShiETAL19RTSinCI.pdf — abstract; §I contributions.

**Quote:** "We find that almost all the test failures (38 out of 39) from RetestAll that any RTS technique missed are undesirable, flaky test failures." … "We find that the RTS techniques do not miss any failed test in these 19 jobs, even though class-level RTS could miss to select affected tests due to non-source code changes."

**Kind:** controlled experiment (replay of CI jobs) with observational failure analysis.

**Numbers:** 22 multi-module Maven projects, 935 replayed build jobs. Total build time relative to retest-all: module-level 79.7%, Ekstazi 76.0%, hybrid 77.4%; Ekstazi selected 30.6% of tests; earlier local studies reported 60%–70%. 39 retest-all failures missed, 38 of them flaky. 19 failing pull-request jobs confirmed non-flaky by reruns, from 5 projects: 0 failures missed.

**Strength:** moderate for time savings; weak-to-moderate for safety, since the genuine-failure sample is 19 jobs.

**Contradicted by:** none found.

### F4. Selection tools have safety bugs and miss non-code dependencies

**Claim:** A checker fed evolving programs to three Java selection tools and found 27 bugs, including safety violations, and a dependency on `.txt` files that none of the tools captured.

**Source:** Chenguang Zhu, Owolabi Legunsen, August Shi, Milos Gligoric, "A Framework for Checking Regression Test Selection Tools", ICSE 2019, https://www.cs.cornell.edu/~legunsen/pubs/ZhuETAL19RTSCheck.pdf — abstract; Table VII; §V-C "RQ1: Safety Violations".

**Quote:** "RTSCheck discovered 27 bugs in these three tools." … "Several tests were accessing .txt files on disk, which is not captured by any RTS tool used in our study."

**Kind:** controlled experiment (tool checking on generated, bug-database and historical revisions).

**Numbers:** Tools: Clover, Ekstazi, STARTS. 27 bugs; 9 safety bugs, among them "All-1: Does not detect changes to non-Java files", which tool developers classified as a known limitation of the technique.

**Strength:** moderate — shows that the failure modes exist, not how often they occur in practice.

**Contradicted by:** the Ekstazi paper (F1) states that "Ekstazi also tracks files (including directories)".

### F5. Python selection is harder; a coarse file-level selector was safe on three quarters of commits (abstract only)

**Claim:** On a new Python benchmark with ground truth, a name-based fine-grained selector selected all affected tests for 99.6% of commits, while a coarse file-level baseline did so for 76.6%.

**Source:** You Wang, Michael Pradel, Zhongxin Liu, "Names Are All You Need: Effective and Safe Regression Test Selection for Python", arXiv 2605.25356 (accepted at ISSTA 2026 per arXiv), https://arxiv.org/abs/2605.25356 — abstract only.

**Quote:** "In terms of safety, NameRTS selects all affected tests for 99.6% of commits, with only rare misses in exceptional cases. In contrast, BabelRTS is safe for 76.6% of commits."

**Kind:** controlled experiment.

**Numbers:** NameRTS skips 69.90% of test files on average and reduces end-to-end testing time by 45.59%. The abstract names dynamic typing as the obstacle to call-graph selection and eager imports as the cause of over-conservative file-level selection. I read the abstract only, so benchmark size is unknown to me.

**Strength:** weak — abstract only, new benchmark by the authors.

**Contradicted by:** none found.

### F6. Hand-picked test selection is both unsafe and wasteful

**Claim:** Developers who chose tests manually in the IDE missed at least one affected test in most sessions and also ran more tests than needed in most sessions.

**Source:** Milos Gligoric, Stas Negara, Owolabi Legunsen, Darko Marinov, "An Empirical Evaluation and Comparison of Manual and Automated Test Selection", ASE 2014, https://users.ece.utexas.edu/~gligoric/papers/GligoricETAL14ManualRTS.pdf — abstract; §3 "Safety and precision"; §7.

**Quote:** "Manual selection chose more tests than automated selection 73% of the time (potentially wasting time) and chose fewer tests 27% of the time (potentially missing bugs)." … "In 74% of the test sessions, the developer missed to select at least one of the tests selected by FaultTracer."

**Kind:** observational study with comparison against a research tool.

**Numbers:** 14 developers, 17 projects, three months of IDE logs; 62% of test sessions executed a single test. The comparison covers 450 sessions of one project, with FaultTracer as the oracle. The abstract's 27% counts sessions with fewer tests; the body's 74% counts sessions missing at least one affected test. The same paper tested the Visual Studio 2010 Test Impact Analysis and found "the tool is unsafe: any change not related to a method body is ignored (e.g., field values, annotations, etc.)".

**Strength:** weak-to-moderate — small developer sample, one project for the comparison.

**Contradicted by:** none found; F7 confirms how common manual selection is.

### F7. In the IDE, developers run one test at a time, and runs finish within seconds

**Claim:** Developers in the IDE mostly run a single test, usually to investigate a failure, while the full suite runs in the build.

**Source:** Moritz Beller, Georgios Gousios, Annibale Panichella, Sebastian Proksch, Sven Amann, Andy Zaidman, "Developer Testing in the IDE: Patterns, Beliefs, and Behavior", IEEE TSE 45(3), 2019, preprint https://gousios.org/pub/developer-testing-in-IDE.pdf — §5.2 RQ2.1–RQ2.3; §5.3 RQ3.5; §6.2.

**Quote:** "Instead, they practice test selection, and run only a small subset of their tests, mostly less than 1% of all available tests. This observed manual behavior differs strongly from an automated test execution as part of the build, which typically executes all tests."

**Kind:** observational study.

**Numbers:** 2,443 engineers over 2.5 years in four IDEs. Half of test executions finish within 0.42–1.8 s (10.9 s in Visual Studio); over 75% within 2.2–4.0 s (163 s in Visual Studio); 8.4% exceed one minute. 86% of executions contain one test case. 94.6% of selections pick one test out of the previous run. Mean per-project flakiness 12.2%; developers re-executed tests 10 s after a failure in 15% of cases.

**Strength:** strong as a description of behaviour; it does not measure whether that behaviour missed faults.

**Contradicted by:** none found.

### F8. Surveys find no generally superior selection technique and little industrial validation

**Claim:** Systematic reviews of selection research find that results depend on context and that few techniques were evaluated on industrial systems or adopted.

**Source:** Emelie Engström, Per Runeson, Mats Skoglund, "A Systematic Review on Regression Test Selection Techniques", Information and Software Technology 52(1), 2010, author copy https://fileadmin.cs.lth.se/cs/Personal/Emelie_Engstrom/Papers/IST_syst_review_regr_test.pdf — abstract. Renan Greca, Breno Miranda, Antonia Bertolino, "State of Practical Applicability of Regression Testing Research: A Live Systematic Literature Review", ACM Computing Surveys 2023, postprint https://openportal.isti.cnr.it/data/2023/484116/2023_484116.postprint.pdf — abstract; §1.

**Quote:** "No technique was found clearly superior since the results depend on many varying factors." … "While widely motivated by industrial relevance and applicability, not many approaches are evaluated in industrial or large-scale open-source systems, and even fewer approaches have been adopted in practice."

**Kind:** survey (systematic literature reviews).

**Numbers:** Engström: 27 papers, 36 empirical studies (21 experiments, 15 case studies), 28 techniques. Greca: 79 primary studies 2016–2022, follow-up survey of authors and 23 practitioners; Greca relays bin Ali et al., which kept 38 of 1,068 regression-testing papers as industrially relevant (I did not open bin Ali et al.).

**Strength:** moderate — systematic method; Engström predates Ekstazi and the industrial reports.

**Contradicted by:** none found.

### F9. Meta's predictive selection keeps over 95% of failing tests with under a third of the tests

**Claim:** A classifier trained on historical outcomes selects tests per change at Meta, halving infrastructure cost while missing under 5% of failing tests and under 0.1% of faulty changes, because a later stage runs everything.

**Source:** Mateusz Machalica, Alex Samylkin, Meredith Porth, Satish Chandra, "Predictive Test Selection", ICSE-SEIP 2019, arXiv v2 https://arxiv.org/abs/1810.05286 — abstract; §II-B (testing stages); §IV-D.

**Quote:** "Deployed in production, the strategy reduces the total infrastructure cost of testing code changes by a factor of two, while guaranteeing that over 95% of individual test failures and over 99.9% of faulty changes are still reported back to developers." … "Note that any faulty change that makes it into the master branch will be detected in the stabilization stage."

**Kind:** industrial measurement.

**Numbers:** Selection rate below 0.33 of the build-dependency selection; total test executions down by a factor of three. Average number of dependent test targets per change "≫ 1000"; "almost 99.9%" of dependency-selected targets pass. Trained on changes from the past three months. Stages: pre-submit (developers run "a few hand-picked tests"), diff-time (results ideally within ten minutes), land-time, stabilization.

**Strength:** strong for a monorepo CI with a full later stage; the model and data are proprietary.

**Contradicted by:** none found.

### F10. Running more tests than the change needs raises the share of flaky failures

**Claim:** Tests unrelated to a change can only fail flakily, so running them adds false alarms, and selection removes many of them.

**Source:** Machalica et al. 2019 (F9), §V; Shi, Zhao, Marinov 2019 (F3), abstract.

**Quote:** "We thus can expect the fraction of failures identified as flaky to increase significantly if all tests are run on each code change, and shrink accordingly if a more sophisticated test selection strategy is employed." (Machalica) … "As such, RTS techniques provide additional value in helping developers avoid wasting time debugging failures not related to the recent code changes." (Shi)

**Kind:** industrial measurement; controlled experiment.

**Numbers:** In Meta's de-flaked learning runs (failed targets retried up to ten times), flaked tests were about four times as many as failed tests. Shi: 38 of 39 skipped failures were flaky.

**Strength:** moderate.

**Contradicted by:** none found.

### F11. At Google, about 1% of test executions find a breakage, and distant tests hardly ever break

**Claim:** In TAP data, nearly all affected tests pass, and tests more than ten dependency edges from the change hardly ever break.

**Source:** Atif Memon, Zebao Gao, Bao Nguyen, Sanjeev Dhanda, Eric Nickell, Rob Siemborski, John Micco, "Taming Google-Scale Continuous Testing", ICSE-SEIP 2017, copy at https://huang.isis.vanderbilt.edu/cs8395/paper/google-testing-icse-seip-17.pdf — §I findings list; Table II; §IV-A.

**Quote:** "of all test executions we examined, only a tiny fraction (1.23%) actually found a test breakage (or a code fix) being introduced by a developer." … "modeling our codebase as a code dependency graph, we found that test targets that are more than a distance of 10 (in terms of number of dependency edges) from the changed code hardly ever break."

**Kind:** industrial measurement (observational).

**Numbers:** 5.5M affected test targets in the studied period, of which 63K ever failed; pass-to-fail ratio per change 99:1. Of 115,160 targets that both passed and failed, 46,694 were flakes. TAP daily: 800K builds and 150M test runs; milestones of up to 4.2M tests; observed delays up to 9 hours.

**Strength:** moderate — very large n, post-submit data, no measurement of selection safety.

**Contradicted by:** none found.

### F12. Google pre-submit selection by failure history detects most failing suites with a third of the suites

**Claim:** Selecting pre-submit suites that failed recently, were not run recently or are new detected 70–80% of failing suites while selecting at most a third, and deferred the rest to post-submit.

**Source:** Sebastian Elbaum, Gregg Rothermel, John Penix, "Techniques for Improving Regression Testing in Continuous Integration Development Environments", FSE 2014, copy at https://cs.uwaterloo.ca/~m2nagapp/courses/CS846/1171/papers/elbaum_fse14.pdf — §5 RQ1 results; "Summary and Implications".

**Quote:** "The gains, as measured by the detection of failing test suites, reach between 70% and 80% when Wf = 96. The other 20% to 30% of failing test suites were not selected for execution by our algorithm as they were executed recently but did not have a recent failure history."

**Kind:** controlled experiment (simulation on an industrial dataset).

**Numbers:** Over 3.5M test-suite executions over 30 days. Up to 33% of suites selected; random selection of equal size detected about six times fewer failures. Suite failure rate 0.5%; deferred executions add under 0.17% to the pre-submit load.

**Strength:** moderate — real data, simulated selection; 20–30% of failures are deferred by design.

**Contradicted by:** none found; F13's 95%+ measures changes passing later tests, a different quantity.

### F13. Google runs fast, reliable tests on presubmit and all affected tests after submission

**Claim:** Google's CI runs a fast subset, often the project's unit tests, before submission and runs every potentially affected test after submission.

**Source:** Rachel Tannenbaum (edited by Lisa Carey), "Continuous Integration", ch. 23 of Titus Winters, Tom Manshreck, Hyrum Wright (eds.), Software Engineering at Google, O'Reilly 2020, https://abseil.io/resources/swe-book/html/ch23.html — "Presubmit versus post-submit"; "Presubmit optimization".

**Quote:** "Our general rule of thumb is: only fast, reliable ones." … "Empirically, a change that passes the presubmit has a very high likelihood (95%+) of passing the rest of the tests, and we optimistically allow it to be integrated so that other engineers can then begin to use it."

**Kind:** practitioner book.

**Numbers:** 95%+ (no method given). "After a change has been submitted, we use TAP to asynchronously run all potentially affected tests, including larger and slower tests." Making the Google Assistant presubmit hermetic cut its runtime by a factor of 14.

**Strength:** weak-to-moderate — one company's practice; the 95%+ figure has no stated method.

**Contradicted by:** none found.

### F14. Microsoft skipped half of test executions in replayed product histories (abstract only)

**Claim:** A cost model that skips tests whose expected cost exceeds their expected value halved test executions in replays of three Microsoft products.

**Source:** Kim Herzig, Michaela Greiler, Jacek Czerwonka, Brendan Murphy, "The Art of Testing Less without Sacrificing Quality", ICSE 2015, https://www.microsoft.com/en-us/research/publication/the-art-of-testing-less-without-sacrificing-quality/ — abstract only, read through the fetch tool, which returned the abstract in fragments.

**Quote:** "We replayed past development periods of three major Microsoft products resulting in a reduction of 50% of test executions," (fragment as returned).

**Kind:** industrial measurement.

**Numbers:** 50% fewer test executions; the abstract claims quality was maintained. I did not see the delayed-defect figures.

**Strength:** weak — abstract fragments only.

**Contradicted by:** none found.

### F15. Microsoft Test Impact Analysis falls back to all tests when it cannot reason about a change

**Claim:** TIA selects impacted, previously failing and new tests, runs everything for file types it does not understand, and recommends periodic full runs.

**Source:** Microsoft Learn, "Use Test Impact Analysis — Azure Pipelines", updated 2026-05-07, https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis — intro list; "Manage Test Impact Analysis behavior".

**Quote:** "For commits and scenarios that TIA can't understand, it falls back to running all tests." … "TIA can be conditioned to run all tests at a configured periodicity."

**Kind:** tool documentation.

**Numbers:** none. The document calls the periodic full run "recommended", names HTML or CSS changes as a fallback case, and suggests validating a selection by running the selected tests and then all tests in sequence.

**Strength:** weak as evidence of safety; authoritative for the tool's behaviour.

**Contradicted by:** Gligoric et al. 2014 (F6) found the Visual Studio 2010 version unsafe for changes outside method bodies; that is an earlier version.

### F16. Predictive selection vendors place selection early and the remaining tests later

**Claim:** Develocity documents selection for local and pre-merge builds and a "remaining tests" mode for nightly or pre-release builds, so that every test eventually runs.

**Source:** Develocity documentation, "Predictive Test Selection", https://docs.develocity.ai/predictive-test-selection/ — "When to Use Predictive Test Selection"; "Relevant vs. Remaining Tests"; "Measuring Expected Benefit". Launchable, "PTS - Best Practices & Checklist", https://help.launchableinc.com/resources/launchable-onboarding-playbook/pts-best-practices-checklist/.

**Quote:** "Predictive Test Selection trades testing comprehensiveness for faster feedback." … "Later, less frequent extended coverage QA stages, such as nightly or pre-release builds, use the “remaining tests” selection mode so all tests ultimately run."

**Kind:** tool documentation.

**Numbers:** Develocity: "calibrated to catch over 99% of non-flaky test task/goal failures" (no method given); it always selects recently flaky, skipped, new, changed and failed tests. Launchable recommends running entire suites "atleast 2-3 times a week" for its model's training data.

**Strength:** weak — vendor claims without published method.

**Contradicted by:** none found.

### F17. CI practice: build and test locally before pushing

**Claim:** In Fowler's description of CI, the developer updates, builds and runs the tests locally and pushes only a passing build.

**Source:** Martin Fowler, "Continuous Integration", revised 18 January 2024, https://martinfowler.com/articles/continuousIntegration.html — "Everyone Pushes Commits To the Mainline Every Day".

**Quote:** "As with any commit cycle the developer first updates their working copy to match the mainline, resolves any conflicts with the mainline, then builds on their local machine. If the build passes, then they are free to push to the mainline."

**Kind:** practitioner article.

**Numbers:** none. The worked example says "During that time I run the automated build and tests frequently."

**Strength:** weak — experience-based guidance.

**Contradicted by:** none found; F7 shows developers run single tests while working and the full build less often.

### F18. CI practice: a commit build of about ten minutes, slower tests in a later stage

**Claim:** Fowler sets ten minutes as the target for the commit build and moves slow tests into a secondary pipeline stage that need not run after every commit.

**Source:** Fowler (F17) — "Keep the Build Fast".

**Quote:** "For most projects, however, the XP guideline of a ten minute build is perfectly within reason." … "The commit build is the one that has to be done quickly, as a result it will take a number of shortcuts that will reduce the ability to detect bugs."

**Kind:** practitioner article.

**Numbers:** ten minutes; the secondary stage "might take a couple of hours to run".

**Strength:** weak — guideline from experience.

**Contradicted by:** none found.

### F19. pytest reruns only the last failures, but falls back to the full suite when none are recorded

**Claim:** pytest's cache plugin offers `--lf` (only last failures), `--ff` (failures first) and `--sw` (stop at the first failure and resume there), and `--lf` runs all tests by default when no failures are recorded.

**Source:** pytest documentation, "How to re-run failed tests and maintain state between test runs", https://docs.pytest.org/en/stable/how-to/cache.html — "Usage"; "Behavior when no tests failed in the last run".

**Quote:** "--lf, --last-failed - to only re-run the failures." … "all : when there are no known test failures, runs all tests (the full test suite). This is the default."

**Kind:** tool documentation.

**Numbers:** none; `--lfnf=none` makes `--lf` exit successfully without running tests when no failures are known.

**Strength:** authoritative for behaviour.

**Contradicted by:** none found.

### F20. pytest-testmon selects by recorded coverage and does not track data files or network services

**Claim:** testmon deselects tests whose executed code blocks are unchanged, always reruns last failures, and documents that it does not track static files or external services.

**Source:** testmon.org, home page https://testmon.org/; "Local" page § "What testmon tracks", https://testmon.org/local/; blog "Determining affected tests", https://testmon.org/blog/determining-affected-tests/.

**Quote:** "It records which code each test executes (with Coverage.py) and, on the next run, deselects the tests whose code has not changed." … "testmon does not track: static files (txt, xml, other project assets) external services reached through the network"

**Kind:** tool documentation.

**Numbers:** none. It tracks project code, Python version, named environment variables and installed package versions; "Tests that failed last time always run again"; the blog states that it re-executes dependent tests "even on smallest change" in executed code.

**Strength:** authoritative for behaviour; no published safety measurement.

**Contradicted by:** none found.

### F21. Jest selects related tests from a static dependency graph

**Claim:** Jest can run the tests related to given files or to changed files, and that selection depends on a static dependency graph.

**Source:** Jest CLI documentation, https://jestjs.io/docs/cli — `--findRelatedTests`, `--onlyChanged`.

**Quote:** "Find and run the tests that cover a space separated list of source files that were passed in as arguments." … "Only works if you're running tests in a git/hg repository at the moment and requires a static dependency graph (ie. no dynamic requires)." (second sentence from `--onlyChanged`)

**Kind:** tool documentation.

**Numbers:** none. `--findRelatedTests` is described as "Useful for pre-commit hook integration to run the minimal amount of tests necessary"; `--onlyFailures` runs the tests that failed in the previous execution; `--watch` reruns tests related to changed files.

**Strength:** authoritative for behaviour.

**Contradicted by:** none found.

### F22. Go, Gradle and Bazel skip passing tests whose inputs are unchanged

**Claim:** Build tools cache successful test results and rerun a test only when its tracked inputs change or it failed, and offer explicit overrides for inputs the build cannot see.

**Source:** Go command documentation, "Test packages", https://pkg.go.dev/cmd/go; Gradle User Manual, "Testing in Java & JVM projects", https://docs.gradle.org/current/userguide/java_testing.html — "Forcing tests to run"; Bazel User Manual, https://bazel.build/docs/user-manual — `--cache_test_results`.

**Quote:** "In package list mode only, go test caches successful package test results to avoid unnecessary repeated running of tests." … "In well-defined builds, you can rely on Gradle to only run tests if the tests themselves or the production code change."

**Kind:** tool documentation.

**Numbers:** none. Go: tests that open files in the module or read environment variables match the cache only while those are unchanged, and "-count=1" is "the idiomatic way to disable test caching explicitly". Gradle: `--rerun` or `cleanTest` force a rerun for tests relying on "a third-party service or something else that might change but can’t be modeled in the build". Bazel, under the default `auto`, reruns a test only when it detects changes in the test or its dependencies, the test is marked external, `--runs_per_test` was requested, or the test failed.

**Strength:** authoritative for behaviour.

**Contradicted by:** none found.

### F23. Changes that leave compiled code unchanged do not change test outcomes, except where tests read the text

**Claim:** Ekstazi treats debug-info-only changes to class files as no change, because test executions do not depend on them unless they observe line numbers, while docstrings become test inputs where pytest collects doctests.

**Source:** Gligoric et al. 2015 (F1), §3.5 "Smart Checksums" and §4.4; pytest documentation, "How to run doctests", https://docs.pytest.org/en/stable/how-to/doctest.html.

**Quote:** "For example, adding an empty line in a .java file would change the debug info in the corresponding .class file, but almost all test executions would still be the same (unless they observe the debug info, e.g., through exceptions that check line numbers)." … "In addition to text files, you can also execute doctests directly from docstrings of your classes and functions, including from test modules, using the --doctest-modules option:"

**Kind:** controlled experiment (Ekstazi) and tool documentation (pytest).

**Numbers:** Ekstazi's smart checksum reduced selected tests and time on average; on projects with no debug-info-only revisions among the last 20 it gave a slight slowdown. pytest collects `test*.txt` doctest files by default and module docstrings only with `--doctest-modules`.

**Strength:** moderate for Java bytecode; for Python, the evidence is the doctest mechanism, and I found no measurement of docstring-only edits.

**Contradicted by:** none found; F20 shows a Python selector that reruns dependent tests on any change in executed code.

### F24. At Google about 1.5% of test runs are flaky, and most pass-to-fail transitions involve a flaky test

**Claim:** Google reported that flaky results are a steady fraction of test runs and dominate observed pass-to-fail transitions, and that its rerun mechanisms act on failing tests.

**Source:** John Micco, "Flaky Tests at Google and How We Mitigate Them", Google Testing Blog, 27 May 2016, https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html.

**Quote:** "Unfortunately, across our entire corpus of tests, we see a continual rate of about 1.5% of all test runs reporting a "flaky" result." … "What we find in practice is that about 84% of the transitions we observe from pass to fail involve a flaky test!"

**Kind:** industrial measurement (blog report).

**Numbers:** "Almost 16% of our tests have some level of flakiness"; presubmit mitigations include "the ability to re-run only failing tests" and marking a test flaky so that it reports failure only after 3 consecutive failures. Other base rates: Gruber et al. found 0.86% of 876,186 Python tests flaky (F26); Beller et al. measured 12.2% mean per-project flakiness in the IDE (F7).

**Strength:** moderate — very large population, method not described.

**Contradicted by:** none found.

### F25. In projects with flaky tests, up to half of whole-suite runs contain a flaky failure

**Claim:** Rerunning and reordering the suites of 683 Java projects found flaky tests in 82 of them, and in some, half of all suite runs had at least one flaky failure.

**Source:** Wing Lam, Reed Oei, August Shi, Darko Marinov, Tao Xie, "iDFlakies: A Framework for Detecting and Partially Classifying Flaky Tests", ICST 2019, https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf — abstract; §I.

**Quote:** "We compute the probability that one run of the test suite leads to flaky-test failures as the percentage of our tool’s runs with at least one (flaky) test failure; we find the probability to be as high as 50.0%."

**Kind:** observational study.

**Numbers:** 683 projects, up to 56 hours per project; 82 projects with flaky tests; 422 flaky tests, 50.5% order-dependent and 49.5% not. Random orders detected the most flaky tests overall and detected non-order-dependent ones about as well as many reruns in the original order.

**Strength:** moderate.

**Contradicted by:** none found.

### F26. Showing that a passing test is not flaky takes about 170 reruns; ten reruns find a minority of flaky tests

**Claim:** In 22,352 Python projects run 400 times each, flaky tests failed so rarely that ten reruns would find at most a third of non-order-dependent flaky tests.

**Source:** Martin Gruber, Stephan Lukasczyk, Florian Kroiß, Gordon Fraser, "An Empirical Study of Flaky Tests in Python", ICST 2021, arXiv v1 https://arxiv.org/abs/2101.09077 — abstract; §IV-C RQ3.

**Quote:** "A 95 % confidence that a passing test case is not flaky on average would require 170 reruns." … "(b) If you rerun your tests ten times, you should not expect to find more than 33 % of all NOD flaky tests and 54 % of all OD flaky tests on average."

**Kind:** observational study (large-scale reruns).

**Numbers:** 876,186 tests; 7,571 flaky (0.86%) in 1,006 projects; 59% order-dependent, 28% infrastructure, 13% other. Each project's tests ran 200 times in the same order and 200 times in random order. Finding 80% of non-order-dependent flakiness needs at least 110 reruns on average (472 for 95% confidence).

**Strength:** strong — very large sample, explicit statistical model.

**Contradicted by:** none found.

### F27. Classifying a failure as flaky needs only a few reruns of the failing test

**Claim:** One to five reruns of a failing test usually settle whether the failure was flaky.

**Source:** Gruber et al. 2021 (F26), §IV-C answer (d); Wing Lam, Stefan Winter, Angello Astorga, Victoria Stodden, Darko Marinov, "Understanding Reproducibility and Characteristics of Flaky Tests Through Test Reruns in Java Projects", ISSRE 2020, https://mir.cs.illinois.edu/winglam/publications/2020/LamETAL20ISSRE.pdf — §I guidelines.

**Quote:** "(d) To check if a failure occurred due to flakiness, for the majority of NOD flaky tests, only 1 rerun is needed to achieve a statistical confidence of 95 %." (Gruber) … "To check if test failures are due to flaky tests, one can use ≤ 5 reruns (50% less than Google’s default ten reruns [6]) and still check correctly ≥ 82% of the time." (Lam)

**Kind:** observational study; controlled experiment.

**Numbers:** Gruber: 3 reruns for order-dependent flaky tests; infrastructure flakiness, which "often manifests itself in failure bulks", excluded. Lam: 4,000 runs per suite; 107 flaky tests.

**Strength:** moderate.

**Contradicted by:** DeFlaker (F29): same-JVM reruns, up to five, confirmed only 23% of flaky failures; the kind of rerun mattered more than the count.

### F28. Most flaky tests fail in well under 1% of runs

**Claim:** In 4,000 reruns of Java test suites, the median flaky test failed in under 0.5% of runs.

**Source:** Lam et al., ISSRE 2020 (F27), §V-C RQ1.

**Quote:** "For the 107 flaky tests that we detect in TSO, the (arithmetic) mean failure rate is 2.7%, with the minimum of 0.025% and the maximum of 50%. The mean is heavily affected by 7 tests (listed in Table III) with failure rates of ≥10%; in contrast, over 85% of the flaky tests have a failure rate lower than the mean, resulting in the overall median below 0.5%."

**Kind:** controlled experiment.

**Numbers:** 4,000 suite runs per module; 107 flaky tests; median failure rate below 0.5%.

**Strength:** moderate — Java/Maven modules from the iDFlakies dataset.

**Contradicted by:** none found.

### F29. The kind of rerun matters more than the count, and code coverage of the change identifies flaky failures without rerunning

**Claim:** In 5,966 historical builds, same-process reruns confirmed only a quarter of flaky failures, while marking failing tests that did not execute changed code found 95.5% of them.

**Source:** Jonathan Bell, Owolabi Legunsen, Michael Hilton, Lamyaa Eloussi, Tifany Yung, Darko Marinov, "DeFlaker: Automatically Detecting Flaky Tests", ICSE 2018, https://www.cs.cornell.edu/~legunsen/pubs/BellETAL18DeFlaker.pdf — abstract; §3.1 RQ1; Tables 1–2.

**Quote:** "From these results, we may conclude that only one rerun is needed for each kind of rerun: first run a failing test in the same JVM once, and if it fails, run in a new JVM once, and if still fails, run after a reboot." … "DeFlaker monitors the coverage of latest code changes and marks as flaky any newly failing test that did not execute any of the changes."

**Kind:** controlled experiment (historical builds) and live deployment.

**Numbers:** 5,966 builds of 26 projects; 5,328 new failures; confirmed flaky: 1,162 by same-JVM reruns (up to five), 4,186 adding new-JVM reruns, 5,075 adding reboots. DeFlaker flagged 4,846 (95.5% of confirmed flakes) with 1.5% false alarms and 4.6% overhead. Live: 96 projects, 87 previously unknown flaky tests.

**Strength:** strong for Java/Maven.

**Contradicted by:** Gruber (F27) finds one rerun enough for most non-order-dependent flaky failures, excluding infrastructure flakiness.

### F30. Industrial practice retries failing executions and does not retry passing ones

**Claim:** Meta's flakiness model retries a failed test once and never retries a passing one, and test runners implement reruns for failures only.

**Source:** Mateusz Machalica, Wojtek Chmiel, Stanislaw Swierc, Ruslan Sakevych, "How do you test your tests?" (probabilistic flakiness score), Engineering at Meta, 10 December 2020, https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/; Bazel User Manual (F22) — `--flaky_test_attempts`, `--runs_per_test_detects_flakes`; Maven Surefire, "Rerun Failing Tests", https://maven.apache.org/surefire/maven-surefire-plugin/examples/rerun-failing-tests.html.

**Quote:** "A passing test indicates the absence of corresponding regression, while a failure is merely a hint to run the test again." … "If the first attempt passes, we’re done, as per observed asymmetry of test results; we do not retry passing test executions."

**Kind:** industrial practice report; tool documentation.

**Numbers:** Meta computes its flakiness score from runs that happen anyway: "we do not require additional test runs". Bazel `--flaky_test_attempts` sets "the maximum number of times a test should be attempted if it fails for any reason"; `--runs_per_test` with `--runs_per_test_detects_flakes` is the explicit mode for repeated runs. Surefire `rerunFailingTestsCount`: "Tests will be run until they pass or the number of reruns has been exhausted", and a test that passes on a rerun is counted as a flake.

**Strength:** weak-to-moderate — practice statements, no measurement in these documents.

**Contradicted by:** none found.

### F31. Three quarters of flaky tests are flaky from the commit that adds them

**Claim:** Running flakiness detectors on newly added tests catches 75% of flaky tests, and on added or modified tests 85%.

**Source:** Wing Lam, Stefan Winter, Anjiang Wei, Tao Xie, Darko Marinov, Jonathan Bell, "A Large-Scale Longitudinal Study of Flaky Tests", OOPSLA 2020, https://mir.cs.illinois.edu/marinov/publications/LamETAL20LongitudinalFlakyTests.pdf — abstract.

**Quote:** "We find that 75% of flaky tests (184 out of 245) are flaky when added, indicating substantial potential value for developers to run detectors specifically on newly added tests." … "The percentage of flaky tests that can be detected does increase to 85% when detectors are run on newly added or directly modified tests."

**Kind:** observational study.

**Numbers:** 55 Java projects, 245 flaky tests; the remaining 15% become flaky through other changes. The abstract notes that Mozilla and Netflix run detectors only on newly added or directly modified tests.

**Strength:** moderate.

**Contradicted by:** none found.

### F32. Running a selected subset can itself cause order-dependent failures

**Claim:** Selection, prioritization and parallelization that ignore test-order dependencies produced flaky failures in most suites containing order-dependent tests.

**Source:** Wing Lam, August Shi, Sai Zhang, Michael D. Ernst, "Dependent-Test-Aware Regression Testing Techniques", ISSTA 2020, https://mir.cs.illinois.edu/winglam/publications/2020/LamETAL20ISSTA.pdf — abstract.

**Quote:** "When we run the orders produced by the traditional, dependent-test-unaware regression testing algorithms, 82% of human-written test suites and 100% of automatically-generated test suites with OD tests have at least one flaky-test failure."

**Kind:** controlled experiment.

**Numbers:** 11 Java modules with order-dependent tests; 4 prioritization, 6 selection, 2 parallelization algorithms. Dependency-aware variants had 80% fewer flaky failures and ran 1% slower on average. Order dependence caused 59% of Python flaky tests in Gruber et al. (F26).

**Strength:** moderate-to-weak — 11 modules.

**Contradicted by:** none found.

### F33. Coding agents run their own tests more often on issues they fail to solve

**Claim:** In 5,000 SWE-bench Verified runs, agents executed the test files they wrote more often on unsolved issues, and prompting them to stop or start writing tests changed token use but not resolution.

**Source:** Zhi Chen, Zhensu Sun, Yuling Shi, Chao Peng, Xiaodong Gu, David Lo, Lingxiao Jiang, "Rethinking the Value of Agent-Generated Tests for LLM-Based Software Engineering Agents", arXiv 2602.07900 v3 (9 Nov 2026), https://arxiv.org/abs/2602.07900 — abstract; "RQ1.3 Test Execution: Key Finding".

**Quote:** "Agents run newly written tests more often on issues they fail to solve." … "Resolved-task totals differ by 0–13 out of 500 per model, with no statistically significant difference, while API calls or token use differ substantially for three models."

**Kind:** observational study with a prompt intervention.

**Numbers:** six models, mini-SWE-agent scaffold; 6.45 test-execution calls per unsolved issue against 4.82 per solved issue, counting runs of agent-written test files only.

**Strength:** weak for this question — it counts runs of agent-written tests, not of the project suite, and the run-count association is correlational.

**Contradicted by:** none found.

## Candidate rules

1. After each code edit the agent runs only the tests that depend on the edited files — through a dependency-aware runner (`pytest --testmon`, `jest --findRelatedTests <files>`, cached `go test`, `bazel test` or `gradle test`) or, where none is configured, the test files that import the edited module — and not the whole suite (rests on F1, F2, F3, F7, F9, F20, F21, F22).
2. The agent runs the whole suite once after its last code edit and before its final report or commit, and runs it again only if it edits code after that run (rests on F9, F12, F13, F15, F16, F17).
3. The transcript shows no test command repeated without an intervening change to code, tests, configuration or dependencies after that command passed, so no green run is repeated "for stability" (rests on F22, F25, F26, F28, F30).
4. After an edit that changes only comments, docstrings or other documentation text, the agent runs no tests, unless the project collects doctests (`--doctest-modules`, `--doctest-glob`) or a test reads the edited file, in which case it runs only those tests (rests on F23, F20).
5. When the edit touches a file that dependency-based selection cannot see — data or resource files, configuration, build scripts, dependency manifests or lockfiles, or modules reached by reflection or dynamic import — the agent runs the whole suite instead of a selection (rests on F2, F4, F5, F15, F20, F21).
6. When a run fails, the agent reruns only the failing tests (`pytest --lf`, `jest --onlyFailures`, `go test -run <name>`) one to three times, preferably in a fresh process, before it edits code for them, and it reports a failure that then passes as flaky with its test id (rests on F24, F27, F29, F30).
7. The agent uses `pytest --lf` only when the previous run recorded failures, or adds `--lfnf=none`, because with no recorded failures `--lf` runs the full suite by default (rests on F19).
8. The agent does not pass cache-defeating options (`go test -count=1`, `gradle --rerun` or `cleanTest`, `bazel test --cache_test_results=no`) unless it names a test input the build does not track, such as an external service or an untracked data file (rests on F22).
9. The agent runs repeated executions to expose flakiness only on tests it added or modified in the task, in shuffled or reversed order where the framework allows, and states the run count in its report, because a handful of reruns finds only a minority of flaky tests (rests on F25, F26, F28, F31, F32).
10. When a test outside the selected set fails in the final full run while the selected tests pass, the agent reruns that test alone once before treating it as a regression, and it treats a failure that reproduces alone as real (rests on F4, F10, F29, F32).
11. When the whole suite finishes within a few seconds, the agent may run it whole instead of selecting after each code edit, because selection tools saved nothing on suites of that size; rule 3 still applies (rests on F1, F2).

## Not opened

- DeFlaker project site, https://www.deflaker.org/ — the TLS certificate check failed (self-signed certificate); I read the paper from the Cornell copy instead.
- Herzig et al., "The Art of Testing Less without Sacrificing Quality", ICSE 2015, full text — the Microsoft Research PDF link returned an HTML page, and the author-site PDF (kim-herzig.de) returned "Error code: 520"; only abstract fragments through the fetch tool (F14).
- Greca et al. 2023 on the ACM Digital Library, https://dl.acm.org/doi/full/10.1145/3579851 — HTTP 403; I read the ISTI-CNR postprint instead (F8).
- bin Ali et al., the systematic review that Greca et al. cite for 38 of 1,068 papers — not opened; relayed only as Greca's citation.
- The Google figure "2 % to 16 % of their resources on re-running flaky tests", which Gruber et al. cite as [1] — source not opened, not used.
