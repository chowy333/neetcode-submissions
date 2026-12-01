class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        n = len(nums)
        l = 0
        r = n-1

        while l <= r:
            m = (l+r)//2
            if nums[m] == target:
                return m
            
            if nums[l] <= nums[m]:
                if target >= nums[l] and nums[m] > target:
                    r = m-1
                else:
                    l = m+1
            else:
                if target > nums[m] and target <= nums[r]:
                    l = m+1
                else:
                    r = m-1

        return -1
    #[5,1,2,3,4] nums[m]>nums[l]  t = 1 target 2 
    # [3,4,5,1,2] 
    # [1,2,3,4,5]

    #[3,4,5,6,1,2] target 1 nums[m] > target and nums[l] > target (l = m+1)

    #[3,4,5,6,0,1,2]  target 4 nums[m] > target and nums[l] < target (r = m-1)

    #[0,1,2,3,4,5,6]  target 2   nums[m] > target and  nums[l] < target (r = m-1)

    #[0,1,2,3,4,5,6]  target 4   nums[m] < target and  nums[r] > target (l = m+1)

    #[4,5,6,0,1,2,3] target 5  nums[m] < target and num[r] < target (r = m-1)
    
    # [1,3] target 3 nums[m] < target and nums[l] < target 
    
