class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        n = len(s)
        res = [] 
        def dfs(i, cur):
            if i >= n:
                res.append(cur.copy())
                return
            
            for j in range(i, n):
                word = s[i:j+1]

                if self.is_pallindrom(word):
                    cur.append(word)
                    dfs(j+1, cur)
                    cur.pop()
        
        dfs(0, [])
        return res

    def is_pallindrom(self, s):
        res = True

        n = len(s)
        l, r = 0, n-1

        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        
        return res

