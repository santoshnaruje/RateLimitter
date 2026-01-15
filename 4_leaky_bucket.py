from collections import deque
import time

class LeakyBucketAlgorithm:
    def __init__(self, capacity,leak_rate):
        self.capacity = capacity
        self.leak_rate = leak_rate
        self.buckets = deque(maxlen=capacity)
        self.last_leak_time = time.time()

    def allow_request(self):

        now = time.time()
        elapsed = now - self.last_leak_time
        leaked_requests = int(elapsed * self.leak_rate)

        while len(self.buckets) > 0 and leaked_requests > 0:
            self.buckets.popleft()
            leaked_requests -= 1

        if leaked_requests >= 0:
            self.last_leak_time += int(elapsed * self.leak_rate) / self.leak_rate
        if len(self.buckets) == self.capacity:
            return False

        if len(self.buckets) < self.capacity:
            self.buckets.append(now)
            return True

        return False


if __name__ =='__main__':
    lb = LeakyBucketAlgorithm(capacity=5, leak_rate=1)
    for i in range(30):
        allowed = lb.allow_request()
        print(f"Request {i + 1} -> {'✅ Allowed' if allowed else '❌ Blocked'}")
        time.sleep(0.2)






