class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        res = 0
        direction = [[1,0], [-1,0], [0,1], [0,-1]]


        def dfs(r,c):

            nonlocal cnt
            # base condtion
            if r<0 or c<0 or r>=rows or c>= cols or (r,c) in visited or grid[r][c] == 0:
                return
            
            visited.add((r,c))

            for dx,dy in direction:
                nx = r+dx
                ny = c+dy
                if nx<0 or ny<0 or nx>=rows or ny>=cols or (nx,ny) in visited or grid[nx][ny] == 0:
                    pass
                else:
                    dfs(nx,ny)
                    cnt += 1
            
            return cnt
           

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    cnt = 1
                    dfs(r,c)
                    res = max(res, cnt)
        return res
            