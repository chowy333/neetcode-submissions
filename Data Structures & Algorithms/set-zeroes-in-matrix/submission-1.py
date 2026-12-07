class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        rows = len(matrix)
        cols = len(matrix[0])

        zeros_row = set()
        zeros_col = set()
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    zeros_row.add(r)
                    zeros_col.add(c)
        

        for r in range(rows):
            for c in range(cols):
                if r in zeros_row or c in zeros_col:
                    matrix[r][c] = 0
        



