class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
 

        """
        middle large ; target 5
        4 5 6 1 2 3  ; target smaller than mid
        3 4 5 6 1 2  ; target equal to mid
        2 3 4 5 6 1  ; target larger than mid
        2 1
        middle small
        1 2 3 4 5 6  ; target larger than mid 
        6 1 2 3 4 5  ; target larger than mid
        5 6 1 2 3 4  ; target 
        1 2
        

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