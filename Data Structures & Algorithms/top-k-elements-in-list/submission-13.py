from collections import Counter 

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        cnt  = Counter(nums)

        # dictionary {1:1, 2:2, 3:3}
        # order the dictionary
        # how to give order to dictinonary
        h = []
        for i, j in cnt.items():
            h.append((j, i))
        
        h.sort()   
        res = []

        for i in range(k):
            res.append(h.pop()[1])
            
        return res