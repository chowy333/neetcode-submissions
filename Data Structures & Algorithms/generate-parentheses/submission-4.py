class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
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