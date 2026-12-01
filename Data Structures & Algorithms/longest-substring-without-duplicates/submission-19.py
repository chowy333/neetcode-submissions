class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        n = len(s)
        l = 0
        m_cnt = 0 
        seen = set()
        # zxyyyzs
        for r in range(n):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
 
            m_cnt = max(m_cnt, r-l + 1)

        return m_cnt 


       