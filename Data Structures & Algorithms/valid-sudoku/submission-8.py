class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # every row check
        for j in range(9):
            row_seen = set()
            for i in range(9):
                    if board[j][i] == ".":
                        pass
                    elif board[j][i] not in row_seen:
                        row_seen.add(board[j][i])
                    else: #board[j][i] in row_seen:
                        return False
                


        # every colum check
        for j in range(9):
            column_seen = set()
            for i in range(9):
                    if board[i][j] == ".":
                        pass
                    elif board[i][j] not in column_seen:
                        column_seen.add(board[i][j])
                    else: #board[i][j] in column_seen:
                        return False


        # 1st sub box = [l[0][0:3], l[1][0:3], l[2][0:3]]
        # 2nd sub box = [l[0][3:6], l[1][3:6], l[2][3:6]]
        # 3rd sub box = [l[0][6:9], l[1][6:9], l[2][6:9]]

        # 4th sub box = [l[3][0:3], l[4][0:3], l[5][0:3]]
        # 5th sub box = [l[3][3:6], l[4][3:6], l[5][3:6]]
        # 6rd sub box = [l[3][6:9], l[4][6:9], l[5][6:9]]
        # ... 9th sub box = [l[6][6:9], l[7][6:9], l[8][6:9]]

        # 9 sub boxes check

        for c in range(0, 9, 3):
            for r in range(0, 9, 3):
                sub_seen = set()

                for s_c in range(c, c+3):
                    for s_r in range(r, r+3):
                        
                        if board[s_c][s_r] == ".":
                            pass
                        elif board[s_c][s_r] not in sub_seen:
                            sub_seen.add(board[s_c][s_r])
                        else:
                            return False
                
                
    #    sub1_seen = set()
    #    for j in range(3):
    #        for i in range(3):
    #            if board[j][i] == ".":
    #                pass
    #            elif board[j][i] not in sub1_seen:
    #                sub1_seen.add(board[j][i])
    #            else: #i in  sub_seen:
    #                return False
    #   
    #    sub2_seen = set()    
    #    for j in range(3):
    #        for i in range(3, 6):
    #            if board[j][i] == ".":
    #                pass
    #            elif board[j][i] not in sub2_seen:
    #                sub2_seen.add(board[j][i])
    #            else: #i in  sub_seen:
    #                return False
    #    
    #    sub3_seen = set() 
    #    for j in range(3):
    #        for i in range(6, 9):
    #            if board[j][i] == ".":
    #                pass
    #            elif board[j][i] not in sub3_seen:
    #                sub3_seen.add(board[j][i])
    #            else: #i in  sub_seen:
    #                return False
    #    
    #    sub4_seen = set() 
    #    for j in range(3,6):
    #        for i in range(3):
    #            if board[j][i] == ".":
    #                pass
    #            elif board[j][i] not in sub4_seen:
    #                sub4_seen.add(board[j][i])
    #            else: #i in  sub_seen:
    #                return False
    #    
    #    sub5_seen = set() 
    #    for j in range(3,6):
    #        for i in range(3,6):
    #            if board[j][i] == ".":
    #                pass
    #            elif board[j][i] not in sub5_seen:
    #                sub5_seen.add(board[j][i])
    #            else: #i in  sub_seen:
    #                return False
#
    #    sub6_seen = set() 
    #    for j in range(3,6):
    #        for i in range(6,9):
    #            if board[j][i] == ".":
    #                pass
    #            elif board[j][i] not in sub6_seen:
    #                sub6_seen.add(board[j][i])
    #            else: #i in  sub_seen:
    #                return False
    #        
    #    sub7_seen = set() 
    #    for j in range(6,9):
    #        for i in range(3):
    #            if board[j][i] == ".":
    #                pass
    #            elif board[j][i] not in sub7_seen:
    #                sub7_seen.add(board[j][i])
    #            else: #i in  sub_seen:
    #                return False
#
    #    sub8_seen = set() 
    #    for j in range(6,9):
    #        for i in range(3,6):
    #            if board[j][i] == ".":
    #                pass
    #            elif board[j][i] not in sub8_seen:
    #                sub8_seen.add(board[j][i])
    #            else: #i in  sub_seen:
    #                return False
#
    #    sub9_seen = set() 
    #    for j in range(6,9):
    #        for i in range(6,9):
    #            if board[j][i] == ".":
    #                pass
    #            elif board[j][i] not in sub9_seen:
    #                sub9_seen.add(board[j][i])
    #            else: #i in  sub_seen:
    #                return False

        return True

                

        
#[["1","2",".",".","3",".",".",".","."],
# ["4",".",".","5",".",".",".",".","."],
# [".","9","8",".",".",".",".",".","3"],
# ["5",".",".",".","6",".",".",".","4"],
# [".",".",".","8",".","3",".",".","5"],
# ["7",".",".",".","2",".",".",".","6"],
# [".",".",".",".",".",".","2",".","."],
# [".",".",".","4","1","9",".",".","8"],
# [".",".",".",".","8",".",".","7","9"]]
