class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)

        memo = {n: 1}

        def dfs(i):
            if i in memo:
                return memo[i]
            if s[i] == "0" or i > n:
                return 0
            if i == n:
                return 1
            
            memo[i] = dfs(i+1)

            if i+1 < n and int(s[i:i+2]) <= 26:
                memo[i] += dfs(i+2)
            
            return memo[i]
        
        return dfs(0)