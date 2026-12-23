"""
- checklist
non negative integer value
emply list (X)
duplicates allowed

- test case
2 3 6 2 4
2 3 2 2 2
1 2 2 2
1 2
1

Solution
use max heap O(nlogn)
 
2 3 6 4
-2 -2 -3
-1 -2
-1
"""


import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        # building max heap
        max_heap = [-stone for stone in stones]
        heapq.heapify(max_heap)
        # pop out two largest element
        while len(max_heap) > 1:
            first = heapq.heappop(max_heap)
            second = heapq.heappop(max_heap)
            # smash them togther and if remaining add to the max heap
            if first == second:
                continue
            else:
                heapq.heappush(max_heap, first-second)
            
        return -max_heap[0] if max_heap else 0

        # return the final element if none, then return 0
        