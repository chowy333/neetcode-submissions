class Solution:
    def climbStairs(self, n: int) -> int:
        
        #dp = [0] * (n+1)
        #
        #dp[1] = 1
        #
        #if n < 2:
        #    return 1
#
        #dp[2] = 2
        #
        #for i in range(3, n+1):
        #    dp[i] = dp[i-1] + dp[i-2]
        #
        #return dp[n]
            
        memo = {}
        def dfs(i):
            if i == 0:
                return 1
            if i < 0:
                return 0
            
            if i in memo:
                return memo[i]
            else:
                memo[i] = dfs(i-1) + dfs(i-2)
            
            return memo[i]

        return dfs(n)


