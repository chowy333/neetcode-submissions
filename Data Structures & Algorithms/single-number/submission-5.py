class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        n = len(nums)

        i = 1
        res = nums[0]
        while i < n:
            res ^= nums[i]
            i += 1
        
        return res
