"""

"""

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        n = len(word)
        visited = [[False]*cols for _ in range(rows)]

        def dfs(i, j, l):
            if l == n:
                return True
            if i < 0 or j < 0 or i >= rows or j >= cols:
                return False
            if visited[i][j] or board[i][j] != word[l]:
                return False

            visited[i][j] = True

            res = (dfs(i+1, j, l+1) or
                   dfs(i-1, j, l+1) or
                   dfs(i, j+1, l+1) or
                   dfs(i, j-1, l+1))
            
            visited[i][j] = False

            return res

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0] and not visited[r][c]:
                    if dfs(r,c,0):
                        return True
        return False

