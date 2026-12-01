class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        # l, r 0, 1
        # -1 vs -3, 1 vs 4, 2 vs -2, 4 vs 2, 5 vs 1, 4 vs -1,

        l = 0
        presum = 0
        maxsum = float("-inf")

        for r in range(len(nums)):
            presum += nums[r]
            if presum < nums[r]:
                presum = nums[r]
            maxsum = max(maxsum, presum)
        return maxsum
    

       

# [2,-3,5,-2,-3,-3,-2]
# -1 vs -3 
# 4 vs 5
# 3 vs -2
# 0 vs -3