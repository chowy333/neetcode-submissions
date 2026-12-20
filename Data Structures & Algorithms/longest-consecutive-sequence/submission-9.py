class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n  = len(nums)
        s = set()

        if n == 0:
            return 0

        res = 1

        for i in range(n):
            s.add(nums[i])
        
        for num in nums:
            if (num-1 not in s) and (num + 1 in s):
                # count consecutive numbers
                j = 0
                while num + j in s:
                    j += 1
                res = max(res, j)
            else:
                continue
        
        return res
        
"""
0 2 3 6 7 8 

1 0 2 6 7 8 9 

"""