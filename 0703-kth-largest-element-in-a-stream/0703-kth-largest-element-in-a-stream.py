import heapq

class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.ans = []

        # Push up to k elements safely even if len(nums) < k
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        if len(self.ans) < self.k:
            heapq.heappush(self.ans, val)
        elif self.ans[0] < val:
            heapq.heapreplace(self.ans, val)  # Faster single-step heappop + heappush

        return self.ans[0]