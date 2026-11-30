from datetime import datetime, timezone
from collections import deque
from threading import Lock

class SimpleRateLimiter:
    def __init__(self, limit=20, window_seconds=60):
        self.limit = limit
        self.window = window_seconds
        self.calls = {}
        self.lock = Lock()

    def allow(self, key):
        now = datetime.now(timezone.utc).timestamp()
        with self.lock:
            values = self.calls.setdefault(key, deque())
            while values and now - values[0] > self.window:
                values.popleft()
            if len(values) >= self.limit:
                return False
            values.append(now)
            return True

rate_limiter = SimpleRateLimiter()
