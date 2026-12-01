class Solution:
    def climbStairs(self, n: int) -> int:
        if n < 2:
            return 1
    
        d = [0] * (n+1)
        d[1] = 1
        d[2] = 2

        for i in range(3, n+1):
            d[i] = d[i-1] + d[i-2]
        
        return d[n]
        

# n = 1 d[1] = 1
# n = 2 d[2] = 2
# n = 3 d[3] = d[2] + d[1]
# n = 4 d[4] = d[3] + d[2]

#...