import time

class FixedWindowRateLimitter:
    def __init__(self, limit, window_seconds):
        self.limit = limit
        self.window_size = window_seconds
        self.counter = 0
        self.window_start_time = time.time()

    def allow_request(self):
        curr_time = time.time()
        elapsed = curr_time - self.window_start_time
        if elapsed > self.window_size:
            self.counter = 0
            self.window_start_time = curr_time

        if self.counter < self.limit:
            self.counter += 1
            return True

        return False

class RateLimiterManager:
    def __init__(self, limit, window_seconds):
        self.limit = limit
        self.window_size = window_seconds
        self.limitter={}

    def allow(self,userId):
        if userId not in self.limitter:
            self.limitter[userId] = FixedWindowRateLimitter(self.limit, self.window_size)
        return self.limitter[userId].allow_request()

def test_all_users_have_single_rate_limitter():
    limit = 3
    window_size = 5
    rate_limitter = FixedWindowRateLimitter(limit, window_size)
    for i in range(10):
        print(rate_limitter.allow_request())
        time.sleep(1)

def test_all_users_have_multiple_rate_limitter():
    manager = RateLimiterManager(limit=3, window_seconds=5)

    requests = [
        "user1", "user1", "user1",
        "user2", "user2",
        "user1",
        "user2", "user2", "user2",
        "user1"
    ]

    for key in requests:
        print(key, manager.allow(key))
        time.sleep(1)
if __name__ == '__main__':
    test_all_users_have_multiple_rate_limitter()

