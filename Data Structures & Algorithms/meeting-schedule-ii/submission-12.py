"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""


"""
(0, 40)
(5, 10) (15, 20)

min_heap = [(10, 5), (40, 0)]
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        intervals.sort(key= lambda Interval: Interval.start)

        min_heap = []

        for interval in intervals:
            cur_start = interval.start
            cur_end = interval.end

            if min_heap and cur_start >= min_heap[0][0]:
                heapq.heappop(min_heap)

            heapq.heappush(min_heap, (cur_end, cur_start))

        return len(min_heap)



