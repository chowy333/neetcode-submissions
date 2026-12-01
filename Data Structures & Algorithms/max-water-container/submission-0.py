class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        n = len(heights)
        m_area = 0

        l = 0
        r = n-1

        while l < r:

            cur_area = (r-l) * min(heights[r], heights[l])
            m_area = max(m_area, cur_area)

            if heights[r] > heights[l]:
                l += 1
            else:
                r -= 1 
        
        return m_area
