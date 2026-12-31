class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = [] 
        def dfs(i, subset, n_open, n_close):
            if n_close > n_open:
                return 
            if n_open > n or n_close > n:
                return
            if i  == 2*n:
                res.append("".join(subset.copy()))
                return
            
            subset.append("(")
            dfs(i+1, subset, n_open+1, n_close)
            subset.pop()

            subset.append(")")
            dfs(i+1, subset, n_open, n_close+1)
            subset.pop()
            
        dfs(0, [], 0, 0)
        return res























        res = []    
        arr = []

        def dfs(openN, closedN):
            if openN == closedN == n:
                res.append("".join(arr))
                return 

            if openN < n:
                arr.append("(")
                dfs(openN+1, closedN)
                arr.pop()
            
            if openN > closedN:
                arr.append(")")
                dfs(openN, closedN+1)
                arr.pop()
            
        dfs(0, 0)
        return res