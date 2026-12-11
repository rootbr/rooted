"""Token-bucket rate limiting: non-blocking acquisition, safe across threads."""
import math
import threading
import time


def _require_positive_finite(name, value):
    if not (math.isfinite(value) and value > 0):
        raise ValueError(f"{name} must be a finite number above 0; got {name}={value!r}")


class TokenBucket:
    """A bucket of `capacity` tokens refilled at `rate` tokens per second.

    The bucket starts full. Refill is computed from elapsed time on each
    acquisition and stops at `capacity`. Every method is safe to call from
    several threads: one lock per bucket covers the clock read, the refill,
    the comparison and the deduction.

    `clock` returns seconds and never decreases; the bucket calls it only
    while holding its lock, so it must not call back into the bucket. An
    exception from `clock` propagates and leaves the bucket unchanged.

    Raises ValueError when `capacity` or `rate` is not a finite number above 0.
    """

    def __init__(self, capacity, rate, *, clock=time.monotonic):
        _require_positive_finite("capacity", capacity)
        _require_positive_finite("rate", rate)
        self._capacity = capacity
        self._rate = rate
        self._clock = clock
        self._lock = threading.Lock()
        self._tokens = float(capacity)
        self._last = clock()

    def try_acquire(self, n):
        """Remove `n` tokens and return True when the bucket holds at least `n`;
        otherwise return False, removing nothing and never blocking on refill.

        Raises ValueError when `n` is not a finite number with 0 < n <= capacity,
        since no refill could ever cover a larger `n`.
        """
        if not (math.isfinite(n) and 0 < n <= self._capacity):
            raise ValueError(
                f"n must be a finite number in (0, capacity]; got n={n!r}, capacity={self._capacity!r}"
            )
        with self._lock:
            now = self._clock()
            self._tokens = min(self._capacity, self._tokens + (now - self._last) * self._rate)
            self._last = now
            if self._tokens < n:
                return False
            self._tokens -= n
            return True
