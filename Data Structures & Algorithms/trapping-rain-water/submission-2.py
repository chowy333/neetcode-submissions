class Solution:
    def trap(self, height: List[int]) -> int:
        
        n = len(height)

        l = 0
        r = n-1
        area = 0

        left_max = 0
        right_max = 0

        while l < r:

            if height[l] <= height[r]:

                left_max = max(left_max, height[l])
                area += left_max - height[l]
                l += 1
            else:

                right_max = max(right_max, height[r])
                area += right_max - height[r]
                r -= 1

        return area
            