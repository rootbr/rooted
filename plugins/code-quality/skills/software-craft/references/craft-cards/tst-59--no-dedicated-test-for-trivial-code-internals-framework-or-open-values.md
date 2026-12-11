---
title: A change adds no test of its own for code without decision logic, a private method, an implementation class its public interface reaches, the order of calls between the system's own classes, the behaviour of a framework or library, or a value the specification leaves open
rule_id: TST-59
domain: tests
step: [design, test]
applies_to: [tests]
triggers: ['signal:test_file', '\binOrder\(|\bInOrder\b|[.]assert_has_calls\(|[.]toHaveBeenCalledBefore\(|\bverifyNoMoreInteractions\(']
scope: callers
check_kind: semantic
severity_default: minor
---

# A change adds no test of its own for code without decision logic, a private method, an implementation class its public interface reaches, the order of calls between the system's own classes, the behaviour of a framework or library, or a value the specification leaves open

## Thesis
A change adds no dedicated test for code without decision logic (an accessor, a constructor that only assigns, a one-line delegate, a logging call), for a private method, for an implementation class whose paths its public interface reaches, for the order of calls between the system's own classes, for the behaviour of a framework or library as distinct from the project's use of it, or for a value the specification leaves open, such as a collection's capacity, a log text or a timeout constant. Such code is exercised by the tests of the behaviour that uses it.

## Rationale
An unproductive mutant is either trivially equivalent to the original program or it is detectable, but adding a test for it would not improve the test suite; developers at one large company initially classified 85% of reported mutants as unproductive, with a collection's initial capacity, logging statements and network deadlines among the examples. Tests written to kill such mutants test the current implementation rather than the specification, which causes brittle tests and false alarms. A test that mirrors the code, for example by verifying that internal parts are called in order, catches no defect while its maintenance cost slows development. A class that exists only to support one public class probably needs no tests of its own, since all its paths can be tested through that class. A simple getter or setter, or other code without conditional logic, gains nothing from a test, and a private method is an implementation detail.

## Example
```java
bad:  @Test void getNameReturnsName() { assertEquals("Ada", new User("Ada").getName()); }
      @Test void findLoadsThenMaps() {
          service.find(7);
          InOrder order = inOrder(repository, mapper);
          order.verify(repository).findById(7); order.verify(mapper).toDto(any());
      }
good: @Test void findReturnsTheStoredUser() {
          repository.save(new User(7, "Ada"));
          assertEquals(new UserDto(7, "Ada"), service.find(7));
      }
```

## Limits
The rule is contested: in a survey of 261 practitioners, most agreed with testing even the simplest things, which measures belief rather than an effect on defects. The project's own use of a framework, such as a custom query, a mapping or the wiring, gets one test at the level where that use runs. An implementation class that is complex, or whose paths are hard to reach through the public class, may keep tests of its own. An interaction with an out-of-process dependency whose effects other systems observe stays asserted, and so does code whose contract the signature does not show.

## Validator
Grep the hunk for test declarations and interaction-order checks the change adds. For each added test, open the code it targets and classify it: decision logic reached through the public interface, or one of the excluded kinds (code without decision logic, a private method, an implementation class the public interface reaches, the order of calls between the system's own classes, framework or library behaviour, a value the specification leaves open). Validator question: **Does the change add a test whose only target is code without decision logic, a private method, an implementation class its public interface reaches, the order of calls between the system's own classes, framework or library behaviour, or a value the specification leaves open?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: TST-59`, severity minor, `file`, `symbol`, `code` = the added test's declaration line quoted verbatim from the diff, `fix` = the test removed, or replaced by a check of the output or state of the public behaviour that uses the code, in the file's language, `rationale` = the excluded kind the test targets and the behaviour test that already exercises it).
