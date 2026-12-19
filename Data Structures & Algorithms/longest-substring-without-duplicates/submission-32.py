class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        n = len(s)
        seen = {}
        res = 0
        slow = 0

        for fast in range(n):
            if s[fast] in seen:
                slow = max(slow, seen[s[fast]]+1)
            seen[s[fast]] = fast
            res = max(res, fast-slow+1)
        return res 
        