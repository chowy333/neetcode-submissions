class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        pre_sum = []
        a = 0
        n = len(nums)
    
        for i in range(n):
            a += nums[i]
            pre_sum.append(a)
        
        # pivot is 0
        if sum(nums[1:])== 0:
            return 0

        for p in range(1,n):
            if pre_sum[p-1] == pre_sum[-1] - pre_sum[p]:
                return p
        
        return -1
        

    #[1, 3, 3, 1 7]
#
    #1, 4, 7, 8, 15
#
    #pivot = 0
    #0 vs 15 - 0
    #pivot = 1
    #1 vs 15 - 4
    #pivot = 2
    #4 vs 15 - 7
    #pivot = 3
    #7 vs 15-8 => return pivot
#
    #pivot= 4
    #15 vs 15-15

    
     