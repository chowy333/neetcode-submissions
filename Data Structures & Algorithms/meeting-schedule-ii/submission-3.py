"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        n = len(intervals)

        intervals.sort(key = lambda Interval: Interval.start)
        min_heap = []
        for Interval in intervals:
            
            if min_heap and Interval.start >= min_heap[0][0]:
                heapq.heappop(min_heap)

            heapq.heappush(min_heap, (Interval.end, Interval.start))

        return len(min_heap)







