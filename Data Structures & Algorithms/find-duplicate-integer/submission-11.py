class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        n = len(nums)
        
        if n == 1:
            return nums[0]
        
        slow = fast = 0

        while slow != fast or slow == fast == 0:
            slow = nums[slow]
            fast = nums[nums[fast]]
        
        slow2  = 0
        while slow2 != slow:
            slow = nums[slow]
            slow2 = nums[slow2]
        
        return slow
