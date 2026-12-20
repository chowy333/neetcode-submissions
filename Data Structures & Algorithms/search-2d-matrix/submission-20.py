class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        rows = len(matrix)
        cols = len(matrix[0])

        res = []

        for i in range(rows):
            res.extend(matrix[i])
        
        return self.BinarySearch(res, target)

    def BinarySearch(self, arr:List[int], target:int)->bool:

        n = len(arr)

        l = 0
        r = n-1

        while l <= r:
            mid = (l+r)//2

            if arr[mid] > target:
                r = mid - 1
            elif arr[mid] < target:
                l = mid + 1
            else:
                return True
        
        return False























