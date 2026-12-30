from itertools import combinations

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
         
        subset = []

        def dfs(i, s):
            if i >= len(nums):
                subset.append(s.copy())
                return

            s.append(nums[i])
            dfs(i+1, s)
            s.pop()
            dfs(i+1, s)

        dfs(0, [])
        return subset
