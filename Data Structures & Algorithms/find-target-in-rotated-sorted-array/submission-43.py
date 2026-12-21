class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)

        l = 0
        r = n-1

        while l<=r:
            m = (l+r)//2

            if nums[m] == target:
                return m
            
            if nums[m] >= nums[l]:
                if target < nums[l] or target > nums[m]:
                    l = m+1
                else:
                    r = m-1
            else:
                if target < nums[m] or target > nums[r]:
                    r = m-1
                else:
                    l = m+1
        return -1


























""" # target = 1
5 6 1 2 3 4 # target == num[m]

search left
l   m     r
1 2 3 4 5 6 #  nums[l] > target nums[r] > target
6 1 2 3 4 5 #  nums[l] > target nums[r] > target

search right
4 5 6 1 2 3  
3 4 5 6 1 2 # nums[l] > target nums[r] > target
2 3 4 5 6 1 # nums[l] > target nums[r] == target
"""
"""
        n = len(nums)

        l = 0
        r = n-1 

        while l <= r:
            # return if we found it
            m = (l+r) // 2

            if nums[m] == target:
                return m
            
            if nums[l] <= nums[m]:
                if target > nums[m] or target < nums[l]:
                    l = m+1
                else:
                    r = m-1
            else:
                if target < nums[m] or target > nums[r]:
                    r = m-1
                else:
                    l = m+1

        return -1

n = len(nums)

        l = 0
        r = n-1

        while l <= r:
            m = (l+r)//2 
            if nums[m] == target:
                return m
            
            if nums[l] <= nums[m]:
                if nums[l] <= target < nums[m]:
                    r = m-1
                else:
                    l = m+1
            
            if nums[]
"""