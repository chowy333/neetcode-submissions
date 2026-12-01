import heapq

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        #n = len(intervals)
        #intervals.append(newInterval)
        #intervals.sort()

        n = len(intervals)
        l = 0
        r = n-1

        target = newInterval[0]
        while l<=r:
            mid = (l+r) // 2

            if intervals[mid][0] > target:
                r = mid - 1
            elif intervals[mid][0] < target:
                l = mid + 1
            else:
                l = mid
                break

        intervals.insert(l, newInterval)

        res = []
        for start, end in intervals:
            if res and start <= res[-1][1]:
                res[-1][1] = max(res[-1][1], end)
            else:
                res.append([start,end])
        
        return res