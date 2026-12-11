# Design: token-bucket rate limiter

## Task

Add a token-bucket rate limiter with a capacity and a refill rate in tokens per second. Acquiring `n` tokens removes them and succeeds when the bucket holds at least `n`, and otherwise fails without blocking; calls from several threads are safe. Done when the tests pass. Write zone: `errors/py/ratelimit.py`, `errors/py/test_ratelimit.py`. The brief runs past a page for the thread-safety decision: the local `python3` runs with the GIL, under which a missing lock rarely over-grants, so its test needs a clock that holds each caller to make the race observable.

## Design

`errors/py/ratelimit.py:TokenBucket` is a flat module beside its siblings `jobs.py` and `ledger.py`, which are flat modules too. It holds the token count, the time of the last refill and one `threading.Lock`, and hides all three from its callers. Its operations:

- `errors/py/ratelimit.py:TokenBucket#__init__(capacity, rate, *, clock=time.monotonic)` — `capacity` in tokens and `rate` in tokens per second, each a finite number above 0. `clock` returns seconds, never decreases and never calls back into the bucket. The bucket starts full and reads `clock` once.
- `errors/py/ratelimit.py:TokenBucket#try_acquire(n) -> bool` — `n` is a finite number with `0 < n <= capacity`. Under the lock the method reads `clock`, adds `(now - last) * rate` tokens capped at `capacity`, and sets `last = now`. When the bucket holds at least `n`, it removes `n` and returns `True`. Otherwise it returns `False` and removes nothing.

Data flow: the caller passes `n` to `try_acquire`, which reads the time from `clock` and returns the boolean. Tokens are floats, because refill adds fractions.

Invariants: `0 <= tokens <= capacity` holds after every call. Every clock read and every read or write of the token count and of `last` happens while the bucket holds its lock, so the clock is never called from two threads at once and `last` advances in clock order. `errors/py/test_ratelimit.py:FakeClock` stands in for `clock` in the tests: a settable `now` and, for the thread test, an optional hold that records how many callers are inside it at once.

### Decisions

- acquire the bucket cannot cover now — chosen: return `False` and keep the refilled tokens; because: the task makes this an ordinary outcome that must not block, and `threading.Semaphore.acquire(blocking=False)` reports the same case with `False`
- `n > capacity`, or `capacity`, `rate` or `n` outside the finite numbers above 0 — chosen: raise `ValueError` naming the argument and its value; because: no refill ever covers `n > capacity`, so `False` would let a caller retry forever without a signal, and NaN or infinity turn `min` and `elapsed * rate` into NaN or order-dependent results
- time source — chosen: keyword-only `clock` parameter defaulting to `time.monotonic`; because: refill depends on elapsed seconds, the monotonic clock does not jump with wall-clock changes, and tests advance a fake clock instead of sleeping
- refill — chosen: lazy, computed from elapsed time inside each `try_acquire`; because: the count matters only at acquisition, and a background refill thread would add a start and stop lifecycle the task does not ask for
- thread safety — chosen: one `threading.Lock` per bucket held across the clock read, refill, comparison and deduction; because: all four read or write the same two fields, a check and deduction split across threads can grant the same tokens twice, and a timestamp read outside the lock can land after a later one and move `last` backwards

Cards: ARCH-12, PY-48, DSN-13, DSN-74, CHG-16, TST-56, TST-57, TST-59

## Failure paths

- `capacity` not a finite number above 0 (0, negative, NaN, infinity) → `__init__` raises `ValueError` naming `capacity` and its value.
- `rate` not a finite number above 0 → `__init__` raises `ValueError` naming `rate` and its value.
- `n` not a finite number above 0, or above `capacity` → `try_acquire` raises `ValueError` naming `n` and `capacity`, checked before the lock, state unchanged.
- bucket holds fewer than `n` tokens after refill → `try_acquire` returns `False`, removes nothing, logs nothing.
- an argument that does not compare with numbers (`None`, a string) → the `TypeError` of Python's comparison propagates unchanged.
- `clock` raises → the exception propagates from `__init__` or `try_acquire`; the `with` block releases the lock and the state stays as before the call.

## Tests

- `errors/py/test_ratelimit.py::test_acquire_removes_n_while_bucket_holds_n_and_otherwise_returns_false` — guards: a new bucket starts full, `try_acquire` removes `n` and returns `True` while the bucket holds at least `n`, else returns `False` removing nothing (frozen clock, capacity 3: acquire 2 → True, 2 → False, 1 → True); catches: the bucket starting empty, `tokens >= n` changed to `tokens > n`, the deduction skipped on success, a failed acquire removing tokens, or a failed acquire waiting for refill (the frozen clock never refills); size: small
- `errors/py/test_ratelimit.py::test_refill_adds_rate_times_elapsed_seconds` — guards: refill adds `rate × elapsed` since the previous call, failed calls included (capacity 4, rate 2: acquire 4 at 0 s → True, 2 at 0.5 s → False, 2 at 1 s → True, 1 at 1 s → False); catches: refill missing, refill not multiplied by `rate`, `last` advanced only on success (elapsed time counted twice), or `n <= capacity` shifted to `n < capacity`; size: small
- `errors/py/test_ratelimit.py::test_refill_stops_at_capacity` — guards: the token count never exceeds `capacity` (capacity 2, rate 10, full at 0 s, at 10 s: acquire 2 → True, 1 → False); catches: the cap at `capacity` dropped; size: small
- `errors/py/test_ratelimit.py::test_rejects_capacity_outside_positive_finite_numbers` — guards: the `capacity` failure path, cases `0`, `math.inf`, `math.nan`; catches: `capacity > 0` shifted to `capacity >= 0`, the finiteness check dropped, or a check written as the rejection `capacity <= 0` that NaN passes; size: small
- `errors/py/test_ratelimit.py::test_rejects_rate_outside_positive_finite_numbers` — guards: the `rate` failure path, cases `0`, `math.inf`, `math.nan`; catches: `rate > 0` shifted to `rate >= 0`, the finiteness check dropped, or a rejection `rate <= 0` that NaN passes; size: small
- `errors/py/test_ratelimit.py::test_try_acquire_rejects_n_outside_zero_to_capacity` — guards: the `n` failure path, cases `0`, `math.nan`, `capacity + 1`; catches: `n > 0` shifted to `n >= 0`, a NaN `n` reaching the comparison and returning `False`, or `n > capacity` returning `False` instead of raising; size: small
- `errors/py/test_ratelimit.py::test_concurrent_acquires_grant_only_available_tokens_one_clock_reader_at_a_time` — guards: the thread-safety invariant (8 threads released by a `threading.Barrier` each call `try_acquire(1)` on a capacity-5 bucket whose frozen clock holds each caller 2 ms → exactly 5 `True` results and at most one caller inside the clock at once, the constructor's clock read made before the hold is switched on); catches: the lock removed, or the clock read moved before the lock is taken; size: larger, it starts real threads and holds each clock call for a real wait to open the race window, which a single-threaded test cannot observe

## Steps

1. `implement` — `errors/py/ratelimit.py` — `TokenBucket.__init__` (full bucket, first clock read, the lock) and `TokenBucket.try_acquire` (lazy refill capped at capacity, comparison and deduction under the lock); adds the acquire and refill behaviour.
2. `handle-errors` — `errors/py/ratelimit.py` — the `ValueError` checks on `capacity`, `rate` and `n` from `## Failure paths`, `n` checked before the lock; adds the failure paths.
3. `test` — `errors/py/test_ratelimit.py` — `FakeClock` and the seven tests of `## Tests`, plain pytest functions importing `from ratelimit import TokenBucket` as `tests/python/test_checkout.py` imports its module; adds the tests.
4. `document` — `errors/py/ratelimit.py` — module docstring and `TokenBucket` docstring stating the units, the clock contract (seconds, non-decreasing, called only under the lock, never calling back into the bucket) and thread safety; preserves behaviour.

## Out of scope

- Reserved specialties: none met. One `threading.Lock` is the plain stdlib idiom, and lock-free or contention tuning is not asked for.
- No caller of `TokenBucket` exists in the tree and the task names none, so the tests are its only use; wiring a caller lies outside the write zone.
- No test configuration covers `errors/py`, and the system `python3` has no pytest; `tests/python/requirements.txt` pins `pytest==8.3.3`, which the implementation can run through `uvx`.
