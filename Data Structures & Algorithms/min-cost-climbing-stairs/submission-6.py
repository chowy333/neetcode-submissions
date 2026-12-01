class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        n = len(cost)

        if n < 2:
            return cost[0]
        
        c = [0] * (n+1)
        c[2] = min(cost[0],cost[1])
        for i in range(2, n+1):
            c[i] = min(cost[i-1] + c[i-1], cost[i-2] + c[i-2])
        
        return c[n]
       