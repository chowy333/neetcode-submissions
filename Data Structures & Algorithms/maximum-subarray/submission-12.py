"""


Cursum = max(nums[i], Cursum + nums[i])
Cursum = -1 Maxsum = 2; i = 0

input = 2 -3 4 -2 2 1 -1 4
cursum =2 2                                                                                                          4  2
maxsum =2  2 4 
"""
#[-2, 1]
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        n = len(nums)

        MaxSum = CurSum = nums[0]

        for i in range(1, n):
            CurSum = max(nums[i], nums[i]+CurSum)
            MaxSum = max(MaxSum, CurSum)

        return MaxSum




        #n = len(nums)
        #bestsum = cursum = nums[0]
        #
        #for i in range(1, n):
        #    cursum = max(nums[i], cursum + nums[i])
        #    bestsum = max(bestsum, cursum)
#
        #return bestsum

        

"""
8 -11, -19
8, -6, 5
8, -10, -4

"""