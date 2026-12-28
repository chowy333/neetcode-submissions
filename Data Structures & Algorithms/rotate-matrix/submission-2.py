class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        l, r = 0, n-1
        top, bottom = 0, n-1
        while l < r:
            
            for i in range(r-l):
                topleft = matrix[top][l + i]
                matrix[top][l+i] = matrix[bottom-i][l]
                matrix[bottom-i][l] = matrix[bottom][r-i]
                matrix[bottom][r-i]= matrix[top+i][r]
                matrix[top+i][r] = topleft
            
            top += 1 
            bottom -= 1

            if top >= bottom:
                return
            
            l += 1
            r -= 1

"""
1 2 3
4 5 6
7 8 9 

1 2 3 4
5 6 7 8
a b c d
e f g h


"""


#        l, r = 0, len(matrix)-1
#
#        while l < r:
#            for i in range(r-l):
#                top, bottom = l, r
#
#                topleft = matrix[top][l + i]
#                matrix[top][l+i] = matrix[bottom-i][l]
#                matrix[bottom-i][l] = matrix[bottom][r-i]
#                matrix[bottom][r-i] = matrix[top+i][r]
#                matrix[top+i][r] = topleft
#            r -= 1
#            l += 1





