class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        avail = [[True]*n for _ in range(n)]
        res = []

        def dfs(i, j, n_Q, subset):

            if n_Q == n:
                res.append(subset.copy())
                #subset.pop()
                return
            if i < 0 or j < 0 or i >= n or j >= n or not avail[i][j]:
                return
                
            # Place queen
            #subset.append("." * j + "Q" + "." * (n-j-1))
            #n_Q += 1

            

            avail[i][j] = False
            changed = []

            # Mark unavailable positions
            for d in range(1, n-i):
                for c in [j, j-d, j+d]:
                    if 0 <= c < n and avail[i+d][c]:
                        avail[i+d][c] = False
                        changed.append((i+d, c))

            # Place queen
            subset.append("." * j + "Q" + "." * (n-j-1))
            
            # Explore
            if n_Q + 1 == n:
                dfs(i+1, 0, n_Q+1, subset)
            else:
                for c in range(n):
                    dfs(i+1, c, n_Q+1, subset)

            # Backtrack
            subset.pop()
            avail[i][j] = True

            for r, c in changed:
                avail[r][c] = True

        for r in range(n):
            for c in range(n):
                if avail[r][c]:
                    dfs(r, c, 0, [])

        return res