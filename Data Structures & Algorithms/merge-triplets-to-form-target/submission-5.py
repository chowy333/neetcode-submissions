"""
[3,2,6], [5,4,3], [5,3,5] target = [5,4,6]
"""

class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        
        s0 = set()
        s1 = set()
        s2 = set()

        for t in triplets:
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue

            s0.add(t[0])
            s1.add(t[1])
            s2.add(t[2])

        return True if target[0] in s0 and target[1] in s1 and target[2] in s2 else False 


        """
        good = set()

        for t in triplets:
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue
            
            for i, v in enumerate(t):
                if v == target[i]:
                    good.add(i)

        return True if len(good) == 3 else False
        """