import heapq
from collections import Counter, defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        cnt = Counter(nums)

        h = []
        for n, c in cnt.items():
            heapq.heappush(h, (-c,n))
   

        result = []

        for i in range(k):
            e = heapq.heappop(h)
            result.append(e[1])
        
        return result
