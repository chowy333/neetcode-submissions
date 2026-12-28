class Solution:
    def myPow(self, x: float, n: int) -> float:
        
        memo = {0:1, 1:x}

        def dfs(x, i):
            if i == 1:
                return x
            if i == 0:
                return 1
            if i in memo:
                return memo[i]
            
            #half = dfs(x, i//2) 
            #if not i % 2:
            #    memo[i] = half * half
            #else:
            #    memo[i] = x * half * half

            if not i % 2:
                memo[i] = dfs(x, i//2) * dfs(x, i//2)
            else:
                memo[i] = x * dfs(x, i//2) * dfs(x, i//2)

            return memo[i]

        if n >= 0:
            return dfs(x, n)
        else:
            return 1 / dfs(x, -n)



















        """
        if n == 0:
            return 1
        if x == 0:
            return 0
        
        if n < 0:
            return 1 / self.myPow(x, -n)
        
        half = self.myPow(x, n//2)

        if n % 2 == 0:
            return half * half
        else:
            return x * half * half
        
        """
        