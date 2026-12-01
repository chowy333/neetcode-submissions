class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        

        # 3 [0,1,2,3]
        # nums
        n = len(nums)
        g = set(range(n+1))

        for i in range(n):
            if nums[i] in g:
                g.remove(nums[i])
                
        return g.pop()