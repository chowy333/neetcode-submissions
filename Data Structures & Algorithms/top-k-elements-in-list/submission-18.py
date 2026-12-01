import heapq
from collections import Counter, defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        cnt = Counter(nums)

        res = []
        for n, c in cnt.items():
            res.append((c,n))
        
        res.sort(reverse=True)

        result = []

        for i in range(k):
            result.append(res[i][1])
        
        return result
