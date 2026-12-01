from collections import Counter 

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        

        # Counter
        n = len(nums)
        l = []

        Cnt = Counter(nums)


        for i, j  in Cnt.items():
            l.append((j, i))
        
        l.sort()

        res = []
        for i in range(k):
            res.append(l.pop()[1])

        return res
        
        # making tuple
        #[(1, 1), (2, 2), (3, 3), (3, 4)]

        # pop twice

        # return the second elements of two


