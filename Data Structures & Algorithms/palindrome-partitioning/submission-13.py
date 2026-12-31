class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        res = []

        def dfs(i, subset):
            if i >= n:
                res.append(subset.copy())
                return 
            
            for j in range(i, n):
                word = s[i:j+1]

                if self.is_palindrom(word):
                    subset.append(word)
                    dfs(j+1, subset) 
                    subset.pop()
        dfs(0, [])
        return res

    def is_palindrom(self, s:str) -> bool:
        n = len(s)
        l, r = 0, n-1

        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

