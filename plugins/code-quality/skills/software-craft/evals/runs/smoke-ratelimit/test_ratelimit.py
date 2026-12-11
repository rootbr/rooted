import math
import threading
import time

import pytest

from ratelimit import TokenBucket


class FakeClock:
    """A settable clock; with `hold_seconds` set, each call waits that long and
    `max_callers_inside` records the most callers inside a call at once."""

    def __init__(self, now=0.0):
        self.now = now
        self.hold_seconds = 0.0
        self.max_callers_inside = 0
        self._callers_inside = 0
        self._count_lock = threading.Lock()

    def __call__(self):
        with self._count_lock:
            self._callers_inside += 1
            self.max_callers_inside = max(self.max_callers_inside, self._callers_inside)
        if self.hold_seconds:
            time.sleep(self.hold_seconds)
        with self._count_lock:
            self._callers_inside -= 1
        return self.now


def test_acquire_removes_n_while_bucket_holds_n_and_otherwise_returns_false():
    bucket = TokenBucket(3, 1, clock=FakeClock())

    assert bucket.try_acquire(2) is True
    assert bucket.try_acquire(2) is False
    assert bucket.try_acquire(1) is True


def test_refill_adds_rate_times_elapsed_seconds():
    clock = FakeClock()
    bucket = TokenBucket(4, 2, clock=clock)

    assert bucket.try_acquire(4) is True
    clock.now = 0.5
    assert bucket.try_acquire(2) is False
    clock.now = 1.0
    assert bucket.try_acquire(2) is True
    assert bucket.try_acquire(1) is False


def test_refill_stops_at_capacity():
    clock = FakeClock()
    bucket = TokenBucket(2, 10, clock=clock)

    clock.now = 10.0
    assert bucket.try_acquire(2) is True
    assert bucket.try_acquire(1) is False


@pytest.mark.parametrize("capacity", [0, math.inf, math.nan])
def test_rejects_capacity_outside_positive_finite_numbers(capacity):
    with pytest.raises(ValueError, match="capacity"):
        TokenBucket(capacity, 1, clock=FakeClock())


@pytest.mark.parametrize("rate", [0, math.inf, math.nan])
def test_rejects_rate_outside_positive_finite_numbers(rate):
    with pytest.raises(ValueError, match="rate"):
        TokenBucket(1, rate, clock=FakeClock())


@pytest.mark.parametrize("n", [0, math.nan, 4])
def test_try_acquire_rejects_n_outside_zero_to_capacity(n):
    bucket = TokenBucket(3, 1, clock=FakeClock())

    with pytest.raises(ValueError, match="n="):
        bucket.try_acquire(n)


def test_concurrent_acquires_grant_only_available_tokens_one_clock_reader_at_a_time():
    clock = FakeClock()
    bucket = TokenBucket(5, 1, clock=clock)
    clock.hold_seconds = 0.002
    thread_count = 8
    barrier = threading.Barrier(thread_count)
    results = []
    results_lock = threading.Lock()

    def acquire_one():
        barrier.wait()
        granted = bucket.try_acquire(1)
        with results_lock:
            results.append(granted)

    threads = [threading.Thread(target=acquire_one) for _ in range(thread_count)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    assert results.count(True) == 5
    assert clock.max_callers_inside == 1
