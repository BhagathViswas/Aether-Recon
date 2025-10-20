"""
Async token-bucket limiter. Use as:
async with AsyncRateLimiter(permits=1, rate=5): ...
This simple implementation delays to enforce 'rate' permits per second.
"""
import asyncio
import time

class AsyncRateLimiter:
    def __init__(self, rate: float = 5.0):
        """
        rate: permits per second (float)
        """
        self.rate = max(0.0001, rate)
        self._interval = 1.0 / self.rate
        self._lock = asyncio.Lock()
        self._last = 0.0

    async def __aenter__(self):
        async with self._lock:
            now = time.monotonic()
            elapsed = now - self._last
            if elapsed < self._interval:
                await asyncio.sleep(self._interval - elapsed)
            self._last = time.monotonic()
        return self

    async def __aexit__(self, exc_type, exc, tb):
        return False
