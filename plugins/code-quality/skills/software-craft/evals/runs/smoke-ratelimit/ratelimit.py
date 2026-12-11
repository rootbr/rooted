"""Token-bucket rate limiter for throttling retries."""
import math
import threading
import time
from collections.abc import Callable


class TokenBucket:
    """Grants requests for tokens at a sustained rate with a bounded burst.

    Over any interval, callers take at most `capacity` tokens plus `refill_rate`
    tokens per second of that interval. The bucket starts full and refills
    continuously up to `capacity`.

    `capacity` is a token count, finite and at least 1. `refill_rate` is in tokens
    per second, finite and above 0. `clock` returns seconds as a float and never
    decreases, as `time.monotonic` does.

    One bucket is safe to share between threads of one process.
    """

    def __init__(
        self,
        capacity: float,
        refill_rate: float,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        if not math.isfinite(capacity):
            raise ValueError(f"create token bucket: capacity {capacity!r} is not finite")
        if not capacity >= 1:
            raise ValueError(f"create token bucket: capacity {capacity!r} is below 1")
        if not math.isfinite(refill_rate):
            raise ValueError(f"create token bucket: refill_rate {refill_rate!r} is not finite")
        if not refill_rate > 0:
            raise ValueError(f"create token bucket: refill_rate {refill_rate!r} is not above 0")
        self._capacity = capacity
        self._refill_rate = refill_rate
        self._clock = clock
        self._tokens = capacity
        self._last_reading = clock()
        self._lock = threading.Lock()

    def try_acquire(self, n: int = 1) -> bool:
        """Take `n` tokens and return True, or take none and return False.

        Raises ValueError, taking no tokens, when `n` is below 1 or above the
        capacity, since no later call could grant it, and when the clock returns a
        reading below the previous one.
        """
        if not n >= 1:
            raise ValueError(f"acquire {n!r} tokens: the request is below 1")
        if not n <= self._capacity:
            raise ValueError(f"acquire {n!r} tokens: the request exceeds capacity {self._capacity!r}")
        # The clock is read under the lock so that readings reach the refill in the
        # order they were taken; a reading applied late would look like a clock step back.
        with self._lock:
            reading = self._clock()
            if reading < self._last_reading:
                raise ValueError(
                    f"acquire {n!r} tokens: clock reading {reading!r} is below the previous reading {self._last_reading!r}"
                )
            refilled = self._tokens + (reading - self._last_reading) * self._refill_rate
            self._tokens = min(self._capacity, refilled)
            self._last_reading = reading
            if self._tokens < n:
                return False
            self._tokens -= n
            return True
