---
title: A higher-level test covers only what lower-level tests cannot reach and repeats no edge case a lower-level test already asserts
rule_id: TST-60
domain: tests
step: [design, test]
applies_to: [tests]
triggers: ['(?i)\b(e2e|end[_-]?to[_-]?end|integration|acceptance|system)[_-]?tests?\b', '[.]([Gg]oto|[Vv]isit)\(|\b(MockMvc|TestRestTemplate|WebTestClient|supertest|TestClient)\b|\bhttptest[.]New\w*\(']
scope: callers
check_kind: semantic
severity_default: minor
---

# A higher-level test covers only what lower-level tests cannot reach and repeats no edge case a lower-level test already asserts

## Thesis
A higher-level test, such as an integration, API or end-to-end test, covers only what the lower-level tests cannot reach: for a scenario, the longest happy path through every out-of-process dependency, plus the edge cases no lower-level test can reach. It repeats no conditional logic or edge case that a lower-level test already asserts, and a bug a higher-level test finds that no lower-level test catches gets a lower-level test of its own.

## Rationale
The conditional logic and edge cases that lower-level tests already cover are not tested again in the higher-level test, which focuses on the part the lower-level tests could not cover; tests are pushed as far down the test levels as they can go. Tests that run end-to-end through the user interface are brittle, expensive to write and time consuming to run, and their high maintenance cost is the reason to reduce their number to a bare minimum, the most important user journeys. For an integration test, the longest happy path is selected in order to verify interactions with all out-of-process dependencies, and only the edge cases that unit tests cannot reach are tested at that level.

## Example
```typescript
bad:  for (const email of ["", "a@", "@b.c", "a b@c.d"]) {
        test(`sign-up rejects ${email}`, async ({ page }) => {
          await page.goto("/signup"); await page.fill("#email", email); await page.click("text=Sign up");
          await expect(page.getByRole("alert")).toBeVisible();
        });
      }
good: test.each(["", "a@", "@b.c", "a b@c.d"])("isValidEmail rejects %j", (e) => expect(isValidEmail(e)).toBe(false));
      test("a new user signs up and sees the welcome page", async ({ page }) => { /* one happy path */ });
```

## Limits
The test levels are contested: some practitioners give integration and browser tests the most weight, and one notes that where high-level tests are fast, reliable and cheap to modify, lower-level tests are not needed. A behaviour that exists only across a process or user-interface boundary keeps its higher-level test. An edge case whose wrong handling fails the application on its first execution, without corrupting data, needs no integration test, while the precondition that makes it fail fast has a unit test.

## Validator
Grep the hunk for integration, API and end-to-end tests the change adds. For each case such a test asserts, open the lower-level tests of the same code and check whether one already asserts that case. Trace whether the higher-level test reaches an out-of-process dependency or a boundary that no lower-level test reaches. Validator question: **Does a higher-level test the change adds assert a conditional branch or edge case that a lower-level test already asserts, or that a lower-level test could reach?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: TST-60`, severity minor, `file`, `symbol`, `code` = the higher-level test's declaration or the asserting line quoted verbatim from the diff, `fix` = the edge case moved to a lower-level test and the higher-level test kept to the happy path through its dependencies, in the file's language, `rationale` = the lower-level test that asserts or could assert the same case).
