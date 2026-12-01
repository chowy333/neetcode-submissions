class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        # two pointers
        # index s = 0 and f = 1
        
        # elif #nums[s] + nums[f] > target:
            #pass
        # else:
        n = len(numbers)
        l = 0
        r = n-1


        while l < r:
            if numbers[l] + numbers[r] > target:
                r -= 1
            elif numbers[l] + numbers[r] < target:
                l += 1
            else:
                return [l+1,r+1]

            #s   f
            #-30, 0, 1, 2, 29, 32, 41, 50 target = 31