from itertools import permutations

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        res = [list(p) for p in permutations(nums, len(nums))]
        return res



