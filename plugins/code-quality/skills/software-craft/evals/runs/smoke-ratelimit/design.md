# Design brief: token-bucket rate limiter

## Task

Add a dependency-free token-bucket rate limiter that callers in `errors/py` can use to throttle retries. `TokenBucket(capacity, refill_rate, clock=time.monotonic)` starts full, refills continuously at `refill_rate` tokens per second up to `capacity`, and `try_acquire(n=1) -> bool` either takes `n` tokens and returns `True` or takes none and returns `False`. The clock is injected so that tests control time.

Write zone:
- `errors/py/ratelimit.py`
- `errors/py/test_ratelimit.py`

## Stack

- Python: `errors/py/settings.py` imports `tomllib`, so the package already requires Python 3.11 or later; the local `python3` is 3.15.2. No `pyproject.toml`, `setup.cfg`, `tox.ini`, `pytest.ini` or `conftest.py` exists anywhere in the repository, so no formatter, linter, type checker or `requires-python` is configured.
- Test framework: `tests/python/requirements.txt` pins `pytest==8.3.3`, the only test dependency the repository declares. pytest is not installed for the local `python3`, so the implementation runs `uv run --no-project --with pytest==8.3.3 python -m pytest errors/py/test_ratelimit.py` from the repository root; `uv` is on the PATH at `/opt/homebrew/bin/uv`, and that command resolved pytest 8.3.3 on Python 3.14.7 in a check run from outside the tree.
- Imports in tests: `tests/python/test_profiles.py` imports the module under test by its bare name (`from profiles import ...`), which works because the directory holds no `__init__.py` and pytest's default `prepend` import mode puts the test file's directory on `sys.path`. `errors/py` holds no `__init__.py` either, so the test imports `from ratelimit import TokenBucket`.
- Test style: `tests/python/test_checkout.py` and `tests/python/test_profiles.py` use plain module-level `test_<behaviour>` functions with bare `assert`, no test classes and no fixtures, and a comment only where a choice needs its reason. The repository declares no pytest marker for test size; `tests/python/test_markdown_renderer_integration.py` sets its integration test apart by the file name alone.
- Module idioms: `errors/py/ledger.py` and `errors/py/settings.py` open with a one-line module docstring, import only the standard library, and name an error by the operation then the cause in an f-string (`f"debit {amount} from account {account.id}: balance is {account.balance}"`). `errors/py/profiles.py` raises the built-in `ValueError` for a rejected input value. The neighbouring modules carry no type annotations; the task's signature gives `try_acquire` a `-> bool` annotation, so the new module annotates its public signatures.

## Design

`errors/py/ratelimit.py:TokenBucket` grants or refuses requests for tokens so that, over any interval, its callers take at most `capacity` tokens plus `refill_rate` tokens per second of that interval. It hides the current token count, the clock reading of the last refill and the lock that guards both; a caller sees only the boolean answer of `try_acquire`. The module imports `math`, `threading` and `time` from the standard library and nothing else.

Operations:
- `errors/py/ratelimit.py:TokenBucket#__init__(capacity: float, refill_rate: float, clock: Callable[[], float] = time.monotonic)` — builds a full bucket and reads the clock once as the base of the first refill; the caller passes a finite `capacity` of at least 1 token, a finite `refill_rate` above 0 tokens per second, and a clock that returns seconds as a float and never decreases.
- `errors/py/ratelimit.py:TokenBucket#try_acquire(n: int = 1) -> bool` — returns `True` after taking `n` tokens, or `False` after taking none; the caller passes `1 <= n <= capacity`.

Data flow: a caller passes `n` to `errors/py/ratelimit.py:TokenBucket#try_acquire`, which checks `n` against the capacity, then under the lock reads the clock once, adds `(reading - last reading) * refill_rate` tokens capped at `capacity`, stores the reading as the new base, and takes `n` tokens if the bucket holds at least `n`. A refused call keeps the refill it just measured, so time spent between refused calls is never lost.

Clock readings and `refill_rate` stay floats in seconds: the task fixes `time.monotonic` as the clock, and the standard library offers no instant type for a monotonic clock. The docstrings state the unit of each.

Invariants:
- `0 <= tokens <= capacity` holds after the constructor and after every return or raise of `try_acquire`; a call that raises leaves the token count and the base reading unchanged.
- The base reading never decreases.
- `capacity` and `refill_rate` are finite, so every token count the bucket computes is finite.
- Token arithmetic is binary floating point: a request that lands exactly on a refill boundary after fractional steps can fall one rounding step short and be refused until the clock moves on. Tests choose steps and rates that binary floating point represents exactly (0.25 s, 0.5 s, 2 tokens per second).

### Decisions

1. What a request that no call can ever satisfy returns. chosen: `ValueError` — for `n` below 1 or above `capacity` at the call, and for a `capacity` below 1 or a `refill_rate` of 0 or less at construction, because a retry caller reads `False` as "not yet" and for these requests no later call succeeds. alternative: returning `False` for them keeps the task's two outcomes but hands a retry caller a refusal that never lifts, and its retry loop then runs without end.
2. How concurrent callers share one bucket. chosen: one `threading.Lock`, held from the clock read through the take, because Python switches threads between bytecodes, so two unlocked calls on a bucket can both pass the token check before either subtracts, and a limiter that throttles retries is shared by the callers it throttles; the clock is read inside the lock so that readings reach the refill in the order they were taken and decision 3 never fires on a reading another thread merely applied late. alternative: an unlocked bucket documented as single-threaded leaves that over-grant to any caller who shares it across threads, and nothing in the type detects the sharing.
3. What a clock reading below the previous one does. chosen: `try_acquire` raises `ValueError` naming both readings and changes nothing, because `time.monotonic` never decreases, so a decrease means the caller injected a clock that breaks the documented contract, such as `time.time` stepping back under a time-server correction. alternative: treating the decrease as zero elapsed time hides that wrong clock as a silent stop of refills for as long as the step back lasts.

## Failure paths

- `capacity` not finite or below 1 (`NaN` included): `TokenBucket(...)` raises `ValueError` naming `capacity` and its value, and no bucket is created.
- `refill_rate` not finite or not above 0 (`NaN` included): `TokenBucket(...)` raises `ValueError` naming `refill_rate` and its value, and no bucket is created.
- `capacity` or `refill_rate` not a real number, such as a string: the `TypeError` of `math.isfinite` propagates unchanged.
- `n` below 1 or above `capacity` (`NaN` included): `try_acquire` raises `ValueError` naming `n` and the capacity before it reads the clock, and takes no tokens.
- The clock returns a reading below the base reading: `try_acquire` raises `ValueError` naming both readings and leaves the token count and the base reading unchanged.
- The clock itself raises: its exception propagates unchanged out of the constructor or `try_acquire`, the `with` block releases the lock, and the bucket keeps its state.
- Fewer than `n` tokens available: `try_acquire` returns `False`, takes no tokens and logs nothing; the caller decides whether to log or wait.

## Tests

- `errors/py/test_ratelimit.py::test_new_bucket_of_capacity_one_grants_one_token` — guards: the bucket starts full and a `capacity` of 1 is accepted; catches: a bucket that starts empty, the capacity bound shifted to `capacity > 1`, or the request bound written as `n < capacity`; size: small
- `errors/py/test_ratelimit.py::test_refused_request_takes_no_tokens` — guards: `False` takes no tokens (capacity 3: take 2 grants, take 2 is refused, take 1 grants); catches: a refused call that subtracts its request or empties the bucket, or a missing check that grants 2 tokens from 1; size: small
- `errors/py/test_ratelimit.py::test_tokens_refill_continuously_at_refill_rate` — guards: refill at `refill_rate` tokens per second between refused calls (capacity 2, rate 2 per second, emptied at 0 s: refused at 0.25 s, granted at 0.5 s); catches: refill computed as elapsed time divided by the rate or counted in whole seconds, and a refused call that moves the base reading without keeping the refill it measured; size: small
- `errors/py/test_ratelimit.py::test_refill_stops_at_capacity` — guards: refill stops at `capacity` (capacity 2, rate 1 per second, emptied at 0 s: at 10 s take 2 grants and take 1 is refused); catches: the cap at `capacity` removed; size: small
- `errors/py/test_ratelimit.py::test_clock_reading_below_previous_raises` — guards: a decreasing clock reading raises `ValueError`; catches: the decrease check removed, so the reading is applied as negative elapsed time; size: small
- `errors/py/test_ratelimit.py::test_try_acquire_rejects_n_below_one` — guards: `n < 1` raises `ValueError`; catches: the lower bound shifted to `n >= 0`; size: small
- `errors/py/test_ratelimit.py::test_try_acquire_rejects_n_above_capacity` — guards: `n > capacity` raises `ValueError` (capacity 3, `n` 4); catches: a request above capacity answered with `False`, or the upper bound shifted to `n <= capacity + 1`; size: small
- `errors/py/test_ratelimit.py::test_constructor_rejects_capacity_outside_finite_at_least_one` — guards: `capacity` below 1 or not finite raises `ValueError`, parametrized over 0.5, `math.inf` and `math.nan`; catches: the bound lowered to `capacity > 0`, the finiteness check missing, or a check written as `capacity < 1` that lets `NaN` through; size: small
- `errors/py/test_ratelimit.py::test_constructor_rejects_refill_rate_outside_finite_positive` — guards: `refill_rate` of 0 or less or not finite raises `ValueError`, parametrized over 0, `math.inf` and `math.nan`; catches: the bound loosened to `refill_rate >= 0`, the finiteness check missing, or a check written as `refill_rate <= 0` that lets `NaN` through; size: small
- `errors/py/test_ratelimit.py::test_concurrent_call_waits_for_the_call_in_progress` — guards: the lock of decision 2 (the injected clock, on the first call's reading, starts a second thread that calls `try_acquire`, waits until that thread has started, then waits up to 50 ms for it to read the clock, and the test asserts it did not); catches: the lock removed, or the clock read outside it; size: larger — mutual exclusion shows only as a second thread staying blocked, which takes a real second thread and a bounded real wait of 50 ms

## Steps

1. implement — `errors/py/ratelimit.py`: `TokenBucket` with its constructor (full bucket, one clock reading) and `try_acquire` (refill from elapsed time capped at `capacity`, take or refuse), the state under one `threading.Lock` with the clock read inside it.
2. handle-errors — `errors/py/ratelimit.py`: the `ValueError` checks of `## Failure paths` for `capacity`, `refill_rate`, `n` and a decreasing clock reading, each made before any state changes, with messages that name the operation, then the value and the bound it breaks, as `errors/py/ledger.py` names its errors.
3. test — `errors/py/test_ratelimit.py`: the ten tests of `## Tests`, driven by a fake clock the test advances; no test reads the real clock or sleeps, and only the concurrency test waits, on events under its 50 ms bound.
4. document — `errors/py/ratelimit.py`: a one-line module docstring; the docstring of `TokenBucket` states the units (tokens, tokens per second, seconds), the ranges of `capacity` and `refill_rate`, the clock's non-decreasing contract and that one bucket is safe to share between threads; the docstring of `try_acquire` states both outcomes and each `ValueError` with its condition.

## Out of scope

- Reserved specialty, concurrency correctness beyond one lock: sharing a bucket between processes, an `asyncio` caller that awaits tokens, and a blocking `acquire` that sleeps until tokens arrive are not designed; the bucket is safe between threads of one process through one `threading.Lock` only.
- Proposal outside the write zone: wire `TokenBucket` into its first retry caller in `errors/py`. No retry loop exists there yet (`errors/py/jobs.py` runs each queued job once), so the class lands without a user, and a reviewer applying CHG-16 will ask for that caller in the same series.
- Proposal outside the write zone: a pytest configuration at the repository root that registers a `larger` marker, so the concurrency test can carry it; the repository has no pytest configuration file today, and the write zone admits none.
- Proposal outside the write zone: a `requirements.txt` for `errors/py` pinning `pytest==8.3.3`, as `tests/python/requirements.txt` does for its directory, so the run command does not borrow the pin from another directory.
