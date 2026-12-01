import heapq
from collections import Counter, defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        cnt = Counter(nums)

        h = []
        res = []
        for i, j in cnt.items():
            heapq.heappush(h, tuple([j,i]))
        
        l_num = len(h)

        for i in range(l_num-k):
            heapq.heappop(h)
        

        for i,j in h:
            res.append(j)

        return res