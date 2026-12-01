class Solution:
    def isHappy(self, n: int) -> bool:
        
        len_n = len(str(n))
        seen = set()
        res = 0
        
        while res != 1:
            res = 0
            for i in range(len_n):
                
                res += int(str(n)[i])**2
            if res not in seen:
                seen.add(res)
                n = res
                len_n = len(str(res))
            else:
                return False 
        
        return True