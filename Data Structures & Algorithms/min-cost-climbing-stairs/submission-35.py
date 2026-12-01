class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        n = len(cost)
        if n == 1:
            return cost[0]
        
        d = [0] * (n+2) 

        for i in range(3, n+2): #n-2 
            d[i] = min(cost[i-2]+d[i-1], cost[i-3]+d[i-2])
   
        return d[n+1]
        # d[i] minmum cost to the top of the stair i
        # d[3] = min(d[1] + cost[1],d[2] + cost[2])
        """
        [1,2,3]
        d[4]?


        
        """