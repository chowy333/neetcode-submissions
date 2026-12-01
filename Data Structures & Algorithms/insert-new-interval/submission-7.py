import heapq

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        n = len(intervals)

        l, r = 0, n-1

        target = newInterval[0]
        while l <= r:
            mid = (l+r)//2

            if intervals[mid][0] > target:
                r = mid-1
            elif intervals[mid][0] < target:
                l = mid+1
            else:
                l = mid
                break
        
        intervals.insert(l, newInterval)

        res = []

        for start, end in intervals:
            if res and res[-1][1] >= start:
                res[-1][1] = max(res[-1][1], end)

            else: res.append([start, end])
    
        return res
    