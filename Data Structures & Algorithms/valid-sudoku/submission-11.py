class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = len(board)
        cols = len(board[0])

        res = True
        # All rows
        for r in range(rows):
            res *= self.isValid_unit(board[r])
        
        # All cols
        for c in range(cols):
            col = [board[r][c] for r in range(rows)]
            res *= self.isValid_unit(col)

        # small boxes
        for r in range(0, rows, 3):
            for c in range(0, cols, 3):
                temp = []
                for i in range(3):
                    for j in range(3):
                        temp.append(board[r+i][c+j])
                
                res *= self.isValid_unit(temp)

        return True if res == 1 else False


    def isValid_unit(self, nums: List[str])->bool:

        n = len(nums)
        seen = {}

        for i in range(n):
            
            if nums[i] == ".":
                continue
            
            if (nums[i] not in seen):
                seen[nums[i]] = 1
            else:
                return False
        
        return True

