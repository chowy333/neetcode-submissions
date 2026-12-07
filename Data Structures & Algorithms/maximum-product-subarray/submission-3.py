class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        res = float("-inf")

        curMin, curMax = 1, 1

        for i in nums:
            tempMax = curMax * i
            tempMin = curMin * i
            curMax = max(tempMax, tempMin, i)
            curMin = min(tempMax, tempMin, i)

            res = max(curMax, res)

        return res