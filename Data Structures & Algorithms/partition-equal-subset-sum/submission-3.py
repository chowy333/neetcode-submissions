class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        
        dp = set()
        dp.add(0)
        target = sum(nums) // 2 # why?
        n = len(nums)
        for i in range(n-1, -1, -1):
            n_dp = set()
            for j in dp:
                if j+nums[i] == target:
                    return True
                n_dp.add(j+nums[i])
                n_dp.add(j)
            dp = n_dp
        return True if target in dp else False