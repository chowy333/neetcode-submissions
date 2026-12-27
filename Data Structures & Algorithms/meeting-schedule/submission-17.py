"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        
        intervals.sort(key=lambda Interval: Interval.start)

        stack = []

        for interval in intervals:
            
            if stack and interval.start < stack[-1][1]:
                return False
            else:
                stack.append([interval.start, interval.end])
        
        return True

        