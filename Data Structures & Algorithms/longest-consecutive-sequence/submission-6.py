class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if not nums:
            return 0 

        s = set(nums)
        res = 1
        cur = 0 
        for num in s:
            if ((num-1) not in s) and (num+1) in s:
                cur = 0 
                while num in s:
                    cur += 1 
                    num += 1

            res = max(res, cur)
        
        return res
#[2,20,4,10,3,4,5]

