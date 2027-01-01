from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        cnt = 0
        n_rows = len(grid)
        n_cols = len(grid[0])

        visited = [[False]*n_cols for _ in range(n_rows)]

        def dfs(i,j):
            if i < 0 or j < 0 or i >= n_rows or j >= n_cols or visited[i][j] or grid[i][j] == "0":
                return False
            
            visited[i][j] = True
        
            dfs(i+1,j)
            dfs(i-1,j)
            dfs(i,j+1)
            dfs(i,j-1)
            
            return True

        for r in range(n_rows):
            for c in range(n_cols):
                if not visited[r][c] and grid[r][c] == "1":
                    if dfs(r,c):
                        cnt += 1
        return cnt
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        