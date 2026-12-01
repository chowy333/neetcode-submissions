class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        
        n = len(nums)
        res = 0
        for i in range(n):
            res += nums[i]
        
        Summ = n*(n+1)//2
        if res == Summ:
            return 0
        else:
            return Summ-res