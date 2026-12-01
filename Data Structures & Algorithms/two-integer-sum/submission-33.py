class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}

        for i, n in enumerate(nums):
            if n not in h:
                h[target-n] = i
            else:
                return [h[n], i]
            