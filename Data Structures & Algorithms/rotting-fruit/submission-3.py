from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        q = deque()
        fresh = 0

        def add_cell(r,c):
            if r<0 or r >= rows or c<0 or c >= cols or (r,c) in visited or grid[r][c] == 0:
                return

            nonlocal fresh

            visited.add((r,c))
            fresh -= 1
            q.append((r,c))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    visited.add((r,c))
                    q.append((r,c))
                
                if grid[r][c] == 1:
                    fresh += 1 

        cnt = 0

        while q and fresh > 0: 
            for i in range(len(q)):
                r,c = q.popleft()

                add_cell(r+1, c)
                add_cell(r-1, c)
                add_cell(r, c-1)
                add_cell(r, c+1)
            cnt += 1
        
        return cnt if not fresh else -1