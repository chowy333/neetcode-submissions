class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        #[1,4,2,3,4]
        #

        l= len(nums)

        slow = 0
        fast = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
                
        slow2 = 0

        while slow2 != slow:
            slow2 = nums[slow2]
            slow = nums[slow]


        return slow

            # check nums[nums[slow]]
            # check nums[nums[nums[fast]]]
            # slow += 1
            # fast += 2
            

