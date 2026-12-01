class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set(nums)
        n = len(nums)

        if len(s) != n:
            return True
        else:
            return False
            