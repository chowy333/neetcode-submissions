"""
queries[j] 

where is 2 in which interval
which one is the minimum length

interval = [(3,1,3), (2,2,3), (5,3,7), (1,6,6))] 

query is 2,3,1,7,8,6

"""
import heapq
class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        
        n = len(intervals)
        intervals.sort()
        res = {}
        min_heap, i = [], 0
        for q in sorted(queries):
            
            while i<n and intervals[i][0] <= q:
                l,r = intervals[i]
                heapq.heappush(min_heap, (r-l+1, l, r))
                i += 1
            while min_heap and min_heap[0][2] < q:
                heapq.heappop(min_heap)
            if min_heap:
                res[q] = min_heap[0][0]
            else:
                res[q] = -1
            
        return [res[q] for q in queries]
