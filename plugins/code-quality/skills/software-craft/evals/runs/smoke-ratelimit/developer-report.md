# Smoke task — the developer agent's reports

Task: a token-bucket rate limiter `TokenBucket(capacity, refill_rate, clock=time.monotonic)` with `try_acquire(n=1) -> bool` in `errors/py/ratelimit.py`, tests in `errors/py/test_ratelimit.py`, on a copy of the fixture tree in committed mode, the change left uncommitted.

The run used the two dispatches of `SKILL.md` § Phase 3 and § Phase 4. Each dispatch was a general-purpose agent carrying the body of `plugins/code-quality/agents/software-developer.md` as its prompt, because the plugin agent type resolves to the installed version and not to the checkout.

| Dispatch | Model and effort | Duration | Tokens | Tool calls |
|--|--|--|--|--|
| design | `claude-opus-5-5` at `xhigh` | 410 s | 121,828 | 22 |
| implementation | `claude-opus-5-5` at `medium` | 119 s | 85,086 | 16 |

The session confirmed the brief `design.md` as written, and the implementation ran from it after the implementation's effort moved to `medium`. The gate `scripts/brief-gate.py` passed it on the first dispatch. A single run, unrepeated. The two reports below are the agents' own, shortened to their findings.

## Design dispatch

- **The brief.** It names one component, `errors/py/ratelimit.py:TokenBucket`, so it draws no data-flow fence. Its `## Tests` section lists ten tests: nine `small` tests on a fake clock, and one `larger` concurrency test with a 50 ms bound on a real wait.
- **Decision 1.** A request that can never succeed raises `ValueError` and does not return `False`. That covers `n` outside `1..capacity` and invalid constructor arguments.
- **Decision 2.** One `threading.Lock` is held from the clock read through the take.
- **Decision 3.** A clock reading below the previous one raises `ValueError` and changes nothing.
- **Open questions.**
  - Whether a bucket is ever shared between threads. If it is not, decision 2's lock and the larger test go.
  - The `ValueError` outcome beside the task's True/False contract.
  - The repository registers no pytest marker for a test's size.
  - The limiter has no caller yet.

## Implementation dispatch

- **What changed.**
  - `TokenBucket#__init__` validates its arguments, starts the bucket full and reads the clock once.
  - `TokenBucket#try_acquire` validates `n` before it reads the clock. Under one `threading.Lock` it rejects a clock reading that went back, refills by elapsed seconds times `refill_rate` capped at `capacity`, and keeps that refill when it refuses.
  - `errors/py/test_ratelimit.py` holds the ten tests of `## Tests`, two of them parametrized, so 14 cases run on a `FakeClock`. Only the concurrency test waits: on a `threading.Event`, bounded by 50 ms.
- **Tests.**
  - Before the change the file fails at collection, because the module is absent.
  - `pytest errors/py/test_ratelimit.py`: `14 passed in 0.11s`.
  - The concurrency test takes 0.10 s: a real second thread and the 50 ms bound. Every other test runs in under 5 ms.
  - The whole suite, run once after the last code edit: `22 passed`, with two test files that could not be collected because the `markdown` module was not installed in that run.
- **Further checks the agent ran.** 16 one-line mutants on a scratch copy, each killed by the test whose `catches:` names it. The definition then allowed mutants only through a configured mutation tool, in its paragraph on when the tests are enough; the rule has since moved into its section on running tests.
- **Deviation.** The brief's single "finite and at least 1" check is written as two checks, each with its own message.
- **Open questions.** None beyond the brief's three proposals outside the write zone: a caller for `TokenBucket`, a pytest marker for larger tests and a pin for pytest.

In the smoke tree, `git status` showed `craft/` and the two new files only.
