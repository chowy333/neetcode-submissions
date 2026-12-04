from itertools import combinations

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        n = len(nums)
        res = []
        for i in range(n+1):
            comb = [list(c) for c in combinations(nums, i)]
            res += comb
        
        return res