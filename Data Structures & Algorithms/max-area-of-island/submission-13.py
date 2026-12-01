from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        res = 0
        direction = [[1,0], [-1,0], [0,1], [0,-1]]


        def bfs(r,c):

            nonlocal cnt

            q = deque()
            q.append((r,c))

            while q:
                
                e = q.popleft()
                visited.add((e[0],e[1]))

                for dx,dy in direction:
                    nx = e[0]+dx
                    ny = e[1]+dy
                    if nx<0 or ny<0 or nx>=rows or ny>=cols or (nx,ny) in visited or grid[nx][ny] == 0:
                        pass
                    else:
                        q.append((nx,ny))
                        visited.add((nx,ny))
                        cnt += 1        
            return cnt

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    cnt = 1
                    bfs(r,c)
                    res = max(res, cnt)
        return res
            