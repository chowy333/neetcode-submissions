import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        self.stones = stones
        self.n = len(stones)

        # make heap
        self.h = []   # 2 , 3,  6
        for i in range(self.n):
            heapq.heappush(self.h, -self.stones[i])
        
        while len(self.h) != 1: # keep doing until last heap pop is 1 if none remains then 0
            largest = -heapq.heappop(self.h) # pop two largest elements
            second = -heapq.heappop(self.h)
            heapq.heappush(self.h, second-largest) # substract and push it into heap
        
        if self.h[0] == 0:
            return 0
        else: 
            return -self.h[0]
        

