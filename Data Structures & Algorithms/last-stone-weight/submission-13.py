import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        n = len(stones)
        self.h = []

        for i in range(n):
            heapq.heappush(self.h, -stones[i])

        if len(self.h) == 1:
            return stones[0]

        while len(self.h) > 1:
            first = heapq.heappop(self.h)
            second = heapq.heappop(self.h)

            if first == second:
                continue
            else:
                heapq.heappush(self.h, first-second)
        
        return -self.h[0] if self.h else 0

