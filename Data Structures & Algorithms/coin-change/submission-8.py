class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {} 
        def dfs(remain):
            if remain == 0:
                return 0
            
            if remain in memo:
                return memo[remain]

            res = float("inf")

            for i in range(len(coins)):
                if remain-coins[i] >= 0: 
                    res = min(res, 1 + dfs(remain-coins[i]))

            memo[remain] = res

            return res
        
        ans = dfs(amount)

        return -1 if ans == float("inf") else ans