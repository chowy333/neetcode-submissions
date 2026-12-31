"""
BFS approach
find the first letter

If I find that, do BFS to find the next letter

"""

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        n = len(word)
        rows = len(board)
        cols = len(board[0])
        visited = [[False]*cols for _ in range(rows)]

        def dfs(i, j, k):

            

            if i >= rows or i < 0 or j >= cols or j < 0:
                return False
            
            if visited[i][j] or board[i][j] != word[k]:
                return False

            if k == n-1:
                return True
                
            visited[i][j] = True
            
            res = (
                    dfs(i+1,j,k+1) or
                    dfs(i-1,j,k+1) or
                    dfs(i,j+1,k+1) or
                    dfs(i,j-1,k+1)
            )

            visited[i][j] = False
        
            return res

        for r in range(rows):
                for c in range(cols):          
                    if board[r][c] == word[0] and not visited[r][c]:
                        if dfs(r,c,0):
                            return True

        return False
