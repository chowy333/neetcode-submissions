"""
- Checklist
# includes duplicates

- test cases
1 2 3 3 "3", k = 3 return 3
1 2 3 3 3 "5", k = 3 return 3

-3 -1 -3 -2 -3  

- Solutions
use min heap
1 2 3 4 5 k = 3

"""

import heapq

class KthLargest():
    def __init__(self, k:int, nums: List[int]):
        self.k = k

        if not nums:
            self.max_heap = []
        else:
            self.max_heap = nums
            heapq.heapify(self.max_heap)

    def add(self, val:int)->int:

        heapq.heappush(self.max_heap, val)
        l = len(self.max_heap)
        for i in range(l-self.k):
            heapq.heappop(self.max_heap)

        return self.max_heap[0]

    
