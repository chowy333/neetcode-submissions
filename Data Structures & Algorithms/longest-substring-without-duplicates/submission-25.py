class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        n = len(s)
        l = r = 0

        max_res = 0
        Charset = set()

        while r < n:
            while s[r] in Charset:
                Charset.remove(s[l])
                l += 1

            max_res = max(max_res, r-l+1)
            Charset.add(s[r])
            r += 1
        
        return max_res
    
        


"pwwkew"