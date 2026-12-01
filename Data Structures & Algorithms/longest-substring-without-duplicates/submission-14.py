class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        #slow pointer

        #fast pointer


        n = len(s)
        seen = set()
        m_cnt = 0

        slow = 0
        # "zxyyyzxyz"
        for fast in range(n):
            while s[fast] in seen: #[z, x ,y ]
                seen.remove(s[slow])
                slow += 1
            
            seen.add(s[fast])

            m_cnt = max(m_cnt, fast-slow + 1)
  
        return m_cnt 