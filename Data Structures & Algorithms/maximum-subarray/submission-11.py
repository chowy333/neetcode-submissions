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

        n = len(nums)
        memo = [[0] * 2 for _ in range(n)]

        def dfs(i, flag):
            if i == n-1:
                return max(0, nums[i]) if flag else nums[i]
            if memo[i][flag]:
                return memo[i][flag]

            if flag:
                memo[i][flag] = max(0, nums[i] + dfs(i+1, True))
            else:
                memo[i][flag] = max(dfs(i+1, False), nums[i] + dfs(i+1, True))
                
            return memo[i][flag]

        return dfs(0, False)


"""
8 -11, -19
8, -6, 5
8, -10, -4

"""