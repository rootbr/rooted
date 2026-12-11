# Q3 — What makes tests slow, and how tests stay fast and parallel

Question Q3 of the test-selection study: what makes tests slow, how tests stay fast and parallel, what speed established sources expect of a unit test and of a suite, and what evidence links feedback time to developers' work. Every source below was opened in this run unless its entry says "from prior note", "relayed" or "abstract only". The prior notes `research/software-craft/larger-tests-integration-and-end-to-end.md` and `research/software-craft/test-doubles.md` already hold the SEG size constraints, hermeticity, polling instead of sleeping, and the flaky-test studies on order dependence and reruns; this note adds the speed figures, real time, parallelism and feedback-time evidence. Downloads sit in the session scratchpad `dl-q3/`; nothing from them was run.

## Answer

Tests are slow through a few mechanisms — waiting on real time (sleeps, timers, media playback), starting processes, servers, browsers or DOM environments, and touching a database, the network or the disk — and the strongest evidence ties real-time waiting to flakiness as well as to slowness. Asynchronous waits are the leading root cause of fixed flaky tests (Luo et al. FSE 2014: 74 of 161, 45%, a third of them enforcing order with a time delay), developers overestimate such delays, which makes tests slow, and under CPU contention the same timing assumptions break (Silva et al.: 283 of 608 flaky tests in 52 projects change failure rate with the resources available). Start-up cost dominates fast tests: one JVM per test added 618% on average and up to 4,153% to suite time across 20 Java projects (Bell and Kaiser ICSE 2014), and Vitest documents 200–500 ms per jsdom import, paid again for every isolated test file. The sources share one remedy, which is to remove real time and heavy dependencies instead of waiting faster: a fake or virtual clock the code reads (Jest and Sinon fake timers, Reactor `withVirtualTime`, Go `testing/synctest`, an injected `java.time.Clock`, Playwright's page clock), in-memory fakes (Meszaros puts database tests at about 50 times slower, a figure he does not measure), and a Humble Object that moves browser, thread or media logic into synchronous functions behind one thin end-to-end check. jsdom implements neither media `play`/`pause`, layout nor navigation, so real playback can be checked only in a real browser, in a separate slow tier. The speed figures are practitioner and tool figures, not measurements: Feathers calls 0.1 s a slow unit test, How Google Tests Software sets under 100 ms for a small test (relayed), Seemann asks for a TDD suite under 10 s, runner defaults for "slow" range from 75 ms (Mocha) through 300 ms (Vitest) to 5 s (Jest), and Bazel's 60/300/900/3600 s are kill limits, not goals. Parallel execution needs tests that share no mutable process-global state, files, ports or data, and the runners make that contract explicit (JUnit `@ResourceLock`, Go refusing `t.Parallel` beside `t.Setenv`, xdist running session fixtures once per worker), while the studies of parallel speed-up I could read only in abstracts. On feedback time, a blind Google experiment found that builds faster by a few seconds at the median changed developers' behaviour within three months, with no threshold below which speed stopped mattering (relayed, paper not opened). A controlled student experiment found that continuous background testing tripled on-time completion (Saff and Ernst ISSTA 2004, 22 and 17 participants). One field study cuts against "a slower suite gets run less": in 2,443 developers' IDEs the median test run took 0.42 s in Eclipse and 0.47 s in IntelliJ, and duration did not predict how often developers ran tests (Beller et al. TSE 2019).

## Findings

### F1 — Feathers: a test that touches the database, network or file system, or cannot run alongside others, is not a unit test

Feathers excludes from unit tests any test that talks to a database, communicates across the network, touches the file system, cannot run at the same time as the other unit tests, or needs special environment set-up, and keeps such tests apart so that the fast set runs on every change.

- Source: Michael Feathers, "A Set of Unit Testing Rules", Artima weblog, 9 September 2005, https://www.artima.com/weblogs/viewpost.jsp?thread=126923 — list "A test is not a unit test if:" and the paragraph after it.
- Quote: "It can't run at the same time as any of your other unit tests" [list item]. "However, it is important to be able to separate them from true unit tests so that we can keep a set of tests that we can run fast whenever we make our changes."
- Kind: practitioner (blog post by the author of WELC).
- Numbers: none; one anecdote of a team whose EJB tests went "down to the bowels of the database" and were dropped as too slow.
- Strength: moderate — a widely cited expert definition grounded in coaching experience, not in a measurement.
- Contradicted by: F8, where Fowler keeps a database or file system in a unit test "If talking to the resource is stable and fast enough for you".

### F2 — Feathers, WELC ch. 2: a unit test that takes a tenth of a second is slow

Feathers sets 100 ms per test as the mark of a slow unit test.

- Source: Michael Feathers, Working Effectively with Legacy Code, Prentice Hall 2004, ch. 2 "Working with Feedback", § "What Is Unit Testing?" (p. 12 by the publisher's sample table of contents, https://ptgmedia.pearsoncmg.com/images/9780131177055/samplepages/0131177052.pdf). The book was not opened; the sentence is relayed verbatim by Jon Reid, iOS Unit Testing by Example, Pragmatic Bookshelf, extract "dependencies.pdf", § "F for Fast", citing [Fea04], https://media.pragprog.com/titles/jrlegios/dependencies.pdf.
- Quote (relayed): "A unit test that takes 1/10th of a second to run is a slow unit test."
- Kind: practitioner book (relayed).
- Numbers: 100 ms per test is "slow".
- Strength: weak as evidence (a one-line rule of thumb, relayed), strong as the standard citation for unit-test speed.
- Contradicted by: F10 (Jest flags only tests over 5 s); F34 (developers' run frequency showed no relation to duration between about 0.1 s and 5 s).

### F3 — Google, "Test Sizes" (2010): size forbids sleep, threads, disk and network in small tests, with 60/300/900+ s limits

Google's test-size table forbids network, database, file system, external systems, multiple threads, sleep statements and system properties in a small test, sets time limits of 60, 300 and 900+ seconds for small, medium and large, and requires tests to run in any order.

- Source: Simon Stewart, "Test Sizes", Google Testing Blog, 13 December 2010, https://testing.googleblog.com/2010/12/test-sizes.html — the size table and the paragraph after "police these limits".
- Quote: "These include a requirement that tests can be run in any order (they frequently are!) which in turn means that tests need high isolation --- you can’t rely on some other test leaving data behind."
- Kind: industrial practice report (blog).
- Numbers: table row "Time limit (seconds) 60 300 900+"; small: no network, no database, no file system, no multiple threads, no sleep statements; medium: localhost network only; a Java security manager enforces the limits per size.
- Strength: moderate — the practice of one large organisation, stated without data; the figures are enforced limits, not targets.
- Contradicted by: none found.

### F4 — How Google Tests Software: small tests run in seconds or less; the book's goal is under 100 ms (relayed)

How Google Tests Software describes small tests as running "in seconds or less" in its open first chapter, and, by a reviewer's relay of its Table 2.1, sets a goal of under 100 ms for a small test and under one second for a medium test.

- Source: James Whittaker, Jason Arbon, Jeff Carollo, How Google Tests Software, Addison-Wesley 2012, ch. 1 "Types of Tests" (publisher sample, https://ptgmedia.pearsoncmg.com/images/9780321803023/samplepages/0321803027.pdf). Table 2.1 is outside the sample and was not opened; its figures are relayed by Henrik Warne, "Book Review: How Google Tests Software", 23 September 2012, https://henrikwarne.com/2012/09/23/book-review-how-google-tests-software/.
- Quote (ch. 1, opened): "Small tests are of short duration, usually running in seconds or less." Relayed (Warne): "Small tests are basically unit tests where everything external is mocked out, and they are expected to execute in less than 100 ms."
- Kind: practitioner book (one sentence opened; the figures relayed).
- Numbers (relayed): small under 100 ms, medium under one second; large and enormous complete within 15 minutes and 1 hour.
- Strength: weak — the figures come through a book review; the opened chapter gives only "seconds or less".
- Contradicted by: none found; the relayed figures sit between Mocha's 75 ms and Vitest's 300 ms (F10).

### F5 — Bazel: size maps to a timeout and assumed RAM; set the timeout as tight as it can be without flakiness

Bazel derives a default timeout and an assumed peak RAM from a test's size, treats the timeout as a kill limit, and asks for the tightest timeout that does not flake.

- Source: Bazel documentation, "Common definitions", attribute `size` and `timeout`, https://bazel.build/reference/be/common-definitions; "Test encyclopedia", § "Role of the test runner", https://raw.githubusercontent.com/bazelbuild/bazel/master/docs/reference/test-encyclopedia.mdx.
- Quote: "Unit tests are considered “small”, integration tests “medium”, and end-to-end tests “large” or “enormous”." "A test is not penalized for an overgenerous timeout, although a warning may be issued: you should generally set your timeout as tight as you can without incurring any flakiness."
- Kind: tool documentation.
- Numbers: small 20 MB RAM, 1 core, short (1 minute); medium 100 MB, moderate (5 minutes); large 300 MB, long (15 minutes); enormous 800 MB, eternal (60 minutes). Recommended lower bounds 0/30/300/900 s; a "moderate" test that completes in 5.5 s should become `short` or `small`; `--test_verbose_timeout_warnings` lists tests whose size is too big; the default size is `medium`.
- Strength: strong for what Bazel enforces; it says nothing about how fast a test should be, only when it is killed.
- Contradicted by: none found.

### F6 — SEG ch. 11: a test in one process with no blocking calls runs as fast as the CPU allows; a slower suite runs less often

Software Engineering at Google argues that the small-test constraints exist for speed and determinism, and that a slower suite is run less often and gives less benefit.

- Source: Adam Bender, "Testing Overview", ch. 11 of Software Engineering at Google (Winters, Manshreck, Wright eds.), O'Reilly 2020, § "Small tests" and § "The Pitfalls of a Large Test Suite", https://raw.githubusercontent.com/abseil/abseil.github.io/master/resources/swe-book/html/ch11.html. The single-process, no-sleep, no-I/O constraint itself is recorded in the prior note.
- Quote: "A test that runs on a single process and never makes blocking calls can effectively run as fast as the CPU can handle." "The slower a test suite, the less frequently it will be run, and the less benefit it provides."
- Kind: practitioner book (industrial).
- Numbers: none.
- Strength: moderate — states Google's reasoning; no measurement in the chapter.
- Contradicted by: F34 (no relation between test duration and run frequency in IDE field data, within mostly sub-5-second runs).

### F7 — Seemann: a TDD suite runs in under 10 s, which caps each test at 100 ms for hundreds and 10 ms for thousands

Seemann sets 10 seconds on the developer's machine as the ceiling of the suite run in the red-green-refactor loop, from an attention-span argument, and derives per-test budgets from the test count.

- Source: Mark Seemann, "TDD test suites should run in 10 seconds or less", ploeh blog, 24 May 2012, https://blog.ploeh.dk/2012/05/24/TDDtestsuitesshouldrunin10secondsorless/ — § "Implications".
- Quote: "The test suite you work with when you do TDD should execute in less than 10 seconds on your machine. If you have hundreds of tests, each test should be faster than 100 milliseconds."
- Kind: practitioner (blog).
- Numbers: suite under 10 s; under 100 ms per test for hundreds of tests, under 10 ms for thousands; at least three suite runs per red-green-refactor iteration; the TDD suite may be a subset of the CI suite. A commenter (Tim Ottinger) reports up to 45 s as tolerable; another (Peter Morlion) argues from waiting-time studies for 2 s.
- Strength: weak — one practitioner's argument from a 10-second attention span he asserts without a study.
- Contradicted by: F31 (Google found no threshold for build latency; every improvement counted).

### F8 — Fowler, "Unit Test": expert figures range from a 300 ms compile suite to a ten-minute commit suite

Fowler records how far practitioners' speed standards diverge and reduces them to one criterion: a suite fast enough that it is run often enough to localise a bug quickly.

- Source: Martin Fowler, "Unit Test", bliki, 5 May 2014, https://martinfowler.com/bliki/UnitTest.html — § "Speed" and note 4.
- Quote: "David Heinemeier Hansson is happy with a compile suite that takes a few seconds and a commit suite that takes a few minutes. Gary Bernhardt finds that unbearably slow, insisting on a compile suite of around 300ms and Dan Bodart doesn't want his commit suite to be more than ten seconds"
- Kind: practitioner (collected expert positions).
- Numbers: compile suite: few seconds (Heinemeier Hansson), about 300 ms (Bernhardt); commit suite: few minutes (Heinemeier Hansson), ten seconds (Bodart), ten minutes (Kent Beck's rule of thumb, which Fowler prefers); Fowler runs unit tests "several times a minute"; slower tests go to a later stage of a deployment pipeline.
- Strength: moderate — a fair record of the spread among known practitioners; none of the figures is measured.
- Contradicted by: F1 on scope — Fowler keeps an external resource in a unit test when it is stable and fast enough, where Feathers excludes it outright.

### F9 — Fowler, "Continuous Integration": a ten-minute build, with a fast commit stage on test doubles and slower tests later

Fowler's CI article adopts the XP ten-minute build, names tests against external services such as a database as the usual bottleneck, and splits the pipeline into a fast commit build on test doubles and a slower secondary stage.

- Source: Martin Fowler, "Continuous Integration", martinfowler.com, revised 18 January 2024, https://martinfowler.com/articles/continuousIntegration.html — § "Keep the Build Fast".
- Quote: "For most projects, however, the XP guideline of a ten minute build is perfectly within reason. [...] For enterprise applications, at least, we've found the usual bottleneck is testing - particularly tests that involve external services such as a database."
- Kind: practitioner.
- Numbers: commit build within ten minutes; the second stage "might take a couple of hours"; a later-stage failure should lead to a new commit-build test.
- Strength: moderate — long industrial experience, no data.
- Contradicted by: F35 in part (Pivotal's focused survey most often answered "varies by project").

### F10 — Runner defaults for a "slow" test span 75 ms to 5 s

Test runners flag a test as slow at 75 ms (Mocha), 300 ms (Vitest) or 5 s (Jest), and kill it at 2 s (Mocha) or 5 s (Jest) by default.

- Source: Mocha docs, "Test Duration" (`docs/src/content/docs/explainers/test-duration.mdx`) and CLI `--timeout` (`docs/src/content/docs/running/cli.mdx`), https://github.com/mochajs/mocha; Vitest docs, `slowTestThreshold` (`docs/config/slowtestthreshold.md`), https://github.com/vitest-dev/vitest; Jest docs, Configuration, `slowTestThreshold` and `testTimeout` (`docs/Configuration.md`), https://github.com/jestjs/jest.
- Quote: "Many reporters will display test duration and flag tests that are slow (default: 75ms), as shown here with the SPEC reporter" (Mocha).
- Kind: tool documentation.
- Numbers: Mocha slow 75 ms (yellow above half, red above the threshold), timeout 2000 ms; Vitest `slowTestThreshold` 300 ms "after which a test or suite is considered slow"; Jest `slowTestThreshold` 5 s, `testTimeout` 5000 ms; pytest hides durations under 0.005 s and lists the slowest with `--durations` (`doc/en/how-to/usage.rst`, § "Profiling test execution duration").
- Strength: strong as a record of defaults; weak as evidence of a right figure, since the defaults differ by a factor of 66.
- Contradicted by: the defaults contradict one another; Mocha's 75 ms sits near Feathers's 100 ms (F2), Jest's 5 s near the 5-second range of F34.

### F11 — Nielsen: 0.1 s feels instantaneous, 1 s keeps the flow of thought, 10 s is the limit of focused attention

Nielsen's three response-time limits, which he traces to Miller (1968) and Card et al. (1991), are the human-factors basis that Seemann (F7) and others borrow for test feedback.

- Source: Jakob Nielsen, "Response Times: The 3 Important Limits", Nielsen Norman Group, 1 January 1993 (excerpt of Usability Engineering ch. 5), https://www.nngroup.com/articles/response-times-3-important-limits/.
- Quote: "1.0 second is about the limit for the user's flow of thought to stay uninterrupted, even though the user will notice the delay." "10 seconds is about the limit for keeping the user's attention focused on the dialogue."
- Kind: practitioner synthesis of HCI research.
- Numbers: 0.1 s, 1 s, 10 s; after 10 s users "will want to perform other tasks while waiting".
- Strength: moderate for interactive response times; the transfer to waiting on a test run is an inference that no source here tests.
- Contradicted by: F34 (Beller et al. saw little practical difference between a 0.1 s and a 5 s test); F31 (no threshold found for build latency).

### F12 — SEG ch. 11: tests slow down through booting systems, emulators, large data, waiting on synchronisation and embedded sleeps

SEG names the causes of slow tests and reports that engineers work around a slow suite by skipping it.

- Source: SEG ch. 11, § "The Pitfalls of a Large Test Suite", https://raw.githubusercontent.com/abseil/abseil.github.io/master/resources/swe-book/html/ch11.html. The prescription to poll instead of sleeping is recorded in the prior note.
- Quote: "Tests can become slow for many reasons, like booting significant portions of a system, firing up an emulator before execution, processing large datasets, or waiting for disparate systems to synchronize. [...] Sleeping for half a second here or there doesn’t seem too dangerous at first; however, if a “wait-and-check” is embedded in a widely used utility, pretty soon you have added minutes of idle time to every run of your test suite."
- Kind: practitioner book (industrial).
- Numbers: an example of one dependency answering in five seconds growing to a dozen services and five minutes; parallel execution and faster hardware "are eventually swamped by a large number of individually slow test cases"; some engineers skip tests entirely when submitting.
- Strength: moderate — Google's experience, no counts.
- Contradicted by: none found.

### F13 — Meszaros, Slow Tests: slow components, general fixtures, explicit delays and too many tests; a fake database is about fifty times faster

xUnit Test Patterns names four causes of slow tests and their fixes, and puts the cost of a database in a test at about fifty times an in-memory structure.

- Source: Gerard Meszaros, "Slow Tests" (test smell), xunitpatterns.com, draft of xUnit Test Patterns (Addison-Wesley 2007, p. 253), http://xunitpatterns.com/Slow%20Tests.html — causes "Slow Component Usage", "General Fixture", "Asynchronous Test", "Too Many Tests".
- Quote: "Tests that have to write to a database to set up the fixture and read a database to verify the outcome (a form of Back Door Manipulation (page X) ) take about 50 times longer to run than the same test running against in-memory data structures."
- Kind: practitioner book.
- Numbers: database about 50 times slower than in-memory (the author's figure, method not stated); a dozen tests with a 2-second delay take "almost half a minute", against "several hundred" normal tests per second; the fix for an asynchronous test is to test the logic synchronously through a Humble Object (F25); the fix for too many tests is a subset suite before every commit; a Shared Fixture as the cure for slowness "almost always results in other problems including Erratic Tests".
- Strength: moderate for the causes; weak for the 50 times figure, which has no stated measurement.
- Contradicted by: none found.

### F14 — Luo et al.: asynchronous waits are the top cause of flaky tests, and sleeps make tests slow because developers overestimate them

In the first large study of flaky tests, asynchronous waits are the largest root-cause category, a third of them enforce ordering with a time delay, sleep-based fixes only lower the failure chance, and bounded `waitFor` fixes remove it while returning early.

- Source: Qingzhou Luo, Farah Hariri, Lamyaa Eloussi, Darko Marinov, "An Empirical Analysis of Flaky Tests", FSE 2014, https://mir.cs.illinois.edu/marinov/publications/LuoETAL14FlakyTestsAnalysis.pdf — Table 1 (F.1, F.4, F.8), § 3.1.1 "Async Wait", § 5 fix strategies.
- Quote: "For that reason, developers tend to over-estimate the time needed in sleep calls, which makes the tests rather inefficient, because most of the time, the event can finish way before the time bound (and yet occasionally it does not finish before the time bound, thus intermittently failing the test)."
- Kind: observational study (commit mining).
- Numbers: 201 commits likely fixing flaky tests in 51 Apache projects; root causes classified for 161: Async Wait 74 (45%), Concurrency 32 (20%), Test Order Dependency 19 (12%); 34% of Async Wait tests use a simple call with a time delay to enforce ordering; of the 74 Async Wait fixes, 42 (57%) use `waitFor`, 36% of those replacing a sleep, and 20 (27%) use `sleep`, 60% of those lengthening an existing sleep; average wait bound 13.04 s for `waitFor` against 1.52 s for `sleep`; 78% of flaky tests are flaky from their first version.
- Strength: strong — a large manual classification, replicated in later studies the prior note records (Romano et al. ICSE 2021: async wait in 106 of 235 UI flaky tests; Lam et al. ICSE 2020).
- Contradicted by: none found; Gruber et al. ICST 2021 (from prior note) finds order dependence, not async wait, dominant in Python.

### F15 — Go synctest: with real time a test cannot be both fast and reliable; a fake clock in a bubble removes the trade

The Go team's introduction of `testing/synctest` states the dilemma of real-time waits in tests and replaces real time with a fake clock that advances only when every goroutine in the bubble is blocked.

- Source: Damien Neil, "Testing concurrent code with testing/synctest", The Go Blog, 19 February 2025, https://go.dev/blog/synctest — § "Testing concurrent programs is difficult" and § "Testing time".
- Quote: "This test is slow: 10 milliseconds isn’t a lot of time, but it adds up over many tests. This test is also flaky: 10 milliseconds is a long time on a fast computer, but it isn’t unusual to see pauses lasting several seconds on shared and overloaded CI systems."
- Kind: tool documentation (language team).
- Numbers: none measured; a worked example with a 10 ms wait and a 5-second `context.WithTimeout` tested without waiting; the package was experimental in Go 1.24 behind `GOEXPERIMENT=synctest`.
- Strength: moderate — a precise statement of the mechanism by the runtime's authors, with worked examples and no measurement.
- Contradicted by: none found; SEG and Luo (F12, F14) prefer bounded polling, which stays reliable but still spends real time.

### F16 — Silva et al.: nearly half of flaky tests change failure rate with the CPU and memory available

Flaky-test failures depend on the computing resources available, because CPU contention violates tests' implicit assumptions about how long asynchronous operations take.

- Source: Denini Silva, Martin Gruber, Satyajit Gokhale, Ellen Arteca, Alexi Turcotte, Marcelo d'Amorim, Wing Lam, Stefan Winter, Jonathan Bell, "The Effects of Computational Resources on Flaky Tests", arXiv 2310.12132 v1, 2023 (published in IEEE TSE 2024, DOI 10.1109/TSE.2024.3462251, that version not opened), https://arxiv.org/pdf/2310.12132 — abstract and § I.
- Quote: "We find that 46.5% of the flaky tests in our dataset are RAFTs, indicating that a substantial proportion of flaky-test failures can be avoided by adjusting the resources available when running tests."
- Kind: observational study with controlled resource configurations.
- Numbers: 52 projects in Java, JavaScript and Python; 27 resource configurations; 283 of 608 flaky tests are resource-affected; the introduction names CPU contention in "a multiprocessing multi-tenant setting" as the cause that breaks implicit latency assumptions; constrained resources expose more flaky failures cheaply.
- Strength: strong — multi-language, many configurations, a statistical definition of the effect.
- Contradicted by: none found.

### F17 — Larger tests are flakier at Google: 0.5% small, 1.6% medium, 14% large (from prior note)

The flake rate rises with test size, measured by binary size and RAM.

- Source (from prior note, not reopened): Jeff Listfield, "Where do our flaky tests come from?", Google Testing Blog, 17 April 2017, recorded in `research/software-craft/larger-tests-integration-and-end-to-end.md` line 156.
- Quote (as recorded there): "Over the course of a week, 0.5% of our small tests were flaky, 1.6% of our medium tests were flaky, and 14% of our large tests were flaky"
- Kind: industrial measurement (correlational).
- Numbers: about 4.2 million tests; r² 0.82 for binary size and 0.76 for RAM against flakiness; WebDriver and emulator tests 10–25% flaky (all as recorded in the prior note).
- Strength: moderate — Google scale, but correlational and with self-assigned size labels.
- Contradicted by: none found.

### F18 — Bell and Kaiser: process start-up per test multiplies suite time, worst for fast tests

Isolating each test in its own JVM costs far more than the tests themselves when tests are fast.

- Source: Jonathan Bell, Gail Kaiser, "Unit Test Virtualization with VMVM", ICSE 2014, DOI 10.1145/2568225.2568248, https://jonbell.net/publications/vmvm — § "MQ3: The Overhead of Test Isolation", Table 3.
- Quote: "In general, in test suites that have very fast tests (such as upm), the testing time can be easily dominated by setup and teardown time to create new processes."
- Kind: controlled measurement.
- Numbers: 20 Java projects, each run once in one process and once with one process per test, on a 4-core 2.66 GHz Xeon, 8 GB, Java 1.7; isolation overhead 618% on average, 4,153% for `upm` (tests of about 0.15 s), 3% for Bristlecone (tests of about 20 s); VMVM's in-process isolation cut suite time by up to 97%, 62% on average.
- Strength: strong for the mechanism; the absolute figures belong to a 2014 JVM and machine.
- Contradicted by: none found.

### F19 — Vitest: a DOM environment costs 90–500 ms per file, and per-file isolation multiplies it

Vitest's performance guide reports that creating a jsdom or happy-dom environment is often the largest cost of a DOM-heavy run, paid once per file under the default isolation.

- Source: Vitest docs, "Improving Performance", § "Test Isolation" and § "Test Environments", `docs/guide/improving-performance.md`, https://github.com/vitest-dev/vitest.
- Quote: "DOM environments are expensive to create: `jsdom` costs roughly 200-500ms per import and `happy-dom` roughly 90-200ms, plus the time to construct the window. With an isolating pool (the default), that cost is paid for every test file, because every file gets a fresh worker."
- Kind: tool documentation.
- Numbers: jsdom 200–500 ms, happy-dom 90–200 ms per import; isolation "greatly increases test times"; `isolate: false` or `vmThreads` create the environment once per worker, at the price that tests "must not depend on a clean `window` or module state".
- Strength: moderate — the maintainers' figures, with no method stated.
- Contradicted by: none found.

### F20 — JavaScript fake timers replace setTimeout and friends so a test controls the passage of time

Jest and `@sinonjs/fake-timers` swap the timer functions and `Date` for a clock the test advances, so scheduled work runs without waiting.

- Source: Jest docs, "Timer Mocks", `docs/TimerMocks.md`, https://github.com/jestjs/jest; `@sinonjs/fake-timers` README, https://github.com/sinonjs/fake-timers.
- Quote: "The native timer functions (i.e., `setTimeout()`, `setInterval()`, `clearTimeout()`, `clearInterval()`) are less than ideal for a testing environment since they depend on real time to elapse." (Jest)
- Kind: tool documentation.
- Numbers: none; Sinon fakes `setTimeout`, `setInterval`, `setImmediate`, `requestAnimationFrame`, `requestIdleCallback`, `scheduler.postTask`, `Date`, `performance`, `nextTick` and `process.hrtime`, for use "where you want the scheduling semantics, but don't want to actually wait".
- Strength: strong as a mechanism and its stated purpose.
- Contradicted by: none found.

### F21 — Reactor: StepVerifier.withVirtualTime runs a day-long delay without the day

Reactor's test kit swaps the default scheduler for a virtual-time scheduler, so time-based operators are tested without their real duration, provided the publisher is created after the swap.

- Source: Reactor reference guide, "Testing", § "Manipulating Time", `docs/modules/ROOT/pages/testing.adoc`, https://github.com/reactor/reactor-core.
- Quote: "You can use `StepVerifier` with time-based operators to avoid long run times for corresponding tests. You can do so through the `StepVerifier.withVirtualTime` builder."
- Kind: tool documentation.
- Numbers: example `Mono.delay(Duration.ofDays(1))`; `thenAwait` and `expectNoEvent` pause the thread in classic mode and advance the virtual clock in virtual mode; the `Flux` must be instantiated inside the supplier, "Otherwise, virtual time is not guaranteed."
- Strength: strong as a mechanism.
- Contradicted by: none found.

### F22 — The clock is a dependency: inject it, because global time mocking is partial or slow

The JDK names passing a `Clock` into code as best practice for testability; Python's wall-clock mockers cover only some time sources, and freezegun's patching cost grows with the number of loaded modules.

- Source: Java SE 21 API, `java.time.Clock`, class description, https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/Clock.html; time-machine docs, `docs/comparison.rst` § "freezegun" and `docs/usage.rst` § "Mocked functions", https://github.com/adamchainz/time-machine.
- Quote: "Best practice for applications is to pass a Clock into any method that requires the current instant and time-zone." (Java SE) "In large projects, this can take several seconds, an impractical overhead for an individual test." (time-machine on freezegun)
- Kind: tool documentation.
- Numbers: freezegun's mocking time is "proportional to the number of loaded modules"; time-machine mocks `datetime.now`, `time.time`, `time.gmtime`, `time.localtime` and `clock_gettime` for `CLOCK_REALTIME` only; its list names neither `time.sleep` nor a monotonic clock, so code that sleeps or measures elapsed time still needs an injected clock or a virtual-time runtime.
- Strength: moderate — authoritative documentation; the freezegun cost is a competitor's statement.
- Contradicted by: none found.

### F23 — A real browser can run on a controlled clock: Playwright's page clock and Chrome's virtual time

Playwright overrides the page's timers, `Date` and `performance` so a test fast-forwards time, and the Chrome DevTools Protocol can replace real time for all frames with a synthetic source.

- Source: Playwright docs, "Clock", `docs/src/clock.md`, https://github.com/microsoft/playwright; Chrome DevTools Protocol, domain Emulation, command `setVirtualTimePolicy` (experimental), `pdl/domains/Emulation.pdl`, https://github.com/ChromeDevTools/devtools-protocol.
- Quote: "Utilizing [Clock] functionality allows developers to manipulate and control time within tests, enabling the precise validation of features such as rendering time, timeouts, scheduled tasks without the delays and variability of real-time execution." (Playwright)
- Kind: tool documentation.
- Numbers: Playwright overrides `Date`, `Temporal.Now`, `setTimeout`, `setInterval`, `requestAnimationFrame`, `requestIdleCallback`, `performance` and `Event.timeStamp`, and `install` must precede every other clock call; its list names no media element. CDP `setVirtualTimePolicy` "Turns on virtual time for all frames (replacing real-time with a synthetic time source)" with policies `advance`, `pause`, `pauseIfNetworkFetchesPending` and a budget in virtual milliseconds. I have not verified whether either clock governs media playback position.
- Strength: moderate — documented mechanisms; the CDP command is marked experimental.
- Contradicted by: none found.

### F24 — Humble Object: move logic out of hard-to-test framework, UI and asynchronous code into synchronously tested code

Meszaros's Humble Object extracts all logic from a component coupled to a framework or running asynchronously (threads, processes, web servers, user interfaces) into a component tested by synchronous calls, leaving a thin adapter that is often left untested.

- Source: Gerard Meszaros, "Humble Object", xunitpatterns.com, draft of xUnit Test Patterns (p. 695), http://xunitpatterns.com/Humble%20Object.html — § "How It Works".
- Quote: "We extract all the logic from the hard-to-test component into a component that is testable via synchronous tests. [...] The Humble Object code is typically so simple that we often don't bother writing tests for it because it can be quite difficult to set up the environment need to run it."
- Kind: practitioner book (pattern catalogue).
- Numbers: none.
- Strength: moderate — an established pattern with no measured comparison.
- Contradicted by: none found.

### F25 — jsdom implements neither media playback, layout nor navigation

A DOM emulator cannot stand in for a browser's media pipeline: jsdom's `HTMLMediaElement` reports `load`, `play` and `pause` as not implemented, and layout and navigation are outside its scope.

- Source: jsdom README, § "Unimplemented parts of the web platform", https://github.com/jsdom/jsdom/blob/main/README.md; jsdom source `lib/jsdom/living/nodes/HTMLMediaElement-impl.js`, lines 106–116.
- Quote: "Beyond just features that we haven't gotten to yet, there are two major features that are currently outside the scope of jsdom." [Navigation and Layout] Source line 113: `notImplementedMethod(this._ownerDocument._defaultView, "HTMLMediaElement", "play");`
- Kind: tool documentation and source code.
- Numbers: layout-related properties return zeros; a virtual screen of 1024 × 768 CSS pixels.
- Strength: strong — read from the implementation.
- Contradicted by: none found.

### F26 — Beck, Test Desiderata: predictive tests are slower, and composition can recover both

Kent Beck lists "Fast" among the properties that make tests valuable and names its conflict with "Predictive": tests closer to production run slower, and composing separately tested dimensions can make tests both faster and more predictive.

- Source: Kent Beck, "Test Desiderata", https://testdesiderata.com/.
- Quote: "Some properties interfere with each other. Making tests more predictive of production behavior makes them slower."
- Kind: practitioner.
- Numbers: none; twelve properties, including "Isolated — tests should return the same results regardless of the order in which they are run."
- Strength: weak — a property list without evidence, useful as the statement of the trade-off.
- Contradicted by: none found.

### F27 — pytest-xdist, Jest and Vitest run test files in parallel processes by default or on one flag, and shared set-up runs once per worker

Parallel runners in Python and JavaScript start one worker per core; session-wide set-up runs once in each worker, not once per run, and in-file concurrency helps only tests that wait.

- Source: pytest-xdist docs, `docs/distribution.rst` and `docs/how-to.rst` § "Making session-scoped fixtures execute only once", https://github.com/pytest-dev/pytest-xdist; Jest docs, Configuration, `maxWorkers`; Vitest docs, "Parallelism", `docs/guide/parallelism.md`.
- Quote: "``pytest-xdist`` is designed so that each worker process will perform its own collection and execute a subset of all tests. This means that tests in different processes requesting a high-level scoped fixture (for example ``session``) will execute the fixture code more than once, which breaks expectations and might be undesired in certain situations." (xdist)
- Kind: tool documentation.
- Numbers: `pytest -n auto` uses one process per physical core and needs the same collection order in every worker; Jest's `maxWorkers` defaults to cores minus one, half the cores in watch mode; Vitest: "For most projects, file parallelism is the single biggest factor in test suite speed", while `test.concurrent` "only speeds things up when your tests spend time _waiting_"; Vitest suggests turning file parallelism off when tests share an external resource such as a database.
- Strength: strong as tool facts; no measured speed-ups are given.
- Contradicted by: none found.

### F28 — JUnit and Go make shared process state an explicit barrier to parallel execution

JUnit runs tests sequentially unless parallel execution is enabled, and serialises tests that declare a shared resource; Go panics when a parallel test changes the environment or working directory.

- Source: JUnit User Guide, "Parallel Execution", § "Synchronization", `documentation/modules/ROOT/pages/writing-tests/parallel-execution.adoc`, https://github.com/junit-team/junit-framework; Go `src/testing/testing.go`, `parallelConflict` and `(*T).Parallel`, and `src/cmd/go/alldocs.go` flag `-parallel`, https://github.com/golang/go.
- Quote: "If the tests in the following example were run in parallel _without_ the use of `{ResourceLock}`, they would be _flaky_. Sometimes they would pass, and at other times they would fail due to the inherent race condition of writing and then reading the same JVM System Property." (JUnit)
- Kind: tool documentation and source code.
- Numbers: JUnit predefined resources `SYSTEM_PROPERTIES`, `SYSTEM_OUT`, `SYSTEM_ERR`, `LOCALE`, `TIME_ZONE`, `READ` and `READ_WRITE` modes, `@Isolated` for classes that must run alone; Go's conflict list is "t.Setenv", "t.Chdir" and "cryptotest.SetGlobalRandom", `-parallel` defaults to `GOMAXPROCS`, and `go test` panics a binary after 10 minutes by default.
- Strength: strong as tool facts.
- Contradicted by: none found.

### F29 — Projects rarely parallelise costly suites, mainly from concurrency concerns, and many suites are unsafe to parallelise (abstracts only)

Studies of Java and C projects find parallel test execution underused, held back by fear of concurrency problems, and unsafe for most of the C suites analysed, though fast where it is safe.

- Source: Jeanderson Candido, Luis Melo, Marcelo d'Amorim, "Test suite parallelization in open-source projects: A study on its usage and impact", ASE 2017, DOI 10.1109/ASE.2017.8115695 (abstract only, via OpenAlex); Oliver Schwahn, Nicolas Coppik, Stefan Winter, Neeraj Suri, "Assessing the state and improving the art of parallel testing for C", ISSTA 2019, DOI 10.1145/3293882.3330573 (abstract only, via OpenAlex).
- Quote: "Considering a set of 468 popular Java projects we analyzed, we found that 24% of the projects contain costly test suites but parallelization features still seem underutilized in practice - only 19.1% of costly projects use parallelization. The main reported reason for adoption resistance was the concern to deal with concurrency issues." (Candido et al.)
- Kind: observational study and measurement.
- Numbers: Candido: 468 Java projects, 24% with costly suites, 19.1% of those parallelised; developers "prefer high predictability than high performance". Schwahn: 9 C projects, "most of them cannot safely execute tests in parallel due to unsafe test code or unsafe usage of shared variables or files", parallel execution "shows a significant acceleration over sequential execution for most projects", multi-threading "rarely outperforms multi-processing". I did not open the speed-up figures themselves.
- Strength: moderate — peer-reviewed, read in abstract only.
- Contradicted by: none found.

### F30 — Jaspan and Green (Google): builds a few seconds faster changed behaviour, and no latency threshold was found (relayed)

At Google, a blind experiment that gave 15% of developers slightly faster builds produced more builds, more code and faster small and medium changes after three months, and log analysis found no build-latency threshold below which developers stay on task.

- Source: Ciera Jaspan, Collin Green, "Developer Productivity for Humans, Part 4: Build Latency, Predictability, and Developer Productivity", IEEE Software 40(4), 2023, DOI 10.1109/MS.2023.3275268. Abstract opened at https://research.google/pubs/developer-productivity-for-humans-part-4-build-latency-predictability-and-developer-productivity/; the paper was not opened. Its conclusion is relayed verbatim by EngFlow (https://blog.engflow.com/2025/04/07/not-all-builds-are-made-equal-using-priorities-to-expedite-remote-execution-of-the-builds-and-tests-that-matter-most/) and its figures by Abi Noda, "Build Times and Developer Productivity", DX newsletter (https://newsletter.getdx.com/p/build-times-and-developer-productivity).
- Quote (relayed by EngFlow): "Through experimentation, we’ve confirmed that even moderate improvements to build latency result in changes to developer behavior that indicate greater productivity: more builds, more lines of code written, and faster completion times for small/medium changes."
- Kind: controlled field experiment and log analysis (industrial), relayed.
- Numbers (DX relay): 15% of developers on upgraded build machines, 85% control; median improvement "just a few seconds"; no behavioural change in months one and two; in month three about one more build and 24 more lines per week, small and medium changes 11% faster in active time and 14% in wall-clock time; self-reported productivity, velocity and satisfaction higher, statistically significant; the effect held over two further months; the authors "did not discover a specific magic number".
- Strength: moderate — a blind experiment at scale, but read through relays, and it measures build latency, not test latency.
- Contradicted by: F7 and F11, which posit a 10-second threshold.

### F31 — Saff and Ernst: continuous background testing tripled on-time completion in a controlled experiment

Students who had their tests run continuously in the background while editing were three times as likely to finish an assignment by the deadline, with no change in time worked.

- Source: David Saff, Michael D. Ernst, "An experimental evaluation of continuous testing during development", ISSTA 2004, DOI 10.1145/1007512.1007523, https://homes.cs.washington.edu/~mernst/pubs/ct-user-study-issta2004.pdf — abstract and § 3 (participants).
- Quote: "The experiment indicates that the tool has a statistically significant effect on success in completing a programming task, but no such effect on time worked. Participants using continuous testing were three times more likely to complete the task before the deadline than those without."
- Kind: controlled experiment.
- Numbers: MIT 6.170 students; 22 participants for the first task, 17 for the second; continuous compilation doubled completion; every student "could run the tests in five seconds with a single keypress", so the effect came from asynchronous feedback, not from a faster suite.
- Strength: moderate — randomised, but small and on students.
- Contradicted by: none found.

### F32 — Saff and Ernst: the longer a regression goes unnoticed, the longer it takes to fix (one developer)

In one developer's recorded work, the time a regression stayed unnoticed correlated with the time to fix it, and waiting for tests plus late discovery cost 10–15% of development time.

- Source: David Saff, Michael D. Ernst, "Reducing wasted development time via continuous testing", ISSRE 2003, https://homes.cs.washington.edu/~mernst/pubs/wasted-time-issre2003.pdf — abstract, § 4.3, § 5.1.
- Quote: "User studies on real development projects indicate that these two sources of wasted time account for 10–15% of development time."
- Kind: observational case study with a model.
- Numbers: one developer, a Perl and a Java dataset; positive correlation between "ignorance time" and fix time at over 95% confidence, sub-linear; the developer ran the Perl suite every 5 minutes and the Java suite every 11; modelled savings: test ordering 4–41%, run frequency 31–82%, continuous testing 92–98%.
- Strength: weak — n = 1, savings are model predictions.
- Contradicted by: none found.

### F33 — Beller et al.: the median IDE test run takes about half a second in Eclipse and IntelliJ, and duration does not predict how often developers run tests

In a field study of 2,443 engineers, most test runs in the IDE were short, developers ran a small selection of tests, and the duration of tests showed no relation to how often they were run.

- Source: Moritz Beller, Georgios Gousios, Annibale Panichella, Sebastian Proksch, Sven Amann, Andy Zaidman, "Developer Testing in the IDE: Patterns, Beliefs, and Behavior", IEEE TSE (accepted 2017, DOI 10.1109/TSE.2017.2776152), https://inventitech.com/assets/publications/2017_beller_gousios_panichella_amann_proksch_zaidman_developer_testing_in_the_ide_patterns_beliefs_and_behavior.pdf — § 5.2 RQ2.1–RQ2.2, § 6.2.
- Quote: "We could generally not observe a relation between the test duration and their execution frequency. The reason for this could be that there is little difference between a test that takes 0.1 seconds and one that takes 5 seconds in practice."
- Kind: observational field study.
- Numbers: 2,443 engineers over 2.5 years in four IDEs; median run time Eclipse 0.42 s, IntelliJ 0.47 s, Android Studio 1.8 s, Visual Studio 10.9 s; 75th percentile 2.17–3.95 s outside Visual Studio (163 s); runs over one minute 8.4%; developers usually run under 1% of their tests, most often one test; 12% of tests behave flakily.
- Strength: strong — large, long, multi-IDE field data; the range observed is mostly under 5 s, so it says nothing about minute-long suites.
- Contradicted by: F6 (SEG: a slower suite runs less often) and F13 (Meszaros: slow tests are not run on every change), outside the short range Beller observed.

### F34 — Hilton et al.: ten minutes is the most common maximum acceptable CI build, and most developers have worked to cut build time

Surveyed developers most often named 10 minutes as the longest acceptable CI build, and long builds rank second among CI barriers.

- Source: Michael Hilton, Nicholas Nelson, Timothy Tunnell, Darko Marinov, Danny Dig, "Trade-Offs in Continuous Integration: Assurance, Security, and Flexibility", ESEC/FSE 2017, https://mir.cs.illinois.edu/marinov/publications/HiltonETAL17TradeOffsInCI.pdf — § 4.1, B2 "Overly long build times", Table 2.
- Quote: "When we asked our Broad Survey participants what is the maximum acceptable time for a CI build to take, the most common answer was also 10 minutes, as shown in Figure 1."
- Kind: survey with interviews.
- Numbers: 16 interviews; Focused Survey 51 Pivotal developers (17.3% response); Broad Survey 523 complete responses, recruited on social media; overly long builds a top-three barrier for 38% (broad) and 50% (focused); 78% (broad) and 96% (focused) had actively worked to reduce build time.
- Strength: moderate — two samples and interviews, but the broad sample is self-selected.
- Contradicted by: the paper itself reports that focused-survey respondents chose "varies by project" most often.

### F35 — SEG ch. 23: at Google only fast, reliable tests run before submit, and the average wait to submit is about 11 minutes

Google runs a fast subset before submit and the rest after, and reports that smaller changes trigger fewer tests and wait less.

- Source: Rachel Tannenbaum, "Continuous Integration", ch. 23 of Software Engineering at Google, § "Presubmit versus post-submit", § "Presubmit optimization", § "Resource constraints", https://raw.githubusercontent.com/abseil/abseil.github.io/master/resources/swe-book/html/ch23.html.
- Quote: "Our general rule of thumb is: only fast, reliable ones. [...] In practice, the trade-off of allowing changes to be committed before verifying all tests has really paid off; the average wait time to submit a change is around 11 minutes, often run in the background."
- Kind: industrial practice report.
- Numbers: a change triggering 1,000 tests can wait "tens of minutes" longer than one triggering 100 on a busy day; in the Takeout case study, moving tests from after the nightly deploy to presubmit "prevented 95% of broken servers from bad configuration and reduced nightly deployment failures by 50%".
- Strength: moderate — Google's own figures without method detail.
- Contradicted by: none found.

### F36 — Parnin and Rugaber: after an interruption, coding resumes within a minute in only 10% of sessions (abstract only)

Resuming an interrupted programming task usually takes more than a minute, which is the cost a wait long enough to cause a task switch incurs.

- Source: Chris Parnin, Spencer Rugaber, "Resumption strategies for interrupted programming tasks", ICPC 2009, DOI 10.1109/ICPC.2009.5090030 (abstract only, via OpenAlex); journal version Software Quality Journal 19, 2011, not opened.
- Quote: "In our study, we find that only 10% of the programming sessions have coding activity start in less than a minute, only 7% of the programming sessions involve no navigation to other locations prior to editing, and find evidence of programmers seeking other sources of task context during task resumption."
- Kind: observational study (recorded sessions).
- Numbers: 10,000 recorded sessions of 85 programmers.
- Strength: moderate — large logged sample, read in abstract only; it measures resumption after interruption, not after a test wait.
- Contradicted by: none found.

## Candidate rules

1. A test waits on no real clock: it advances a fake or virtual clock that the code under test reads (fake timers, a virtual-time scheduler, a synctest bubble, an injected `Clock`, the page clock), and a diff that adds `sleep`, a `setTimeout`-based wait, `waitForTimeout` or any fixed-duration wait to a test is a finding (rests on F12, F13, F14, F15, F20, F21, F23).
2. Code under test that reads the current time or schedules a delay receives its clock or scheduler as a dependency, or runs inside a runtime that virtualises time, so a diff that adds a direct wall-clock read or a hard sleep to production code without that seam is a finding (rests on F15, F21, F22).
3. Where a test must wait for real asynchronous work that it cannot virtualise, it waits on the completion condition under an upper bound, so it returns as soon as the condition holds, and it carries the project's larger-test label (rests on F14, F15; the polling rule of SEG ch. 14 in the prior note).
4. Logic inside browser, media, thread or framework code lives in plain functions or a humble object that a synchronous test calls without starting a browser, a player or a thread, and the remaining adapter only delegates (rests on F24, F13, F25).
5. A test that starts a real browser, plays real media or lets real time pass is a single thin end-to-end check per user-visible path, carries the slow or large marker, and stays out of the per-change suite, because DOM emulators implement no media playback and larger tests flake more (rests on F25, F17, F26, F3, F5, F9).
6. A small test opens no network connection, database, file, subprocess, server or browser; a test that does carries the size label or marker the runner filters on (rests on F1, F3, F6, F12, F13).
7. In every test run each small test stays under a per-test threshold in milliseconds — Feathers marks 100 ms as slow, How Google Tests Software sets 100 ms as the small-test goal (relayed), Mocha flags 75 ms and Vitest 300 ms — and a test over it is reported with the mechanism that makes it slow (start-up, I/O, real wait, large fixture), not only its time (rests on F2, F4, F10, F7, F13).
8. The suite run after each change finishes within about ten seconds on the developer's machine (Seemann's figure from attention span, Bodart's as Fowler records it), and the commit build within ten minutes (the XP guideline in Fowler, the most common maximum in Hilton's survey); because Google found no latency threshold, a change that makes either run slower without need is a finding even inside those limits (rests on F7, F8, F9, F11, F30, F34).
9. The runner's slow-test report is switched on (`slowTestThreshold`, Mocha `--slow`, `pytest --durations`, Bazel `--test_verbose_timeout_warnings`), and a new entry in it is removed at its cause or moved to the slow tier before the change is accepted (rests on F5, F10, F13).
10. A declared test timeout is a kill limit set as tight as it can be without flaking, never the speed target, so a Bazel `small` test killed at 60 s is not thereby a fast test (rests on F5, F3).
11. Every test can run at the same time as any other: it creates its own temporary files, ports and data, and changes no process-global state (environment, working directory, system properties, time zone, locale, global random source) unless it declares the runner's lock (`@ResourceLock`, `@Isolated`; no `t.Parallel` beside `t.Setenv`), and the suite passes under the runner's parallel mode (`-n auto`, `t.Parallel`, JUnit parallel enabled) (rests on F1, F3, F27, F28, F29).
12. Expensive set-up — a process, server, browser or DOM environment — starts once per worker and is reset or kept immutable between tests, rather than started for each test, since start-up dominates fast tests (rests on F18, F19, F27, F13).
13. A test with any real-time bound still passes when the suite runs in parallel on a loaded or CPU-constrained machine, and a run with reduced CPU is the check that exposes it (rests on F16, F15).
14. The fast suite runs after every change before the next edit, ideally continuously in the background, and the slow tier runs at commit or in CI, where Google runs only fast, reliable tests before submit (rests on F31, F32, F35, F9, F33).

## Not opened

- Michael Feathers, Working Effectively with Legacy Code, ch. 2: the O'Reilly page answered "Access Denied", and the Pearson sample PDF holds only the table of contents. The 1/10-second sentence is relayed (F2).
- How Google Tests Software, Table 2.1 "Goals and Limits of Test Execution Time by Test Size": outside the publisher's sample; a full copy on docshare.tips was not used because it is not an authorised copy. The figures are relayed by Henrik Warne (F4).
- Jaspan and Green, IEEE Software 2023, full text: the Google Research page carries only the abstract. The DPE 2024 keynote slides (`dpe.org/wp-content/uploads/2024/06/Ciera-Jaspan-and-Collin-Green-Keynote-Google.pdf`) returned an HTML page instead of the PDF to curl and HTTP 404 to WebFetch. The figures are relayed by the DX newsletter (F30).
- Candido et al. ASE 2017 and its UFPE master's dissertation (`repositorio.ufpe.br/.../DISSERTAÇÃO Jeanderson Barros Cândido.pdf`): the download failed and WebFetch timed out; only the abstract was read. A search result attributes a 3.53× average speed-up to the dissertation, which I could not check.
- Schwahn et al. ISSTA 2019 (`ssg.lancs.ac.uk/wp-content/uploads/olli-assessing.pdf`): the download failed and WebFetch timed out; only the abstract was read.
- Parnin and Rugaber, Software Quality Journal 2011: Springer redirected to a login; only the ICPC 2009 abstract was read.
- Stack Overflow, "How slow is too slow for unit tests?" (question 2564457): Cloudflare challenge. The itecnote.com copy returned an empty body.
- Silva et al., TSE 2024 published version: not attempted beyond the DOI; the arXiv v1 was read instead (F16).
- Ghaleb, da Costa, Zou, "An empirical study of the long duration of continuous integration builds", EMSE 2019: OpenAlex holds no abstract, and the paper was not opened.
