---
title: A test reads no real clock; the code under test receives its clock or scheduler as a dependency and the test advances a fake or virtual one
rule_id: TST-62
domain: tests
step: [design, test]
applies_to: [universal]
triggers: ['(?<![\w.])(time[.]|asyncio[.]|Thread[.]|thread::)?sleep\(|\btime[.]Sleep\(|[.](waitForTimeout|wait_for_timeout)\(|\bsetTimeout\(', '\b(Instant|LocalDateTime|ZonedDateTime|datetime|time)[.]now\(|\b(Date[.]now|System[.]currentTimeMillis|time[.]time|time[.]Now)\(|\b(SystemTime|Instant)::now\(|\bnew\s+Date\(\)']
scope: file
check_kind: semantic
severity_default: minor
---

# A test reads no real clock; the code under test receives its clock or scheduler as a dependency and the test advances a fake or virtual one

## Thesis
A test reads no real clock and waits for no real time. The code under test receives the clock, timer or scheduler it reads as a dependency, or runs in a runtime that virtualises time, and the test advances a fake or virtual clock instead of sleeping. A sleep or other fixed-duration wait added to a test, and code under test that reads the wall clock or sleeps with no seam a test can replace, are findings.

## Rationale
Asynchronous waits are the largest root cause of flaky tests that developers fixed: 74 of 161, or 45%, and about a third of those enforce an order with a time delay. Developers tend to over-estimate the time needed in sleep calls, which makes the tests rather inefficient, while the work occasionally still does not finish before the time bound and the test fails intermittently. A wait of 10 milliseconds adds up over many tests, and pauses lasting several seconds are not unusual on shared and overloaded CI systems, so a real-time test cannot be both fast and reliable. Across 52 projects, 283 of 608 flaky tests changed failure rate with the CPU and memory available. Test runners and platforms provide the substitute: fake timers replace the native timer functions, which depend on real time to elapse; a virtual-time scheduler runs a day-long delay without the day; a browser page clock fast-forwards timers; and the platform documentation names passing a clock into any method that requires the current instant as best practice. Global time mocking covers only some time sources, and patching every loaded module can take several seconds per test in a large project.

## Example
```java
bad:  var cache = new TtlCache<String, Integer>(Duration.ofSeconds(1));
      cache.put("k", 1);
      Thread.sleep(1100);
      assertNull(cache.get("k"));
good: var clock = new MutableClock(Instant.EPOCH);
      var cache = new TtlCache<String, Integer>(Duration.ofSeconds(1), clock);
      cache.put("k", 1);
      clock.advance(Duration.ofMillis(1001));
      assertNull(cache.get("k"));
```

## Limits
Real asynchronous work that a test cannot virtualise, such as another process or a network peer, is outside the rule: such a test waits on the completion condition under an upper bound, returns as soon as the condition holds, and carries the project's larger-test marker. A virtual or fake clock governs only the work created after it is installed.

## Validator
Grep the hunk for sleep calls, fixed-duration waits, timer callbacks and wall-clock reads. For a match in a test, open the test and check whether it waits for real time to pass or asserts on a value that depends on the real clock. For a match in code under test, check whether the clock or scheduler it reads arrives as a parameter, a constructor argument or another seam that a test can replace. Validator question: **Does a test in the change wait a fixed real duration or depend on the real clock advancing, or does code the change adds read the wall clock or sleep where no test can substitute a fake or virtual clock?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: TST-62`, severity minor, `file`, `symbol`, `code` = the sleep, wait or clock read quoted verbatim from the diff, `fix` = the clock or scheduler passed in as a dependency and the test advancing a fake or virtual one, in the file's language, `rationale` = how the real wait makes the test slow and its timing assumption makes it flaky).
