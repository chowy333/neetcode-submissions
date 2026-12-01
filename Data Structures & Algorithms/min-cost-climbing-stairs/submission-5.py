class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        n = len(cost)

        if n < 2:
            return cost[0]
        
        c = [0] * (n+1)
        c[2] = min(cost[0],cost[1])
        for i in range(3, n+1):
            c[i] = min(cost[i-1] + c[i-1], cost[i-2] + c[i-2])
        
        return c[n]
        #[1,2,3]

        #c[2]
        #compare c[0] vs c[1] 

        #to get to c[2] = min(c[0], c[1])
        # to get to c[3] = cost[2] + min(cost[0], cost[1])
        # to get to c[4] = cost[3] + c[3] 
        # find the path that takes the minimum cost + minimum cost from before
    
    # cost = [1, 2] => 1
    # cost = [1,2,3] => 2
    # cost = [1,2,1] => 2
                      
    # cost = [1,2,1,1,4,1] => 

    # cost[0] = 0 
    # cost[1] = 1 
    # cost[2] = cost[1] + cost[0]  
    # cost[3] = cost[0] + cost[1] + cost[2]
    # cost[4] = cost[3] + minimum cost to get 3

