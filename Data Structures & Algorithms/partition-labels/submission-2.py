"""
"xyxxyzbzbbisl"

xyxxy zbzbb i s l

window counter
i = 0 x: 1 until x: 3 S = set() S={}
i = 1 x:1, y: 1 until y: 2
i = 2 x:2, y: 1
i = 3 x:3:, y: 1
i = 4 x:3, y: 2 then calculate the window size and move left pointer to i = 5

counter x:3, y:2, z:2, b:3, i:1, s:1, l:1

i = 0
until we get full count of s[0]
while doing this we cound other words



"""
from collections import Counter, defaultdict
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        
        d = {}
        res = []
        for i, char in enumerate(s):
            d[char] = i
        
        size, end = 0, 0
        for i, c in enumerate(s):
            size += 1 

            end = max(end, d[c])

            if i == end:
                res.append(size)
                size = 0
        
        return res




        """
        d = {}

        for i, c in enumerate(s):
            d[c] = i
        
        res = []
        size, end = 0,0
        for i, c in enumerate(s):
            size += 1
            end = max(end, d[c])

            if i == end:  
                res.append(size)
                size = 0
        return res
        """