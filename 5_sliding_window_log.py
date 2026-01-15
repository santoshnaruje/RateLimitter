import time
from collections import deque


class SlidingWindowLog:
    def __init__(self, limit, window_size):
        self.limit = limit
        self.window_size = window_size
        self.logs = deque()

    def allow_request(self):

        now = time.time()

        while self.logs and self.logs[0] <= now - self.window_size:
            self.logs.popleft()

        if len(self.logs) < self.limit:
            self.logs.append(now)
            return True

        return False


if __name__ == '__main__':

    limiter = SlidingWindowLog(limit=5, window_size=10)

    for i in range(12):
        allowed = limiter.allow_request()
        print(f"{i + 1:02d} | allowed={allowed} | logs_count={len(limiter.logs)}")
        time.sleep(1)
