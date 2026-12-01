class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        l = 0
        r = m - 1
        res = False

        def BS(a:List[int], t:int)->bool:
            b = len(a)
            left = 0
            right = b-1
            
            while left <= right:

                mid = (left+right) // 2

                if t == a[mid]:
                    return True
                elif t < a[mid]:
                    right = mid - 1
                else:
                    left = mid + 1

            return False



        while l <= r:
            middle = (l + r) // 2
            if matrix[middle][0] <= target and target <= matrix[middle][-1]:
                return BS(matrix[middle], target)
            elif target < matrix[middle][0]:
                r = middle - 1
            else:
                l = middle + 1  
        
        return res
    
        