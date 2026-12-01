class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        nz = 1
        zero_count = 0

        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                nz *= num

        # Two or more zeros
        if zero_count >= 2:
            return [0] * n

        # Exactly one zero
        if zero_count == 1:
            res = []

            for num in nums:
                if num == 0:
                    res.append(nz)
                else:
                    res.append(0)

            return res

        # No zeros
        res = []

        for num in nums:
            res.append(nz // num)

        return res