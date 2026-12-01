class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        n = len(s)
        max_l = 0

        slow = 0
        cnt = {}
        for fast in range(n):
            cnt[s[fast]] = cnt.get(s[fast],0) + 1
            while (fast-slow + 1) - max(cnt.values()) > k:
                cnt[s[slow]] -= 1
                slow += 1

            max_l = max(max_l, fast-slow + 1)
        
        return max_l

        