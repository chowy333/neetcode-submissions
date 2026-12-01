from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2):
            return False
        
        short_cnt = Counter(s1)
        
        for i in range(len(s2)-len(s1)+1):
            com_cnt = Counter(s2[i:i+len(s1)])
            if frozenset(short_cnt.items()) ==  frozenset(com_cnt .items()):
                return True
        
        return False

