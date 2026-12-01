class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        if not any(nums): # if all elements are zero
            return [[0,0,0]]
        
        res = []
        n = len(nums)
        l = 0
        r = n-1

        nums.sort()
        #[-4,-1,-1,0,1,2]
        for i in range(n):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            l = i + 1
            r = n - 1

            while l < r:
                if nums[i] + nums[l] + nums[r] == 0:
                    res.append([nums[i],nums[l],nums[r]])
                    l += 1
                    while nums[l] == nums[l-1] and l<r:
                        l += 1
                elif nums[i] + nums[l] + nums[r] < 0:
                    l += 1
                else:
                    r -= 1 
            
        return res
