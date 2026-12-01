from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        Chardic = defaultdict(int)

        l = 0
        n = len(s)
        max_res = 0
        maxf = 0 
        for r in range(n):
           
            Chardic[s[r]] += 1
            maxf = max(maxf, Chardic[s[r]])

            if (r-l+1) - maxf > k:
                Chardic[s[l]] -= 1
                l += 1

            max_res = max(max_res, r-l+1)
        
        return max_res

# "AAABABB" k = 1