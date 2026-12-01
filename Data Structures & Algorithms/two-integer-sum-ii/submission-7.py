class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        n = len(numbers)

        l = 0
        r = n-1

        while l < r:
            e = numbers[l] + numbers[r]

            if e < target:
                l += 1
            elif e > target:
                r -= 1
            else:
                return [l+1,r+1]