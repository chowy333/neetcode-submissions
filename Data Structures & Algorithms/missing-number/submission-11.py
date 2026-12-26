class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        
        n = len(nums)
        res = nums[0]
        i = 1

        while i < n:
            res ^= nums[i]
            i += 1
        
        for i in range(n+1):
            res ^= i
        
        return res
    
            


        
