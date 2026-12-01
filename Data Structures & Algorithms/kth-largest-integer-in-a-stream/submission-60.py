import heapq

class KthLargest:
    def __init__(self, k, nums):
        self.k = k
        heapq.heapify(nums)
        self.h = nums
        
    def add(self, val):
        
        heapq.heappush(self.h, val)
        
        while len(self.h) > self.k:
            heapq.heappop(self.h)
        
        return self.h[0]

   

