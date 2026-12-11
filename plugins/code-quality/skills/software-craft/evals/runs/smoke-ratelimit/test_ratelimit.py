import math
import re
import threading

import pytest

from ratelimit import TokenBucket


class FakeClock:
    def __init__(self, now=0.0):
        self.now = now

    def __call__(self):
        return self.now


def test_new_bucket_of_capacity_one_grants_one_token():
    bucket = TokenBucket(1, 1, clock=FakeClock())
    assert bucket.try_acquire() is True


def test_refused_request_takes_no_tokens():
    bucket = TokenBucket(3, 1, clock=FakeClock())
    assert bucket.try_acquire(2) is True
    assert bucket.try_acquire(2) is False
    assert bucket.try_acquire(1) is True


def test_tokens_refill_continuously_at_refill_rate():
    clock = FakeClock()
    bucket = TokenBucket(2, 2, clock=clock)
    assert bucket.try_acquire(2) is True
    clock.now = 0.25
    assert bucket.try_acquire(1) is False
    clock.now = 0.5
    assert bucket.try_acquire(1) is True


def test_refill_stops_at_capacity():
    clock = FakeClock()
    bucket = TokenBucket(2, 1, clock=clock)
    assert bucket.try_acquire(2) is True
    clock.now = 10.0
    assert bucket.try_acquire(2) is True
    assert bucket.try_acquire(1) is False


def test_clock_reading_below_previous_raises():
    clock = FakeClock(5.0)
    bucket = TokenBucket(2, 1, clock=clock)
    clock.now = 4.0
    with pytest.raises(ValueError, match=re.escape("clock reading 4.0 is below the previous reading 5.0")):
        bucket.try_acquire()


def test_try_acquire_rejects_n_below_one():
    bucket = TokenBucket(3, 1, clock=FakeClock())
    with pytest.raises(ValueError, match="below 1"):
        bucket.try_acquire(0)


def test_try_acquire_rejects_n_above_capacity():
    bucket = TokenBucket(3, 1, clock=FakeClock())
    with pytest.raises(ValueError, match="exceeds capacity 3"):
        bucket.try_acquire(4)


@pytest.mark.parametrize("capacity", [0.5, math.inf, math.nan])
def test_constructor_rejects_capacity_outside_finite_at_least_one(capacity):
    with pytest.raises(ValueError, match="capacity"):
        TokenBucket(capacity, 1, clock=FakeClock())


@pytest.mark.parametrize("refill_rate", [0, math.inf, math.nan])
def test_constructor_rejects_refill_rate_outside_finite_positive(refill_rate):
    with pytest.raises(ValueError, match="refill_rate"):
        TokenBucket(1, refill_rate, clock=FakeClock())


def test_concurrent_call_waits_for_the_call_in_progress():
    # Mutual exclusion shows only as a second thread staying blocked, so this test
    # runs a real second thread and waits up to 50 ms for it to reach the clock.
    second_started = threading.Event()
    second_read_clock = threading.Event()
    readings = []
    second_entered_during_first = []
    bucket = None

    def call_from_second_thread():
        second_started.set()
        bucket.try_acquire()

    second = threading.Thread(target=call_from_second_thread)

    def clock():
        readings.append(None)
        if len(readings) == 2:
            second.start()
            second_started.wait(timeout=1.0)
            second_entered_during_first.append(second_read_clock.wait(timeout=0.05))
        elif len(readings) == 3:
            second_read_clock.set()
        return 0.0

    bucket = TokenBucket(2, 1, clock=clock)
    bucket.try_acquire()
    second.join(timeout=1.0)

    assert second_started.is_set()
    assert second_entered_during_first == [False]
