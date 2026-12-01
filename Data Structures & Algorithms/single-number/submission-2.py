class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        a = nums[0]
        n = len(nums)
        for i in range(1,n):
            a ^= nums[i]
        return a

