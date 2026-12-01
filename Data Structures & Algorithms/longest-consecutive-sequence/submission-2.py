class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        s = set(nums)
        n = len(nums)

        max_res = 0 
        for i in nums:
            if (i-1) not in s:
                j = i
                res = 0 
                while j in s:
                    res += 1
                    j += 1
                max_res = max(max_res, res)    
            else:
                pass 

        return max_res
#[2,20,4,10,3,4,5]

