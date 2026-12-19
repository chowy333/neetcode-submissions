from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        cnt = defaultdict(int)

        l = r = 0
        cur_max = 0

        while r < n:
            cnt[s[r]] += 1
            cur_max = max(cur_max, cnt[s[r]])
            while (r-l+1)-cur_max > k:
                cnt[s[l]] -= 1
                l += 1
            r += 1
        return r-l



            

#n - most_f > k # pop out until 

        
