"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        n = len(intervals)
        l = [] 
        for i in range(n):
            l.append((intervals[i].start, intervals[i].end))
        
        l.sort()

        for i in range(n-1):
            if l[i][1] > l[i+1][0]:
                return False
                
        return True
        