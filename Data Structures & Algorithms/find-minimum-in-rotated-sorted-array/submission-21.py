class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        n = len(nums)

        l = 0
        r = n-1

        while l < r:
            m = (l+r)//2

            if nums[m] > nums[r]:
                l = m+1
            else:
                r = m
                
        return nums[l]
        """
        1 2 3 4 5 
        5 1 2 3 4
        4 5 1 2 3
        1 2
        3 4 5 1 2
        2 3 4 5 1
        2 1
        l   m   r 
        
         
        """
"""
        n = len(nums)

        l = 0 
        r = n-1

        while l < r:
            m = (l+r) // 2

            if nums[l] < nums[m] < nums[r]:
                return nums[l]
            elif nums[m] >= nums[l] and nums[m] > nums[r]:
                l = m+1 
            else:
                r = m

        return nums[l]
"""
"""
if middle is larger than left; left_side is sorted and left most could be the minimum but we need to search the right side
and l = m + 1

if middle is smaller than left; right_side is sorted and left_most could be the minimum r = m - 1 but it might be on the right side


"""