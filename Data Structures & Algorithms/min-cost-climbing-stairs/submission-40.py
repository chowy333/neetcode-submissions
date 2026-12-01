class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        #n = len(cost)
        #dp = [float("inf")] * (n+1)
#
        #dp[1] = 0
        #dp[2] = min(cost[0], cost[1])
#
        #if n == 2:
        #    return dp[2]
        #
        #for i in range(3, n+1):
        #    dp[i] = min(dp[i-1]+cost[i-1], dp[i-2]+cost[i-2])
        #
        #return dp[n]

        memo = {}
        n = len(cost)
        def dfs(i):
            
            if i in memo:
                return memo[i]

            if i <= 1:
                return 0
            if i == 2:
                return min(cost[0], cost[1])
            
            memo[i] = min(dfs(i-1)+cost[i-1], dfs(i-2)+cost[i-2])

            return memo[i]
        
        return dfs(n)