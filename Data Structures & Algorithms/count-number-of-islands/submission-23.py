from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        cnt = 0
        visited = set() 
        direction = [[1,0], [-1,0], [0,1], [0,-1]]
        rows = len(grid)
        cols = len(grid[0])

        def dfs(r,c):
            if r<0 or c<0 or r>=rows or c>=cols or grid[r][c] =="0" or (r,c) in visited:
                return

            visited.add((r,c))
            for dx, dy in direction:
                nx = r + dx
                ny = c + dy
                dfs(nx, ny)
                    
       
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    dfs(r,c)
                    cnt += 1
        return cnt
    
