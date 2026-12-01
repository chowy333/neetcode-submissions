import heapq

class KthLargest:
    def __init__(self, k, nums):
        
        self.k = k
        self.nums = nums
        self.heap = []

        for i in range(len(nums)):
            heapq.heappush(self.heap, nums[i])
        
    def add(self, val):
        heapq.heappush(self.heap, val)

        while len(self.heap) > self.k:
            heapq.heappop(self.heap)
        
        return min(self.heap)




