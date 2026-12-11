# Q2 — Criteria for choosing the tests a change needs, and what not to test

## Answer

A change needs a test for each observable behaviour it adds or changes and for each failure path it introduces, run through the API its callers use, and no test for a detail that no caller can observe (F1, F3–F7, F17). The same sources exclude code without decision logic, private methods and implementation-detail classes reachable through a public API, the order of calls between the system's own classes, the framework's own behaviour as distinct from the project's use of it, logging and similar "arid" code, and, at a higher test level, edge cases that a lower-level test already checks (F8–F15, F29–F31). The best-supported test of sufficiency is fault-based: mutants (small artificial faults) were coupled with 73% of 357 real faults, and detecting them predicted detecting real faults independently of code coverage (F24). At Google, 70% of 1,502 high-priority bugs had an undetected mutant on a bug-introducing change that the tests already covered (F25). Coverage indicates only absence: five of 13 observed developers reached 100% coverage yet missed a boundary a test could have checked (F23), and every practitioner source rejects a project-wide coverage target, although Google recommends 90–99% coverage of each commit's changed lines (F26, F27). For logic driven by inputs, the syllabus criterion is one test per equivalence partition, invalid partitions included, plus tests at its boundary values; of two empirical studies, both read only through later authors' summaries, one favours boundary values and the other random testing (F19–F22). How deeply to test depends on risk (likelihood times impact, criticality, rate of change, complexity), but for risk-based selection I found only definitions and qualitative case studies, no measurement (F16, F27, F28). Across test levels the sources limit each higher-level test to what lower levels cannot reach (F29–F31), yet suites reduced while keeping the same coverage missed the faults of up to 52.2% of 1,478 real failed builds (F33). Surveyed practitioners contradict the trivial-code exclusion by endorsing "test even the simplest things" (F18), and two practitioners weight integration and browser tests above the pyramid (F10, F36). For the motivating case, a 2026 mining study found that coding agents touch tests and add mocks more often than other commit authors (F37).

## Findings

### F1 — A test's value is the product of four properties, so a test coupled to implementation details is worth nearly nothing

Khorikov defines a test's value as the product of four properties, each scored 0 to 1: protection against regressions, resistance to refactoring, fast feedback and maintainability. A test aimed at a private method scores close to zero on resistance to refactoring.
- **Source:** Vladimir Khorikov, "Unit testing private methods is not only about encapsulation", khorikov.org newsletter post, 2020-03-26, https://khorikov.org/posts/2020-03-26-private-methods-encapsulation/ (restates the book's ch. 4). The pillar definitions are also on the author's infographic, https://khorikov.org/files/infographic.pdf. That infographic defines resistance to refactoring as "The degree to which a test can sustain a refactoring of the underlying application code without turning red (failing)".
- **Quote:** "These four components, when multiplied together, determine the value of a test." … "By targeting your tests at private methods, you reduce the 2nd component (resistance to refactoring) to almost zero."
- **Kind:** practitioner book, read through the author's own blog and infographic. The ch. 4 body was not opened (see Not opened).
- **Numbers:** none; "Value estimate = [0..1] * [0..1] * [0..1] * [0..1]" is a heuristic, not a measurement.
- **Strength:** weak. It is a formulation; the multiplicative form is asserted, not measured.
- **Contradicted by:** none found on the formula itself. F18 contradicts it in effect: practitioners endorse low-value tests of simple code.

### F2 — Tests are code with an upkeep cost; only tests whose value exceeds that cost belong in the suite

Khorikov lists the cost of a test: refactoring the test when the code is refactored, running it on each change, handling its false alarms, and reading it. A test can have negative net value.
- **Source:** Vladimir Khorikov, *Unit Testing: Principles, Practices, and Patterns*, Manning 2020, ch. 1, from the excerpt PDF the author hosts, https://enterprisecraftsmanship.com/files/Unit-Testing-Chapter-1-Excerpt.pdf. Locators: §1.2.1 "What makes a good or bad test?", p. 8; §1.4.3, p. 17.
- **Quote:** "It’s easy to create tests whose net value is close to zero or even is negative due to high maintenance costs." … "It’s also crucial to keep in the suite only the tests whose value exceeds their upkeep costs by a good margin."
- **Kind:** practitioner book.
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:** F18. Respondents defending the hypothesis "Test even the simplest things" were quoted: "Even write the stupid test because sometimes it is the one that will find the very stupid bugs."

### F3 — Observable behaviour is what serves a client's goal; calls between the system's own classes are implementation details

Khorikov's definitions:
- Behaviour is observable when it connects to the goals of a client or end user.
- Calls between the system's own classes are implementation details.
- Communication with an "unmanaged" out-of-process dependency is part of observable behaviour. Such a dependency, for example SMTP or a message bus, is one that other applications can also see.
- Only unmanaged dependencies should be mocked. The application's own database is a managed dependency and is used for real.
- A bug in a private method that never shows through a public method is "not a bug".
- **Source:** Vladimir Khorikov, "When to Mock", enterprisecraftsmanship.com, 2020-04-15, https://enterprisecraftsmanship.com/posts/when-to-mock/. The quoted passages are in the sections on intra-system versus inter-system communication and on managed versus unmanaged dependencies. Also khorikov.org posts of 2019-11-11 ("People behavior and unit testing") and 2020-10-12 ("Should you fix bugs in private methods if they cancel each other out?").
- **Quote:** "Intra-system communications are implementation details because the collaborations your domain classes go through in order to perform an operation are not part of their observable behavior." … "Only unmanaged dependencies should be replaced with mocks."
- **Kind:** practitioner (the author restating his book's ch. 5 and ch. 8).
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:** Google's Testing on the Toilet post "Test Behavior, Not Implementation" (Andrew Trenk, 2013-08-05, https://testing.googleblog.com/2013/08/testing-on-toilet-test-behavior-not.html) allows exceptions: "There are many cases where you do want to test implementation details (e.g. you want to ensure that your implementation reads from a cache instead of from a datastore), but this should be less common since in most cases your tests should be independent of your implementation." Khorikov names the London (mockist) school as the opposing practice.

### F4 — Software Engineering at Google: a written test should change only when the requirements change

Software Engineering at Google (SEG) sorts changes into four kinds:
- A pure refactoring changes no test.
- A new feature adds tests for its new behaviours only.
- A bug fix adds the missing test case.
- Only a behaviour change edits existing tests.
- **Source:** Erik Kuefler, ch. 12 "Unit Testing", in Winters, Manshreck, Wright (eds.), *Software Engineering at Google*, O'Reilly 2020, online edition https://abseil.io/resources/swe-book/html/ch12.html. Locator: "Preventing Brittle Tests › Strive for Unchanging Tests".
- **Quote:** "Therefore, the ideal test is unchanging: after it’s written, it never needs to change unless the requirements of the system under test change." … "Fixing a bug is much like adding a new feature: the presence of the bug suggests that a case was missing from the initial test suite, and the bug fix should include that missing test case."
- **Kind:** practitioner book drawn from Google's experience. It reports no measurement.
- **Numbers:** none.
- **Strength:** weak. It is a formulation; F34 gives indirect observational support.
- **Contradicted by:** none found.

### F5 — Test through the public API; a helper class is tested through the classes that use it, and test state rather than interactions

SEG's rules of thumb for drawing a unit's boundary:
- A helper class that supports one or two classes is not a unit of its own.
- A class anyone may use is tested directly.
- A shared support library is tested directly, even though this duplicates coverage.

SEG also prefers state checks over interaction checks, and real objects over mocks when the real ones are fast and deterministic.
- **Source:** SEG ch. 12 (as F4). Locators: "Test via Public APIs"; "Test State, Not Interactions".
- **Quote:** "If tests work the same way as the system’s users, by definition, change that breaks a test might also break a user." … "If a method or class exists only to support one or two other classes (i.e., it is a "helper class"), it probably shouldn’t be considered its own unit, and its functionality should be tested through those classes instead of directly."
- **Kind:** practitioner book.
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:**
  - Kent Beck, "Additional Testing After Refactoring", 2025-01-20 (F32). After extracting parts he writes tests for them: "Some folks would say not to bother writing the sub-element tests. I disagree."
  - Vocke (F12) suggests "one test class per production class" as a starting rule of thumb.

### F6 — Test behaviours, not methods

SEG says to write a test for each behaviour rather than for each method. A behaviour is a guarantee about how the system responds to inputs in a given state. Methods and behaviours map many-to-many.
- **Source:** SEG ch. 12 (as F4). Locator: "Test Behaviors, Not Methods".
- **Quote:** "There’s a better way: rather than writing a test for each method, write a test for each behavior. A behavior is any guarantee that a system makes about how it will respond to a series of inputs while in a particular state."
- **Kind:** practitioner book.
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:** none found on the principle. Vocke's rule of thumb of one test class per production class (F12) organises tests by structure instead.

### F7 — Beck's Test Desiderata: twelve properties to trade against each other, two of which are "Behavioral" and "Structure-insensitive"

Beck lists twelve desirable properties of tests. Four bear directly on choosing tests:
- **Behavioral:** the result changes when the behaviour changes.
- **Structure-insensitive:** the result does not change when only the structure changes.
- **Writable:** cheap relative to the code under test.
- **Predictive:** passing means the code is fit for production.

Beck presents the properties as sliders to trade against each other, not as all-mandatory.
- **Source:** Kent Beck, "Test Desiderata", https://testdesiderata.com/ (the list of properties). Kent Beck, "Desirable Unit Tests", newsletter.kentbeck.com, 2022-01-20, https://newsletter.kentbeck.com/p/desirable-unit-tests.
- **Quote:** "Behavioral — tests should be sensitive to changes in the behavior of the code under test." … "Structure-insensitive — tests should not change their result if the structure of the code changes."
- **Kind:** practitioner.
- **Numbers:** 12 properties. The 2022 post: "You can think of them as sliders—more of this, sometimes less of that."
- **Strength:** weak. It is a formulation. The line "No property should be given up without receiving a property of greater value in return" I saw only as a quote on the Samman Coaching page (https://sammancoaching.org/learning_hours/test_design/test_desiderata.html), because the Medium original returned 403.
- **Contradicted by:** none found.

### F8 — A "change-detector" test restates the implementation and has negative value

A test that mirrors the code, for example by verifying that internal parts are called in order, breaks on any change. Meanwhile it verifies no behaviour, so it should be rewritten or deleted.
- **Source:** Alex Eagle, "Testing on the Toilet: Change-Detector Tests Considered Harmful", Google Testing Blog, 2015-01-27, https://testing.googleblog.com/2015/01/testing-on-toilet-change-detector-tests.html.
- **Quote:** "Change detectors provide negative value, since the tests do not catch any defects, and the added maintenance cost slows down development. These tests should be re-written or deleted."
- **Kind:** practitioner (Google's internal guidance series).
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:** a reader comment on the post argues that in service-oriented code, tests that check call patterns are sometimes the fastest route to confidence. This is a comment, not an authored position.

### F9 — "Overspecified Software" (Meszaros): a test that states how the code works rather than what it achieves is fragile

Meszaros names this smell "Overspecified Software" and counts it among the causes of "Fragile Test". It typically comes from heavy use of mock objects across layers. The remedy he gives is "Use the Front Door First".
- **Source:** Gerard Meszaros, *xUnit Test Patterns*, online at http://xunitpatterns.com/Fragile%20Test.html. Locator: "Fragile Test › Cause: Overspecified Software".
- **Quote:** "The main issues is that the tests describe how the software should do something, not what it should achieve. That is, the tests will only pass if the software is implemented a particular way."
- **Kind:** practitioner book (published online by the author).
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:** none found.

### F10 — Dodds: a test of implementation details breaks on refactoring and misses real breakage

Dodds defines implementation details as what a code's users neither use, see nor know about. He calls 100% coverage mandates harmful, because they push tests onto code without logic.
- **Source:** Kent C. Dodds, "Testing Implementation Details", https://kentcdodds.com/blog/testing-implementation-details. Kent C. Dodds, "Write tests. Not too many. Mostly integration.", https://kentcdodds.com/blog/write-tests, section "Not too many." Publication dates are not verified; each page carries several dates.
- **Quote:** "Implementation details are things which users of your code will not typically use, see, or even know about." … "You really want to avoid testing implementation details because it doesn't give you very much confidence that your application is working and it slows you down when refactoring."
- **Kind:** practitioner blog.
- **Numbers:** "much beyond 70% (I made that number up... no science there)".
- **Strength:** weak. It is a formulation.
- **Contradicted by:** on the choice of level, the pyramid sources (F29, F31, SEG ch. 11) contradict him. He gives integration tests the most weight because "as you move up the pyramid, the confidence quotient of each form of testing increases".

### F11 — Khorikov's four types of code: unit-test the domain model and algorithms, skip trivial code, integration-test controllers, split overcomplicated code

Code is placed on two axes:
- complexity (decision points) or domain significance;
- number of collaborators.

The four resulting types get different treatment:
- **Domain model and algorithms:** unit-tested; the "best return on investment".
- **Trivial code**, such as parameterless constructors and one-line properties: not tested.
- **Controllers**, which coordinate collaborators: integration tests.
- **Overcomplicated code:** split into algorithms and controllers.
- **Source:** Khorikov's infographic (https://khorikov.org/files/infographic.pdf), panel "4 Types of Code". Vladimir Khorikov, "How to do painless TDD", enterprisecraftsmanship.com, 2015-07-06, https://enterprisecraftsmanship.com/posts/painless-tdd/. Book ch. 1 §1.4.2, p. 16, in the excerpt PDF.
- **Quote:** "From the remaining 3 types of code in your code base (domain model, trivial code, and controllers), you need to unit test only the domain-related code." (2015 post).
- **Kind:** practitioner. The book's ch. 7, where this is developed, was not opened beyond its liveBook introduction and section list.
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:**
  - F18: practitioners agree with "Test even the simplest things", average 3.89 on a 1–5 Likert scale.
  - F36 (DHH): extracting logic only to make it unit-testable is "test-induced design damage". DHH agrees that controllers get integration tests.

### F12 — Practical Test Pyramid: cover every non-trivial path through the public interface; skip trivial code and private methods

Vocke recommends testing the public interface: the happy path and the edge cases of every non-trivial code path. Tests should not mirror internal structure. Getters, setters and code without conditional logic get no tests. An urge to test a private method signals a class that should be split.
- **Source:** Ham Vocke, "The Practical Test Pyramid", martinfowler.com, 2018-02-26, https://martinfowler.com/articles/practical-test-pyramid.html. Locators: "Unit tests › What to Test?"; "But I Really Need to Test This Private Method".
- **Quote:** "You won't gain anything from testing simple getters or setters or other trivial implementations (e.g. without any conditional logic)." … "Private methods should generally be considered an implementation detail."
- **Kind:** practitioner.
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:**
  - F18: the survey's "simplest things" hypothesis.
  - F36: splitting a class only to test it is design damage.
  - F5 and F6: Vocke's "one test class per production class rule of thumb" organises tests by code structure, which those findings advise against.

### F13 — An implementation-detail class whose paths are all reachable through a public API probably needs no tests of its own

A public API can be called with any inputs, so it needs thorough testing. A class used only by one public class can be tested through that class. If it is tested directly, it needs less depth, because inputs that its caller never passes need no test.
- **Source:** Andrew Trenk, "Testing on the Toilet: Prefer Testing Public APIs Over Implementation-Detail Classes", Google Testing Blog, 2015-01-14, https://testing.googleblog.com/2015/01/testing-on-toilet-prefer-testing-public.html.
- **Quote:** "The answer is: it probably doesn’t need tests, since all paths can be tested through UserInfoService. The key distinction is that the class is an implementation detail, not a public API."
- **Kind:** practitioner (Google guidance).
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:**
  - The same post adds that testing such classes "is still useful in many cases, such as if the class is complex or if the tests would be difficult to write for the public API class".
  - Beck (F32) prefers tests of the extracted parts.

### F14 — Framework behaviour is not tested, but the project's own use of the framework gets one integration test

Spring Data implements the repository. Vocke still writes one database integration test, to check the project's custom query method and its wiring.
- **Source:** Vocke (as F12). Locator: "Integration Tests › Database Integration".
- **Quote:** "You might argue that this is testing the framework and something that I should avoid as it's not our code that we're testing. Still, I believe having at least one integration test here is crucial."
- **Kind:** practitioner.
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:** none found.

### F15 — At Google, developers initially judged 85% of reported mutants unproductive; mutants in "arid" code such as logging are suppressed

A mutant is "unproductive" when it is equivalent to the original program, or when a test written to catch it would not improve the suite. Google's examples:
- the initial capacity of a collection;
- logging statements;
- memory reservation.

A test written for such a mutant would be a change detector. Google's tool therefore skips "arid" syntax nodes, those whose mutants are unproductive, before mutating.
- **Source:** Goran Petrović, Marko Ivanković, Gordon Fraser, René Just, "Practical Mutation Testing at Scale: A view from Google", arXiv:2102.11378v2, 2021, https://arxiv.org/abs/2102.11378. Locators: §1 Introduction; §3 "Detecting Arid Nodes"; Appendix A.1.1 "Logging Frameworks".
- **Quote:** "To make matters worse, even when applying sampling techniques to substantially reduce the number of mutants, developers at Google initially classified 85% of reported mutants as unproductive. An unproductive mutant is either trivially equivalent to the original program or it is detectable, but adding a test for it would not improve the test suite [11]."
- **Kind:** industrial measurement.
- **Numbers:**
  - 85% of reported mutants were judged unproductive before filtering.
  - The setting covers more than 24,000 developers on more than 1,000 projects.
  - The appendix: "Logging statements are rarely tested outside of the code of the logging systems themselves."
- **Strength:** moderate. The data are large but come from one company, and usefulness was judged by the developers themselves.
- **Contradicted by:** none found.

### F16 — Beck: test as little as possible to reach a given confidence, and concentrate tests where you or your team actually make mistakes

Beck skips tests for kinds of mistakes he does not make, such as setting the wrong variables in a constructor. He is extra careful with complicated conditionals. On a team, he tests the code the team collectively tends to get wrong.
- **Source:** Kent Beck, answer 153565 to the Stack Overflow question 153234 "How deep are your unit tests?", 2008-09-30, https://stackoverflow.com/questions/153234/how-deep-are-your-unit-tests. I read it through the Stack Exchange API, because the page sits behind a Cloudflare check.
- **Quote:** "I get paid for code that works, not for tests, so my philosophy is to test as little as possible to reach a given level of confidence (I suspect this level of confidence is high compared to industry standards, but that could just be hubris). If I don't typically make a kind of mistake (like setting the wrong variables in a constructor), I don't test for it."
- **Kind:** practitioner statement.
- **Numbers:** none.
- **Strength:** weak. It is a formulation. Beck himself calls the state of understanding "immature" and says "experimentation seems in order".
- **Contradicted by:**
  - SEG's Beyoncé rule (F17), "test everything that you don’t want to break", sets the bar by what must not break rather than by minimal confidence.
  - F18: "test even the simplest things".

### F17 — The Beyoncé rule: test everything you don't want to break, failure handling included; a coverage bar becomes a ceiling

SEG ch. 11 answers "which behaviors or properties actually need to be tested?" with "everything that you don't want to break". This includes simulated failures, such as exceptions, RPC errors and latency. The same chapter warns that a coverage bar such as 80% becomes a ceiling, and recommends measuring coverage from small tests only.
- **Source:** Adam Bender, ch. 11 "Testing Overview", SEG (as F4), https://abseil.io/resources/swe-book/html/ch11.html. Locators: "The Beyoncé Rule"; sidebar "Testing for Failure"; "A Note on Code Coverage".
- **Quote:** "The straightforward answer is: test everything that you don’t want to break." … "In practice, what happens is that instead of treating 80% like a floor, engineers treat it like a ceiling."
- **Kind:** practitioner book.
- **Numbers:** the 80% example.
- **Strength:** weak. It is a formulation.
- **Contradicted by:** Beck's "test as little as possible" (F16) is a tension in emphasis rather than a direct contradiction, since both hinge on confidence.

### F18 — Survey of 261 practitioners: normal and exceptional flow, a test per fixed bug and boundary values rank highest; most also endorse testing "the simplest things"

Kochhar, Xia and Lo interviewed 21 practitioners and surveyed 261 about 29 hypotheses describing good test cases.
- **Source:** Pavneet Singh Kochhar, Xin Xia, David Lo, "Practitioners’ Views on Good Software Testing Practices", ICSE-SEIP 2019, author copy https://xin-xia.github.io/publication/icse194.pdf. Locators: Table of hypotheses; §III-A on hypotheses H3, H4, H15, H16, H23 and H24.
- **Quote:** "Almost all of our respondents strongly agree (140 respondents) or agree (107 respondents) that it is important for test cases to check both normal and exceptional flow." … "The majority of respondents agree that testing even the simplest things is valuable (average Likert score = 3.89)."
- **Kind:** survey.
- **Numbers (average Likert score, 1–5):**

| Hypothesis | Score |
|--|--|
| H3 normal and exceptional flow | 4.47 |
| H24 add a test for each fixed bug | 4.40 |
| H4 boundary value analysis | 4.24 |
| H16 requirement coverage over code coverage | 4.00 |
| H23 test even the simplest things | 3.89 (9.76% disagree, 18.36% neutral) |
| H15 tests that maximise coverage are long, hard to understand and brittle | 3.50 (54.25% agree) |

- **Strength:** moderate as a measure of what practitioners believe. It measures belief, not effect on defects.
- **Contradicted by:** H23 itself contradicts F2, F11, F12 and F16 on trivial code. Respondents' comments for H16 point the other way: "I don’t believe it is an effective use of time to test the most basic of code (getter/setter, etc...)".

### F19 — Equivalence partitioning: one test per partition is sufficient, invalid partitions included

The syllabus definition:
- A partition is a set of values the test object is expected to process the same way.
- Partitions can be found in inputs, outputs, configuration, internal values, time values and interface parameters.
- 100% coverage means each partition is exercised at least once.
- With several parameters, the simplest criterion is "Each Choice": each partition of each parameter at least once, without combinations.
- **Source:** ISTQB, *Certified Tester Foundation Level Syllabus* v4.0.1, 2024-09-15, https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf. Locator: §4.2.1 "Equivalence Partitioning", pp. 39–40.
- **Quote:** "The theory behind this technique is that if a test case, that tests one value from an equivalence partition, detects a defect, this defect should also be detected by test cases that test any other value from the same partition. Therefore, one test for each partition is sufficient."
- **Kind:** standard or syllabus.
- **Numbers:** coverage = partitions exercised ÷ partitions identified.
- **Strength:** weak as evidence; it is a definition. It is authoritative as a shared criterion. The syllabus warns that partitioning "should be done with care".
- **Contradicted by:** F22 (Hamlet and Taylor, relayed: random testing more effective than partition testing).

### F20 — Boundary value analysis: test each boundary and its neighbour (2-value), or both neighbours (3-value)

Boundary value analysis targets the edges of ordered partitions, because developers often misplace or omit them. 3-value boundary analysis is stricter than 2-value. The syllabus example: a condition written `if (x = 10)` instead of `if (x ≤ 10)` is missed by the 2-value tests x = 10 and x = 11 but caught by the 3-value test x = 9.
- **Source:** ISTQB CTFL v4.0.1 (as F19). Locator: §4.2.2 "Boundary Value Analysis", p. 40.
- **Quote:** "BVA focuses on the boundary values of the partitions because developers are more likely to make errors with these boundary values. Typical defects found by BVA are located where implemented boundaries are misplaced to positions above or below their intended positions or are omitted altogether."
- **Kind:** standard or syllabus.
- **Numbers:** two coverage items per boundary (2-value) or three (3-value).
- **Strength:** weak as evidence; it is a definition. F22 and F23 give empirical support.
- **Contradicted by:** F18 respondents: "Not every situation requires boundary value analysis."

### F21 — ISO/IEC/IEEE 29119-4 takes test cases from a model of the test item and picks its techniques by risk

The standard defines test design techniques, equivalence partitioning and boundary value analysis among them, in three steps:
- build a test model of the item;
- identify the test coverage items of that model;
- derive test cases.

The techniques themselves are selected by a risk-based approach. Conformance may be claimed for a single technique.
- **Source:** ISO/IEC/IEEE 29119-4:2021, *Software testing — Part 4: Test techniques*. I read only the public preview, https://cdn.standards.iteh.ai/samples/79430/6c93dfe4a05b46a8895e04dfd74ddd24/ISO-IEC-IEEE-29119-4-2021.pdf: Introduction, clause 1 Scope, clause 3 Terms (3.3, 3.28, 3.29), and clause 4.1 Intended usage.
- **Quote:** "Implementation of ISO/IEC/IEEE 29119-2 involves using a risk-based approach to select a subset of techniques suitable for a given project or organization." In the Introduction: "Test coverage items are attributes of the test model that can be covered during testing."
- **Kind:** standard. Clauses 5 (techniques) and 6 (coverage measurement) were not opened.
- **Numbers:** none.
- **Strength:** weak as evidence; it is a definition.
- **Contradicted by:** none found.

### F22 — One relayed study found boundary values more effective than equivalence partitioning or random testing; an earlier study found the reverse

Two studies conflict, and I read both only through a later paper's summary:
- Reid 1997 tested a real avionics system and found boundary value analysis more effective at finding faults than equivalence partitioning or random testing.
- Hamlet and Taylor 1990 had found random testing more effective.
- **Source:** Felix Dobslaw, Robert Feldt, Francisco Gomes de Oliveira Neto, "Automated Black-Box Boundary Value Detection", arXiv:2207.09065v1, 2022, https://arxiv.org/abs/2207.09065, §2 related work. It cites S. C. Reid, "An empirical analysis of equivalence partitioning, boundary value analysis and random testing", METRICS 1997, pp. 64–73, DOI 10.1109/METRIC.1997.637166, and D. Hamlet, R. Taylor, "Partition testing does not inspire confidence", IEEE TSE 1990.
- **Quote:** "While an early empirical study by Hamlet and Taylor [3] found that random testing was more effective, it’s results were challenged in later work [15, 11]. Reid [15] investigated three testing techniques on a real-world software project and found that BVA was more effective at finding faults both than equivalence partitioning and random testing."
- **Kind:** controlled experiment (Reid), relayed. I did not open Reid's abstract or paper.
- **Numbers:** none in the relaying paper.
- **Strength:** weak. It is a single study read only through a relay.
- **Contradicted by:** Hamlet and Taylor 1990, as relayed above.

### F23 — Of 13 developers observed, most reached at least 90% branch coverage, yet five with 100% coverage missed a boundary a test could have caught; most had no clear point at which to stop

Aniche, Treude and Zaidman watched 13 developers think aloud while testing real methods, then surveyed 72 more. The observed developers tested branches but rarely tested boundaries systematically. One example: participant P12, with 14 years of experience, reached 100% branch coverage in under 13 minutes but only 88% mutation coverage. A "conditional boundary changed" mutant survived where a test could have killed it. Four other participants likewise reached 100% coverage and missed the same boundary.
- **Source:** Maurício Aniche, Christoph Treude, Andy Zaidman, "How Developers Engineer Test Cases: An Observational Study", arXiv:2103.01783v4, 2021, https://arxiv.org/abs/2103.01783. Locators: §3.6 "Adequacy criterion"; Table 1; §6 discussion "Have a clear adequacy criterion". I did not verify the journal record of this version.
- **Quote:** "While developers did focus on exercising different branches, they rarely focused on systematic boundary testing." … "In fact, we observe the same in P4, P6, P9, and P11, as all of them achieved 100% code coverage but missed more thorough testing in that boundary."
- **Kind:** observational study (13 developers) and survey (72 developers).
- **Numbers:**
  - Branch coverage of the observed suites ranges from 50% to 100% (Table 1).
  - Mutation coverage ranges from 35% to 92% (Table 1).
  - Survey: 10% of respondents say they use coverage to decide they have tested enough "all the time", 37% "frequently".
- **Strength:** weak to moderate. The sample is small and the methods are small, but the measures are direct.
- **Contradicted by:** none found.

### F24 — Detecting mutants predicts detecting real faults better than statement coverage does

Just et al. took 357 real, developer-fixed faults from 5 programs (321,000 lines of code). 73% of the faults were coupled to a mutant: a test that detected the mutant also detected the fault. 17% were coupled to no mutant at all. Mutant detection correlated with real-fault detection independently of coverage, and more strongly than statement coverage did.
- **Source:** René Just, Darioush Jalali, Laura Inozemtseva, Michael D. Ernst, Reid Holmes, Gordon Fraser, "Are Mutants a Valid Substitute for Real Faults in Software Testing?", FSE 2014, author copy https://homes.cs.washington.edu/~rjust/publ/mutants_real_faults_fse_2014.pdf. Locators: Abstract; §1 contributions list.
- **Quote:** "The results show a statistically significant correlation between mutant detection and real fault detection, independently of code coverage."
- **Kind:** controlled experiment, using real faults with developer-written and generated suites.
- **Numbers:** 357 faults; 230,000 mutants; coupling for 73% of the faults; 10% of the faults would need new mutation operators; 17% are not coupled.
- **Strength:** strong for the correlation, within five Java open-source programs.
- **Contradicted by:** none found that I opened. It agrees with Inozemtseva and Holmes, ICSE 2014, from the prior note `unit-testing-and-test-quality.md`: coverage shows a low-to-moderate correlation with effectiveness once suite size is controlled.

### F25 — At Google, 70% of 1,502 high-priority bugs had a mutant on the bug-introducing change that the tests missed, though the tests already covered that code; developers shown mutants write more tests

Petrović, Ivanković, Fraser and Just analysed close to 15 million mutants shown to Google developers during code review. Developers who were shown mutants over time wrote more tests, and fewer mutants survived on their later changes. For 1,043 of 1,502 high-priority bugs, mutation testing of the bug-introducing change would have reported a mutant coupled to the bug. Every such change was already covered by tests.
- **Source:** Goran Petrović, Marko Ivanković, Gordon Fraser, René Just, "Does mutation testing improve testing practices?", arXiv:2103.07189v1, 2021, https://arxiv.org/abs/2103.07189. Locators: Abstract; RQ3 "Fault coupling" result box. I did not verify the venue record.
- **Quote:** "Recall that each bug-introducing change was covered by the existing tests, suggesting that code coverage had exhausted its usefulness. RQ3: Mutants are coupled with 70% of high-priority bugs, for which mutation testing would have reported a live, fault-coupled mutant on the bug-introducing change."
- **Kind:** industrial measurement.
- **Numbers:** about 15 million mutants; 1,043 of 1,502 bugs (70%).
- **Strength:** moderate. The data are large, but from one company, and the coupling is counterfactual (no mutant was actually shown on those changes).
- **Contradicted by:** none found.

### F26 — Fowler: coverage finds untested code but is no measure of "enough"; testing is enough when bugs rarely escape and change rarely feels unsafe

Fowler's criterion for enough testing: bugs rarely escape to production, and developers rarely hesitate to change code for fear of breaking it. Testing is too much when tests could be removed while still leaving enough. A warning sign is a simple code change that forces long test changes. He would be suspicious of 100% coverage, and calls coverage below about half "a sign of trouble".
- **Source:** Martin Fowler, "TestCoverage", bliki, 2012-04-17, https://martinfowler.com/bliki/TestCoverage.html. Khorikov states the same position in ch. 1 §1.3.4, p. 15: coverage is "a good negative indicator, but a bad positive one", and below 60% is "a certain sign of trouble".
- **Quote:** "You are testing too much if you can remove tests while still having enough." … "If it seems like a simple change to code causes excessively long changes to tests, that's a sign that there's a problem with the tests."
- **Kind:** practitioner.
- **Numbers:** "upper 80s or 90s" is expected from thoughtful testing; "below half" is a sign of trouble.
- **Strength:** weak. It is a formulation.
- **Contradicted by:** F27 recommends numeric per-commit thresholds.

### F27 — Google's coverage guidance: depth depends on criticality, rate of change, lifetime and complexity; 90–99% coverage per commit, and lines like logging matter less

There is no ideal coverage number, according to this guidance. How much testing code needs depends on:
- business impact or criticality;
- how often the code changes;
- expected lifetime;
- complexity and domain variables.

Uncovered lines matter more than the percentage. Logging lines are less important than other code. To judge whether tests actually check what they execute, the guidance points to mutation testing.
- **Source:** Carlos Arguelles, Marko Ivanković, Adam Bender, "Code Coverage Best Practices", Google Testing Blog, 2020-08-07, https://testing.googleblog.com/2020/08/code-coverage-best-practices.html.
- **Quote:** "The level of testing you want/need for a set of code should be a function of (a) business impact/criticality of the code; (b) how often you will need to touch/change the code; (c) how much longer you expect the code to live, its complexity, and domain variables." … "While project wide goals above 90% are most likely not worth it, per-commit coverage goals of 99% are reasonable, and 90% is a good lower threshold."
- **Kind:** practitioner guidance drawn from industrial experience. The post reports no data. The linked paper (Ivanković, Petrović, Just, Fraser, "Code coverage at Google", ESEC/FSE 2019) reports 512 survey responses from 3,000 developers; I read only its abstract, through the Semantic Scholar API.
- **Numbers:** 60% "acceptable", 75% "commendable", 90% "exemplary"; 99% per commit is reasonable and 90% is the lower threshold.
- **Strength:** weak. It is a formulation backed by experience at one company.
- **Contradicted by:**
  - Fowler (F26), Khorikov (F2, ch. 1 §1.3.4) and SEG ch. 11 (F17) oppose coverage targets.
  - The post itself warns that a target becomes a checkbox.

### F28 — Risk-based selection: risk level is likelihood times impact, and product risk analysis sets the scope, levels, techniques and coverage

The syllabus states two principles relevant here:
- Exhaustive testing is impossible, so test techniques, prioritisation and risk-based testing should focus the effort.
- "Defects cluster together" (citing Enders 1975).

Regression testing starts with an impact analysis of which parts the change could affect.
- **Source:** ISTQB CTFL v4.0.1 (as F19). Locators: §1.3 principles 2 and 4, p. 17; §2.2.3 regression testing, p. 30; §5.2.1, §5.2.3 and §5.2.4, pp. 52–53.
- **Quote:** "From a testing perspective, the goal of product risk analysis is to provide an awareness of product risk to focus the test effort in a way that minimizes the residual level of product risk." On p. 17: "Rather than attempting to test exhaustively, test techniques (see chapter 4), test case prioritization (see section 5.1.5), and risk-based testing (see section 5.2), should be used to focus test efforts."
- **Kind:** standard or syllabus. Related: Michael Felderer, Ina Schieferdecker, "A taxonomy of risk-based testing", STTT, arXiv:1912.11519, https://arxiv.org/abs/1912.11519 (a taxonomy). The evaluations it cites are qualitative industrial case studies.
- **Numbers:** in the quantitative approach, risk level = likelihood × impact.
- **Strength:** weak. Its support is a definition plus qualitative case studies. I found no quantitative evaluation of risk-based selection against an alternative.
- **Contradicted by:** none found.

### F29 — Avoid duplicating tests across levels: if a higher-level test finds a bug that no lower-level test catches, write the lower-level test; keep higher-level tests to what lower levels cannot cover

Vocke gives two rules of thumb:
- If a higher-level test spots an error that no lower-level test catches, write a lower-level test.
- Push tests as far down the pyramid as possible.

He deletes higher-level tests whose checks lower-level tests already cover. Fowler calls high-level tests a "second line of test defense".
- **Source:** Vocke (as F12), section "Avoid Test Duplication". Martin Fowler, "TestPyramid", bliki, 2012-05-01, https://martinfowler.com/bliki/TestPyramid.html.
- **Quote:** "You don't test all the conditional logic and edge cases that your lower-level tests already cover in the higher-level test again. Make sure that the higher-level test focuses on the part that the lower-level tests couldn't cover." (Vocke)
- **Kind:** practitioner.
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:**
  - Dodds (F10) and DHH (F36) put more weight on integration and browser tests.
  - Fowler's own footnote: "If my high level tests are fast, reliable, and cheap to modify - then lower-level tests aren't needed."
  - F33 shows that deleting tests judged redundant by coverage loses fault detection.

### F30 — Per business scenario: unit-test the edge cases, run one integration test on the longest happy path, and skip edge cases that fail fast

Khorikov's guideline for one business scenario:
- Unit-test as many of its edge cases as possible.
- Run one integration test along the longest happy path, so that it touches every out-of-process dependency.
- Integration-test only the edge cases that unit tests cannot reach.
- Skip an edge case whose wrong handling crashes the application immediately; the precondition behind that crash is unit-tested instead.
- **Source:** Vladimir Khorikov, "Integration Testing vs Failing Fast", khorikov.org, 2021-09-20, https://khorikov.org/posts/2021-09-20-integration-testing-failing-fast/, which restates book §8.1.3. Earlier version: "Integration testing or how to sleep well at nights", enterprisecraftsmanship.com, 2015-07-13: "With integration tests, check only a single happy path per application service method."
- **Quote:** "For an integration test, select the longest happy path in order to verify interactions with all out-of-process dependencies" … "There’s no need to test an edge case if an incorrect execution of that edge case immediately fails the entire application."
- **Kind:** practitioner.
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:** Dodds (F10) gives integration tests a larger share. I found no source contradicting the fail-fast exception.

### F31 — Keep end-to-end tests to a minimum: the core user journeys only

End-to-end tests through the user interface are brittle, slow and flaky, so Vocke keeps only the most important user journeys. Fowler adds that a rich JavaScript UI should have most of its UI behaviour unit-tested.
- **Source:** Vocke (as F12), section "End-to-End Tests". Fowler, "TestPyramid" (as F29).
- **Quote:** "Due to their high maintenance cost you should aim to reduce the number of end-to-end tests to a bare minimum." (Vocke) In Fowler's "TestPyramid", tests that run end-to-end through the UI are "brittle, expensive to write, and time consuming to run".
- **Kind:** practitioner.
- **Numbers:** none. Vocke's e-commerce example names one journey ("searching for a product, putting it in the shopping basket and doing a checkout") plus "maybe … one or two more".
- **Strength:** weak. It is a formulation. F35 gives observational support on how browser tests break.
- **Contradicted by:**
  - DHH (F36): "Test views through system/browser testing."
  - Dodds (F10): confidence rises toward end-to-end tests.

### F32 — Beck: a test is redundant only when the other tests' results imply its result; keep the fewest system-level tests that give the desired confidence

Beck's example has two system-level tests, S1 and S2, and one component test, C1. If C1 fails then S1 fails; if S2 fails then S1 fails. So when C1 and S2 pass, S1 adds no feedback. Two practical points follow:
- After extracting components, he would keep one system-level test to check that a thrown exception is handled, and delete the other now-redundant system-level tests.
- He likes writing tests for extracted parts, because they put pressure on the design.
- **Source:** Kent Beck, "Additional Testing After Refactoring", Software Design: Tidy First? newsletter, 2025-01-20, https://newsletter.kentbeck.com/p/additional-testing-after-refactoring. Locators: sections "Redundancy" and "The Dilemma".
- **Quote:** "If we assume C1 & S2 pass, then S1 is completely redundant. Its pass or failure creates no new feedback for us."
- **Kind:** practitioner.
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:**
  - The "Of course you never delete tests" camp that Beck reports.
  - F33: redundancy judged by coverage, rather than by implication of results, loses fault detection.

### F33 — Reducing a suite while keeping its coverage missed the faults of up to 52.2% of 1,478 real failed builds

Shi, Gyori, Mahmood, Zhao and Marinov measured "Failed-Build Detection Loss" (FBDL): the share of failed builds in which the reduced suite misses faults the full suite detects. On real failed CI builds, this loss reached 52.2%. The traditional measures of reduction did not predict it. Earlier experiments with seeded faults disagreed with each other:
- Wong et al. found little or no loss at constant all-uses coverage.
- Rothermel et al. found significant loss at constant all-edges coverage.
- **Source:** August Shi, Alex Gyori, Suleman Mahmood, Pei-Yuan Zhao, Darko Marinov, "Evaluating test-suite reduction in real software evolution", ISSTA 2018, DOI 10.1145/3213846.3213875. I read the abstract through the Semantic Scholar API. The earlier studies I read only as relayed in Scott McMaster, Atif Memon, "Fault Detection Probability Analysis for Coverage-Based Test Suite Reduction", ICSM 2007, §5 Related Work, http://www.cs.umd.edu/~atif/pubs/McMasterMemonICSM2007.pdf.
- **Quote:** "We find that FBDL can be up to 52.2%, which is higher than suggested by traditional TSR metrics. Moreover, traditional TSR metrics are not good predictors of FBDL, making it difficult for developers to decide whether to use reduced test suites." (Shi et al.)
- **Kind:** observational study (Shi et al.: 1,478 failed builds from 32 GitHub projects). The earlier work is controlled experiments, relayed.
- **Numbers:** FBDL up to 52.2%.
- **Strength:** moderate for Shi et al. Real failures were used, but I read only the abstract. The relayed experiments are weak.
- **Contradicted by:** Wong et al. (relayed), with little or no loss under all-uses coverage.

### F34 — Only 2.5% of refactoring operations broke test suites; breaks came mostly from signature changes

Kashiwa et al. ran the earlier version's tests against refactored code across 615,196 test methods in 8 projects. Only 2.5% of refactoring operations broke a test. Most breaks were compile errors from refactorings that change signatures:

| Refactoring | Effect on tests |
|--|--|
| rename class, rename attribute, move class, rename method | compile errors |
| add parameter, change return type | rare, but each break took 4–12 lines of test changes to fix |

The earlier study, Rachatasumrit and Kim (ICSM 2012), had associated about half of broken tests with refactoring edits. I know that study only through Kashiwa et al.
- **Source:** Yutaro Kashiwa, Kazuki Shimizu, Bin Lin, Gabriele Bavota, Michele Lanza, Yasutaka Kamei, Naoyasu Ubayashi, "Does Refactoring Break Tests and to What Extent?", ICSME 2021, author copy https://posl.ait.kyushu-u.ac.jp/~kamei/publications/Kashiwa_ICSME2021.pdf. Locators: Abstract; §I, RQ1 and RQ2 summaries; Finding 2.
- **Quote:** "We found that only 2.5% of refactoring operations break test suites." … "Changing the method signature is indeed an obvious breaking change when it comes to locations of the code (such as tests) invoking the refactored method."
- **Kind:** observational study, mining combined with manual validation.
- **Numbers:** 615,196 test methods; 8 projects; 2.5% of refactoring operations broke tests; 4–12 lines per fix.
- **Strength:** moderate. The study covers 8 Java/Maven projects. It counts breaks of tests whose code was left unchanged, so it cannot see test edits made in the same commit.
- **Contradicted by:** Rachatasumrit and Kim 2012, relayed above. The relay notes that their attribution lacked manual inspection.

### F35 — 73.62% of 1,065 breakages of recorded browser tests came from obsolete element locators

Hammoudi, Rothermel and Tonella (ICST 2016) studied Selenium IDE tests across 453 versions of 8 web applications. Locators are the selectors a test uses to find page elements, such as ids or DOM paths. Nearly three quarters of the breakages came from locators that no longer matched the page.
- **Source:** relayed in the authors' follow-up paper: Mouna Hammoudi, Gregg Rothermel, Andrea Stocco, "WATERFALL: An Incremental Approach for Repairing Record-Replay Tests of Web Applications", FSE 2016, author copy https://tsigalko18.github.io/assets/pdf/2016-Hammoudi-FSE.pdf, §1 Introduction. The ICST 2016 paper itself was not opened.
- **Quote:** "We discovered 1065 individual instances of test breakages, and found that 73.62% of them were related to obsolete locators within tests."
- **Kind:** observational study, relayed by its own authors.
- **Numbers:** 1,065 breakages; 453 versions; 8 applications; 73.62% caused by locators.
- **Strength:** moderate. The figures come from the same authors, but the tests are record/replay tests, which may break more readily than hand-written tests that locate elements by role.
- **Contradicted by:** none found.

### F36 — DHH: the design should drive the tests, not the reverse; put the test weight where the complexity is

DHH calls code restructured only to make unit tests possible "test-induced design damage". His allocation for Rails/MVC applications:
- controllers get integration tests;
- views get system or browser tests;
- models with intricate logic get model tests that run against the database;
- a complex UI over a simple model means mostly system tests.

He also calls for pruning redundant or anaemic tests.
- **Source:** David Heinemeier Hansson, "Test-induced design damage", 2014-04-29, https://dhh.dk/2014/test-induced-design-damage.html.
- **Quote:** "If you have a very simple model layer, but your UI is complex, then you should indeed be system-test heavy, and model-test light!" … "Above all, you do not let your tests drive your design, you let your design drive your tests!"
- **Kind:** practitioner blog.
- **Numbers:** none.
- **Strength:** weak. It is a formulation.
- **Contradicted by:**
  - Vocke (F12): split a class so its logic can be tested.
  - Khorikov (F11): split overcomplicated code.
  - The pyramid sources (F29, F31).

### F37 — Coding agents touch tests and add mocks more often than other commit authors

Hora and Robbes mined over 1.2 million commits from 2025 in 2,168 TypeScript, JavaScript and Python repositories. Of 48,563 commits by coding agents:

| Commit content | Coding agents | Other commits |
|--|--|--|
| add or change test files | 23% | 13% |
| add mocks to tests | 36% | 26% |

The authors call for guidance on mocking in agent configuration files.
- **Source:** Andre Hora, Romain Robbes, "Are Coding Agents Generating Over-Mocked Tests? An Empirical Study", arXiv:2602.00409v1, 2026-01-30, https://arxiv.org/abs/2602.00409. Locator: Abstract.
- **Quote:** "Overall, we find that coding agents are more likely to modify tests and to add mocks to tests than non-coding agents."
- **Kind:** observational study (repository mining; preprint).
- **Numbers:**
  - 60% of repositories with agent activity also have agent test activity.
  - 68% of repositories with agent test activity also have agent mock activity.
  - The commit figures are in the table above.
- **Strength:** moderate. The sample is large, but it is a preprint, and how commits were attributed to agents depends on the traces agents leave.
- **Contradicted by:** none found.

## Candidate rules

Each rule is a criterion a reviewer can check on a design brief, a diff or a test run. None is a cap on the number of tests.

1. Every behaviour the change adds or alters, and every failure path it introduces (an error return, an exception, a timeout, a rejected input), has at least one test that fails when that behaviour breaks (rests on F4, F6, F17, F18).
2. Each test the brief lists names the observable behaviour of the change it guards, or the failure path it guards. Observable behaviour means an output, a state change, or a message to an external system that a caller or user of the public API relies on. A test that names neither is not written (rests on F1, F3, F5, F6, F7, F10).
3. A test exercises the unit through the API its callers use. A private method, or an implementation-detail class whose paths are reachable through that API, gets no test of its own unless the brief states which path the public API cannot reach (rests on F3, F5, F12, F13).
4. A test that asserts the order or arguments of calls between the system's own classes, or restates the implementation, is a change detector. It is replaced by a check of output or state. Interaction assertions are kept for out-of-process dependencies whose effects other systems observe (rests on F3, F5, F8, F9).
5. Code without decision logic gets no dedicated test: accessors, constructors that only assign, one-line delegates, logging, capacity hints. A surviving mutant or an uncovered line in such code does not by itself call for one. Contested by F18 (rests on F11, F12, F15, F16, F27).
6. Framework or library behaviour is not tested. The project's own use of it (a custom query, a mapping, the wiring) gets one test at the level where that use runs (rests on F14).
7. For each input or output the change adds or alters, the brief lists its equivalence partitions, invalid ones included, and their boundaries. One test per partition plus tests at the boundary values meets the sufficiency target. A further example from a partition that is already covered is not added (rests on F19, F20, F21, F22, F23).
8. A diff is sufficiently tested when every changed line outside arid code (logging, capacity hints) is executed by a test, and one of the following holds (rests on F15, F17, F23, F24, F25, F26, F27):
   - no mutant that a test could catch survives on the changed lines, where a mutation tool runs;
   - otherwise, the reviewer names for each changed condition the test that fails if the condition is inverted or its boundary shifted.

   A coverage percentage alone does not establish sufficiency.
9. A refactoring diff adds no test and changes no existing assertion. A feature diff adds tests only for the behaviours it adds or changes. A bug-fix diff adds the test that reproduces the bug and failed before the fix. An edited existing assertion in a refactoring or feature diff is flagged as either a behaviour change or a test coupled to the implementation (rests on F4, F18, F29, F34).
10. The brief sets the number of cases per behaviour by the risk it names, and states which risk each added test reduces. Risk here covers the impact of failure, the likelihood of a defect (complicated conditionals, earlier defects in the same module), how often the code changes, and how long it is expected to live (rests on F16, F21, F27, F28).
11. A higher-level test (integration, API, or browser) covers, per scenario, the longest happy path through every out-of-process dependency, plus only the edge cases no lower-level test can reach. An edge case already asserted at a lower level is not repeated above it (rests on F29, F30, F31, F32).
12. A browser-driven test is written only for a core user journey, or for behaviour that exists only in the browser. It locates elements by what the user perceives (role, label, visible text) rather than by DOM structure or generated attributes (rests on F10, F31, F35, F36).
13. A test is removed as redundant only when the reviewer names the remaining tests whose results imply its result. Unchanged coverage after removal does not show redundancy (rests on F32, F33, F29).
14. An edge case whose wrong handling fails the application on first execution, without corrupting data, needs no integration test, while the precondition that makes it fail fast has a unit test (rests on F30).
15. A mock or fake replaces only a dependency that cannot run in the test, or whose interactions are observable outside the system. The system's own classes and its own database run real when they are fast and deterministic (rests on F3, F5, F37).

## Not opened

- **Khorikov, *Unit Testing: Principles, Practices, and Patterns* (Manning 2020), body of ch. 4, 5, 7 and 8.** The book is paywalled. Manning liveBook served only chapter introductions and section headings. The search engine offered pirated copies, which I did not use. The author's ch. 1 excerpt, infographic and blog posts stand in for it (F1–F3, F11, F30).
- **Kent Beck, "Test Desiderata" and "Programmer Test Principles" on Medium.** Both returned HTTP 403. The line "No property should be given up without receiving a property of greater value in return" was seen only as quoted on the Samman Coaching page.
- **Khorikov, "Don't mock your database, it's an implementation detail" (Medium).** Blocked by Cloudflare. The same argument was read in "When to Mock" (F3).
- **Stack Overflow page for question 153234.** Blocked by a Cloudflare check. The answer was read through the Stack Exchange API instead (F16).
- **ISO/IEC/IEEE 29119-4:2021 full text.** It is paywalled, and iso.org returned 403. Clauses 5.2.1, 5.2.3, 6.2.1 and 6.2.3 (equivalence partitioning and boundary value analysis, and their coverage measures) were not opened; only the iTeh preview was (F21).
- **Reid, METRICS 1997, abstract and paper.** IEEE Xplore and ACM returned nothing or 403, and Semantic Scholar elides the abstract. Its result is known only through Dobslaw et al. (F22).
- **Hamlet and Taylor, IEEE TSE 1990.** Known only through Dobslaw et al. (F22).
- **Rothermel, Harrold, von Ronne, Hong, "Empirical studies of test-suite reduction", STVR 2002, and the Wong et al. studies.** Known only through McMaster and Memon (F33).
- **Yoo and Harman, regression testing survey.** The download failed.
- **Hammoudi, Rothermel, Tonella, "Why do Record/Replay Tests of Web Applications Break?", ICST 2016.** Known only through the authors' FSE 2016 follow-up (F35).
- **Rachatasumrit and Kim, ICSM 2012.** Known only through Kashiwa et al. (F34).
- **Spadini, Aniche, Bruntink, Bacchelli, "Mock objects for testing java systems", EMSE 2019.** Springer redirected to a login, and the d-nb.info copy returned HTML. A search snippet claiming "around 50% of changes in mock objects caused by changes to production code" is unverified and is not used.
- **Ivanković, Petrović, Just, Fraser, "Code coverage at Google", ESEC/FSE 2019, full text.** The ACM PDF was blocked. Only the abstract was read, through the Semantic Scholar API (F27).
- **Felderer and Ramler, "A multiple case study on risk-based testing in industry", STTT 2014.** The abstract is elided in Semantic Scholar. Only the Felderer and Schieferdecker taxonomy was opened (F28).
- **Pinto, Sinha, Orso, "Understanding myths and realities of test-suite evolution", FSE 2012.** Not opened.
