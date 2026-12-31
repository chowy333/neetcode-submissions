class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []

        def dfs(i, subset, total):
            if i == len(nums):
                if total == target:
                    res.append(subset.copy())
                    return
                else:
                    return
            if total == target:
                res.append(subset.copy())
                return

            if total > target:
                return
            
            subset.append(nums[i])
            dfs(i, subset, total+nums[i])
            subset.pop()
            dfs(i+1, subset, total)

        dfs(0, [], 0)
        return res

























        res = []
        n = len(nums)
        for i in range(1,n+1):
            comb = [list(c) for c in combinations(nums, i)]

            if sum(comb) == target:
                res.append(comb)
        return res



        
        
        
        
        
        
       