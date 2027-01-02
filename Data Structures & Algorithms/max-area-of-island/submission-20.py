

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n_rows = len(grid)
        n_cols = len(grid[0])

        visited = [[False]*n_cols for _ in range(n_rows)]

        Max_cnt = 0
        
        def dfs(i,j):
            nonlocal Max_cnt, area

            if i < 0 or j < 0 or i >= n_rows or j >= n_cols or visited[i][j] or grid[i][j] == 0:
                return
   
            visited[i][j] = True
            area += 1

            dfs(i+1, j)
            dfs(i-1, j)
            dfs(i, j+1)
            dfs(i, j-1)

        for r in range(n_rows):
            for c in range(n_cols):
                if grid[r][c] == 1 and not visited[r][c]:
                    area = 0
                    dfs(r,c)
                    Max_cnt = max(Max_cnt, area)  
        return Max_cnt
            