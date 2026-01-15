import time

class SlidingWindowCounter:
    def __init__(self, capacity, window_size):
        self.capacity = capacity
        self.window_size = window_size
        self.previous_window_count = 0
        self.current_window_count = 0
        self.current_window_start = time.time()

    def allow_request(self):
        now = time.time()
        elapsed = now - self.current_window_start

        if elapsed >= self.window_size:
            self.previous_window_count = self.current_window_count
            self.current_window_start = now
            self.current_window_count = 0
            elapsed = 0

        overlap = (self.window_size - elapsed) / self.window_size
        effective_count = overlap * self.previous_window_count + self.current_window_count

        if effective_count < self.capacity:
            self.current_window_count += 1
            return True

        return False

if __name__ == '__main__':
    limiter = SlidingWindowCounter(capacity=5, window_size=10)

    for i in range(50):
        allowed = limiter.allow_request()
        print(f"{i + 1} request -> allowed={allowed}")
        time.sleep(1)








