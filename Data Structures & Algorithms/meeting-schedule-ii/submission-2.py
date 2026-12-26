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

        













        intervals.sort(key=lambda Interval: Interval.start)

        heap = []
        res = 0

        for Interval in intervals:
            start = Interval.start
            end = Interval.end

            if heap and heap[0][0] <= start:
                heapq.heappop(heap)

            heapq.heappush(heap, [end, start])
        
        return len(heap)