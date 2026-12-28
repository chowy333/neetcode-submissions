"""
2 -3 4 -2 2 1 -1 4

Cursum = 2 Maxsum = 2; i = 0
Cursum = -1 Maxsum = 2; i = 0


"""

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        n = len(nums)
        bestsum = nums[0]
        cursum = 0
        
        for i in range(n):
            cursum += nums[i]
            bestsum = max(bestsum, cursum)

            if cursum < 0:
                cursum = 0
        
        return bestsum

"""
8 -11, -19
8, -6, 5
8, -10, -4

"""