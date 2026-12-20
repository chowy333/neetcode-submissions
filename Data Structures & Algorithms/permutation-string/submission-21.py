#class Solution:
#    def checkInclusion(self, s1: str, s2: str) -> bool:
from collections import Counter, defaultdict

class Solution:
    def checkInclusion(self, s1:str, s2:str)->bool:
        
        n1 = len(s1)
        n2 = len(s2)

        if n2 < n1:
            return False

        cnt1 = [0] * 26
        cnt2 = [0] * 26

        for i in range(n1):
            cnt1[ord(s1[i])-ord("a")] += 1
        
        for i in range(n1):
            cnt2[ord(s2[i])-ord("a")] += 1

        l = 0
        r = n1-1

        while r < n2: 
            if cnt1 == cnt2:
                return True
            
            cnt2[ord(s2[l])-ord("a")] -= 1
            l += 1   

            r += 1
            
            if r == n2:
                r += 1
                continue
             
            cnt2[ord(s2[r])-ord("a")] += 1 

        return False
 










        """
        cnt1 = Counter(s1) # {a:1, b:1, c:1}
        cnt2 = defaultdict(int)

        counter = [0] * 26

        ord("c") - ord("a") = 2


        for i in range(n1):
            cnt2[s2[i]] += 1

        l = 0
        r = n1

        while r <= n2:
            if cnt1 == cnt2:
                return True
               
            cnt2[s2[l]] -= 1
            
            if cnt2[s2[l]] == 0:
                del cnt2[s2[l]]  
            l += 1
            if r != n2: 
                cnt2[s2[r]] += 1
                r += 1
            else:
                r += 1 
                continue
        
        return False
        """
"""
repeat ok
n1 = len(s1)
s2[:n1]

s
abc     lcae"r"

"""