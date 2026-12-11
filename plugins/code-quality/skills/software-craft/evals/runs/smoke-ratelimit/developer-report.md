I implemented the confirmed brief `craft/design.md`; its 13 test cases pass in 0.08 s. I made no commits, and the tree has no changes outside the write zone.

**1. What changed**

| `path:Symbol` | Change |
|--|--|
| `errors/py/ratelimit.py:_require_positive_finite` | Raises `ValueError` naming the argument when its value is not a finite number above 0. |
| `errors/py/ratelimit.py:TokenBucket#__init__` | Starts the bucket full, reads `clock` once (default `time.monotonic`, keyword-only) and creates one `threading.Lock`. |
| `errors/py/ratelimit.py:TokenBucket#try_acquire` | Checks that `n` is finite with `0 < n <= capacity` before taking the lock. Under the lock it reads the clock, adds the lazy refill capped at capacity, sets `last`, compares and deducts. Returns `True` or `False`. |
| `errors/py/ratelimit.py` docstrings | State the units, the clock contract (seconds, never decreasing, called only under the lock, never calling back into the bucket), thread safety and the `ValueError` cases. |
| `errors/py/test_ratelimit.py:FakeClock` | A settable clock with an optional hold that records the most callers inside it at once. |
| `errors/py/test_ratelimit.py` | The seven tests of `## Tests`. The three rejection tests are parametrized over the brief's cases, giving 13 test cases in all. |

**2. Cards applied:** ARCH-12, PY-48, DSN-13, DSN-74, CHG-16, ERR-03, ERR-06, API-04, CODE-67, CODE-05, PY-145, TST-13, TST-15, TST-21, TST-26, TST-39, TST-56, TST-57, TST-59.

**3. Test commands, all run from `errors/py`**

| Command | Result |
|--|--|
| `uvx --from pytest==8.3.3 pytest -q -p no:cacheprovider test_ratelimit.py`, before `ratelimit.py` existed | `ModuleNotFoundError: No module named 'ratelimit'` and `1 error in 0.04s`: every new test failed before the change. |
| Same command with `--durations=3`, after the implementation; this is the whole-suite run, since `errors/py` has no other tests | `13 passed in 0.08s`. The slowest case is the thread test at 0.07 s. It runs slower than a small test because it starts 8 real threads and each clock call waits 2 ms under the lock. |
| The thread test alone, repeated 30 times in one process through `pytest.main` | `FAILS 0`. I repeated it because it waits on 8 threads behind a `threading.Barrier`. |

**4. Not verified**
- No mutation tool is configured. I checked each test's `catches:` by reading the test against the fault it names, not by running mutants.
- I did not run the repository's `tests/python` suite. It does not import `errors/py`, and no test configuration covers that directory.

**5. Deviations from the brief:** none.

**6. Reserved specialty:** none met. One `threading.Lock` per bucket is the plain standard-library idiom.

**7. Open questions:** none.