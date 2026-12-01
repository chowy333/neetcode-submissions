from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        cnt = 0
        visited = set() 
        direction = [[1,0], [-1,0], [0,1], [0,-1]]
        rows = len(grid)
        cols = len(grid[0])
        
        def bfs(r,c):
            q = deque()
            visited.add((r,c))
            q.append((r,c))
   
            while q:
                (r,c) = q.popleft()
 
                for x , y in direction:
                    nx = x + r
                    ny = y + c
                    if nx < 0 or ny < 0 or nx >= rows or ny >= cols or grid[nx][ny] == "0" or (nx,ny) in visited:
                        continue
                    else:
                        visited.add((nx,ny))
                        q.append((nx,ny))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    bfs(r,c)
                    cnt +=1
        return cnt
