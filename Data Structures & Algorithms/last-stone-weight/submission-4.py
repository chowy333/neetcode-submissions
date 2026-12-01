import heapq 

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        self.h = []

        if len(stones) == 1:
            return stones[0]

        for i in stones:
            heapq.heappush(self.h, -i)
        
        while len(self.h) > 1:
            first = -heapq.heappop(self.h)
            second = -heapq.heappop(self.h)
            if first == second:
                continue
            else:
                heapq.heappush(self.h, second-first)
        
        if len(self.h) == 0:
            return 0
        else:
            return -self.h[0]

