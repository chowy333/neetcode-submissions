class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0] * (n + 1)
        dp[n] = 1

        def dfs(i):
            if i == n:
                return 1

            if s[i] == "0":
                return 0

            if dp[i]:
                return dp[i]

            # Decode one digit
            dp[i] = dfs(i + 1)

            # Decode two digits
            if i + 1 < n and 10 <= int(s[i:i+2]) <= 26:
                dp[i] += dfs(i + 2)

            return dp[i]

        return dfs(0)