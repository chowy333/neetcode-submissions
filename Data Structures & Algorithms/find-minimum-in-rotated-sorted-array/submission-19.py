class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        n = len(nums)

        l = 0
        r = n-1

        while l < r:
            m = (l+r)//2

            if (nums[l] < nums[m] < nums[r]):
                r = l
            elif (nums[l] > nums[m] > nums[r]):
                l = r
            elif nums[l] > nums[r] > nums[m]:
                r = m
            elif nums[m] > nums[l] > nums[r]:
                l = m + 1
            elif l == m:
                if nums[l] > nums[r]:
                    l = r
                else:
                    r = l
            else:
                pass
        return nums[l]
        """
        1 2 3 4 5 6
        6 5 4 3 2 1 
        5 6 1 2 3 4
        3 4 5 6 1 2 
        l   m     r 

        1 2
        2 1 
        """




























        n = len(nums)

        l = 0 
        r = n-1

        while l < r:
            m = (l+r) // 2

            if nums[r] > nums[m] > nums[l]:
                return nums[l]
            elif nums[m] >= nums[l] and nums[m] > nums[r]:
                l = m+1 
            else:
                r = m

        return nums[l]

"""
if middle is larger than left; left_side is sorted and left most could be the minimum but we need to search the right side
and l = m + 1

if middle is smaller than left; right_side is sorted and left_most could be the minimum r = m - 1 but it might be on the right side


"""