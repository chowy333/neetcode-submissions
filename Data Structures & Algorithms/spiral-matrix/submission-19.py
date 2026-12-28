class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        res = []

        m = len(matrix)
        n = len(matrix[0])

        l, r = 0, n-1
        top, bottom = 0, m-1

        while l <= r and top <= bottom:
            
            if l == r == bottom == top:
                res.append(matrix[top][l])
                break

            if l == r:
                for i in range(top, bottom+1):
                    res.append(matrix[i][l])
                break 
        
            if top == bottom:
                for i in range(l, r+1):
                    res.append(matrix[top][i])
                break

            for i in range(l, r):
                res.append(matrix[top][i])
            
            for j in range(top, bottom):
                res.append(matrix[j][r])

            for i in range(r, l, -1):
                res.append(matrix[bottom][i])
            
            for j in range(bottom, top, -1):
                res.append(matrix[j][l])
            
            l += 1
            r -= 1
            top += 1
            bottom -= 1
        
        return res
"""
1 2 3 4

"""
        
        
        
        
        
        
        
        
        
        
        
        
        
"""        
        res = []
        left, right = 0, len(matrix[0])
        top, bottom = 0, len(matrix)

        while left < right and top < bottom:
            for i in range(left, right):
                res.append(matrix[top][i])
            top += 1

            for i in range(top, bottom):
                res.append(matrix[i][right-1])
            right -= 1 

            if not (left < right and top < bottom):
                break

            for i in range(right-1, left-1, -1):
                res.append(matrix[bottom-1][i])
            
            bottom -= 1

            for i in range(bottom-1, top-1, -1):
                res.append(matrix[i][left])
            
            left += 1
        
        return res
"""