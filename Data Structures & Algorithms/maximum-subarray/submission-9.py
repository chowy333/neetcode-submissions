"""


Cursum = 2 Maxsum = 2; i = 0
Cursum = -1 Maxsum = 2; i = 0

2 -3 4 -2 2 1 -1 4
"""
#[-2, 1]
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        n = len(nums)
        bestsum = cursum = nums[0]
        
        for i in range(1, n):
            cursum = max(nums[i], cursum + nums[i])
            bestsum = max(bestsum, cursum)

        return bestsum

"""
8 -11, -19
8, -6, 5
8, -10, -4

"""