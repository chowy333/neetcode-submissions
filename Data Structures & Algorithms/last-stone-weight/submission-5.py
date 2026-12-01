import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        self.h = []
        n = len(stones)

        for i in range(n):
            heapq.heappush(self.h, -stones[i])
        
        while len(self.h) > 1:

            first = heapq.heappop(self.h)
            second = heapq.heappop(self.h)

            if first-second < 0:
                heapq.heappush(self.h, first-second)
            
        if len(self.h) > 0:
            return -self.h[0]
        else:
            return 0
    
