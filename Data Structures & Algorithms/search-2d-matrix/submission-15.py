class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        rows = len(matrix)
        cols = len(matrix[0])

        arr = []

        for i in range(rows):
            arr += matrix[i]
        
        l = 0
        r = (rows*cols) - 1

        while l <= r:
            m = (l+r) // 2

            if arr[m] < target:
                l = m+1
            elif arr[m] > target:
                r = m-1
            else:
                return True
        
        return False