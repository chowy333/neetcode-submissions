"""
at nums[i] 
return minimum jump to get to the last index
"""


class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        memo = [None] * n

        def dfs(i):
            if i >= n-1:
                return 0
            if memo[i] != None:
                return memo[i] 

            memo[i] = float("inf")

            for step in range(1, nums[i]+1):
                if i + step >= n:
                    break
                memo[i] = min(memo[i], dfs(i+step)+1)

            return memo[i]
        
        return dfs(0)

        """
        n = len(nums)
        dp = [float("inf")] * n
        dp[-1] = 0

        for i in range(n-2, -1, -1):
            end = min(n, i+nums[i] + 1)
            for j in range(i+1, end):
                dp[i] = min(dp[i], dp[j] + 1)
        return dp[0]
        """