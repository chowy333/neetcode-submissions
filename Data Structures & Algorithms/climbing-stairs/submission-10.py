class Solution:
    def climbStairs(self, n: int) -> int:

        d = [0] * (n+1)
        
        d[1] = 1
        
        if n > 1:
            d[2] = 2   
        
        i = 3
        while i < n+1:
            d[i] = d[i-1] + d[i-2]
            i += 1
    
        return d[n]