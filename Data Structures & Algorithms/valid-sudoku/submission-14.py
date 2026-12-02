class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        res = True
        rows = len(board)
        cols = len(board[0])

       # check row
        for r in range(rows):
            check = set()
            for i in board[r]:
                if i in check and i != ".":
                    res = False
                    break
                check.add(i)

       # check col
        for c in range(cols):
            check = set()
            col = [board[i][c] for i in range(rows)]
            
            for i in col:
                if i in check and i != ".":
                    res = False
                    break
                check.add(i)    

       # check box
        for by in range(3):
            for bx in range(3):
                check = set()
                for i in range(3):
                    for j in range(3):
                        cell = board[i+by*3][j+bx*3]
                        if cell in check and cell != ".":
                            res = False
                            break
                        check.add(cell)
        
        return res
                    