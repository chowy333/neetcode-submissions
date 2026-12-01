class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        n = len(nums)
        l = 0
        r = n-1

        while l < r:
            m = (l+r)//2
            if nums[m] > nums[r]:
                l = m + 1 
            else:
                r = m
        
        return nums[r]
                

# rotated between 1 and n times

# [1,2,3,4] 4 times normal way nums[r] > nums[m] > nums[l]

# [2,3,4,1] 3 times  m = 1, nums[m] > nums[l] > nums[r]

# [10,1,5,7] 1 times m = 1, nums[l] > nums[r] > nums[m] 

# [7,10,1,3,5] 2 times nums[m] > nums[l] > nums[r] > 

# if nums[l] > nums[r]: <- rotated

