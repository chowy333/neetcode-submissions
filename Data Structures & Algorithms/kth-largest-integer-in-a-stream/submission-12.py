import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):

        self.k = k
        self.nums = nums
        self.n = len(nums)
        self.h = []

        for i in range(self.n):
            heapq.heappush(self.h, nums[i])
        
        while len(self.h) > self.k:
            heapq.heappop(self.h)

    def add(self, val: int) -> int:
        
        heapq.heappush(self.h, val)

        while len(self.h) > self.k:
            heapq.heappop(self.h)

        return self.h[0]

    