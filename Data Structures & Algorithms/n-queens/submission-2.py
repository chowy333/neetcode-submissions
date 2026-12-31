class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        avail = [[True]*n for _ in range(n)]
        res = []

        def dfs(i, j, n_Q, subset):
            if i < 0 or j < 0 or i >= n or j >= n or not avail[i][j]:
                return
                
            # Place queen
            subset.append("." * j + "Q" + "." * (n-j-1))
            n_Q += 1

            if n_Q == n:
                res.append(subset.copy())
                subset.pop()
                return

            avail[i][j] = False
            changed = []

            # Mark unavailable positions
            for d in range(1, n-i):
                for c in [j, j-d, j+d]:
                    if 0 <= c < n and avail[i+d][c]:
                        avail[i+d][c] = False
                        changed.append((i+d, c))

            # Explore
            for c in range(n):
                dfs(i+1, c, n_Q, subset)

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