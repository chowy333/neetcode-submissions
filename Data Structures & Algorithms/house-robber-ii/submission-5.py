class Solution:
    def rob(self, nums: List[int]) -> int:
        
        n = len(nums)

        if n == 1:
            return nums[0]
            
        def robb1(numbers):
            r1 = 0
            r2 = 0
            for i in range(len(numbers)):
                temp = max(r1 + numbers[i], r2)
                r1 = r2
                r2 = temp
                
            return r2

        return max(robb1(nums[1:]), robb1(nums[:n-1]))

        