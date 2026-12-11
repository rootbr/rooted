---
title: Logic inside browser, media, thread or framework code lives in plain functions that a synchronous test calls, and a real browser, real media or real elapsed time appears in at most one thin end-to-end check per user-visible path, marked slow and left out of the run after each change
rule_id: TST-63
domain: tests
step: [design, test]
applies_to: [universal]
triggers: ['\b(HTMLMediaElement|HTMLAudioElement|HTMLVideoElement|AudioContext|MediaSource)\b|[.](play|pause|currentTime)\b', '[.]([Gg]oto|[Nn]avigate)\(|\b(chromium|firefox|webkit)[.]launch\(|\bnew\s+(ChromeDriver|FirefoxDriver)\(|\bwebdriver[.]\w+\(', '\bnew\s+Thread\(|\bthreading[.]Thread\(|\bthread::spawn\(|\bgo\s+func\(']
scope: callers
check_kind: semantic
severity_default: minor
---

# Logic inside browser, media, thread or framework code lives in plain functions that a synchronous test calls, and a real browser, real media or real elapsed time appears in at most one thin end-to-end check per user-visible path, marked slow and left out of the run after each change

## Thesis
What browser, media, thread or framework code decides, computes or orders lives in plain functions that a synchronous test calls without starting a browser, a player, a thread or the framework; the adapter left around them only delegates. A real browser, real media playback or real elapsed time appears in at most one thin end-to-end check per user-visible path. That check carries the project's slow marker and stays out of the run after each change.

## Rationale
All the logic of a hard-to-test component, one coupled to a framework or running asynchronously in threads, processes, web servers or user interfaces, is extracted into a component that is testable via synchronous tests. The code left behind is typically so simple that a test of it is often skipped, because the environment it needs is hard to set up. A DOM emulator cannot stand in for the browser here: one widely used emulator reports media `load`, `play` and `pause` as not implemented and keeps layout and navigation outside its scope. Larger tests buy flakiness rather than different detection. Over a week at one large company, 0.5% of small tests, 1.6% of medium tests and 14% of large tests were flaky, and size explained more of the flakiness of browser-automation tests than the tool did. Across 17 projects, unit and integration tests showed no significant difference in which kinds of defect they detected, and mutants that are hard to kill were on average killed more effectively by unit tests.

## Example
```typescript
bad:  test("each part starts at its cue", async ({ page }) => {
        for (const [part, start] of [[0, 0], [1, 2.2]]) {
          await page.click(`#part-${part}`); await page.waitForTimeout(500);
          expect(await page.$eval("audio", (a: HTMLAudioElement) => a.currentTime)).toBeCloseTo(start, 1);
        }
      });
good: export const startOf = (cues: Cue[], part: number): number => cues[part].start;
      test.each([[0, 0], [1, 2.2]])("part %i starts at %f s", (part, start) => expect(startOf(cues, part)).toBe(start));
      test("the second part plays from its cue", { tag: "@slow" }, async ({ page }) => { /* one thin check */ });
```

## Limits
A behaviour that is observable only across a user-interface or process boundary, with no unit or integration test reaching it, keeps its end-to-end check. The adapter around the extracted functions may go without a test of its own. A real browser can also run on a controlled clock that fast-forwards timers; whether such a clock governs media playback position is not established, so media playback keeps its end-to-end check. Which pipeline runs the slow tier, and how often, is outside the rule.

## Validator
Grep the hunk for browser, media, thread and framework calls in code and tests. Open the code that holds them and list the decisions, computations and orderings inside it; check whether each sits in a plain function a synchronous test calls. Open the end-to-end tests of the same user-visible path and count them, and check each one for the slow marker the project's runner filters on. Validator question: **Does the change put deciding or computing logic inside browser, media, thread or framework code that only a real browser, real media or real elapsed time can test, or add a second end-to-end check for one user-visible path, or one that carries no slow marker?** Yes → flag.

## Finding output
When the validator answers yes, the finder emits one finding (`rule_id: TST-63`, severity minor, `file`, `symbol`, `code` = the logic line or the end-to-end test's declaration quoted verbatim from the diff, `fix` = the logic moved into a plain function with a synchronous test and the end-to-end check reduced to one thin, slow-marked check per path, in the file's language, `rationale` = what the real browser, media or time costs in speed and flakiness and which synchronous test reaches the logic).
