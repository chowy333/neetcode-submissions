class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        n = len(nums)
        memo = [None] * n

        def dfs(i):
            if i == n-1:
                return True

            if memo[i] != None:
                return memo[i]
            
            if i != n-1 and nums[i] == 0:
                return False

            for step in range(1, nums[i]+1):
                memo[i] = memo[i] or dfs(i+step)
            
            if memo[i]:
                return True
            
            return memo[i]    

        return dfs(0)




        """
        goal = len(nums) - 1

        for i in range(len(nums)-1, -1, -1):
            if i + nums[i] >= goal:
                goal = i
            
        return goal == 0
        """