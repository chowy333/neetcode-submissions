class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        s = set(list(range(n+1)))
        for i in range(n):
            if nums[i] in s:
                s.remove(nums[i])
        return s.pop()

                