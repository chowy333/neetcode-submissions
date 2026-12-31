class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        avail = [[True]*n for _ in range(n)]
        res = []

        def dfs(i, j, n_Q, char):
            if i < 0 or j < 0 or i >= n or j >= n or not avail[i][j]:
                return

            # Not enough remaining rows
            #if n - i < n - n_Q:
            #    return

            # Place queen
            char += "." * j + "Q" + "." * (n-j-1)
            n_Q += 1

            if n_Q == n:
                res.append([char[k:k+n] for k in range(0, n*n, n)])
                return

            avail[i][j] = False
            changed = []

            # Vertical and diagonal False
            for d in range(1, n-i):
                for c in [j, j-d, j+d]:
                    if 0 <= c < n and avail[i+d][c]:
                        avail[i+d][c] = False
                        changed.append((i+d, c))

            # DFS
            for c in range(n):
                dfs(i+1, c, n_Q, char)

            # Backtracking
            avail[i][j] = True

            for r, c in changed:
                avail[r][c] = True

        for r in range(n):
            for c in range(n):
                if avail[r][c]:
                    dfs(r, c, 0, "")

        return res