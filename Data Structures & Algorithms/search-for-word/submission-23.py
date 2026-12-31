"""

"""

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        n = len(word)
        visited = set()

        def dfs(i, j, l):
            if l == n:
                return True
            if i < 0 or j < 0 or i >= rows or j >= cols:
                return False
            if (i,j) in visited or board[i][j] != word[l]:
                return False

            visited.add((i,j))

            res = (dfs(i+1, j, l+1) or
                   dfs(i-1, j, l+1) or
                   dfs(i, j+1, l+1) or
                   dfs(i, j-1, l+1))
            
            visited.remove((i,j))

            return res

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0] and not (r,c) in visited:
                    if dfs(r,c,0):
                        return True
        return False

