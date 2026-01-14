
import time

class TokenBucket:
    def __init__(self,capacity,refill_rate, refill_interval):
        self.capacity = capacity
        self.refill_rate= refill_rate
        self.refill_interval = refill_interval
        self.available_tokens = capacity
        self.last_refill_time = time.time()

    def allow_request(self):

        elapsed_time = time.time() - self.last_refill_time
        if elapsed_time > self.refill_interval:
            elapsed_interval = int (elapsed_time // self.refill_interval)
            self.available_tokens = min(self.capacity ,self.available_tokens + elapsed_interval * self.refill_rate)
            self.last_refill_time = elapsed_interval * self.refill_interval

        if self.available_tokens >=1:
            self.available_tokens -= 1
            return True

        return False


if __name__=="__main__":
    bucket = TokenBucket(capacity=5, refill_rate=2, refill_interval=1)

    print("Sending 10 requests instantly:")
    for i in range(10):
        print(i + 1, bucket.allow_request())
