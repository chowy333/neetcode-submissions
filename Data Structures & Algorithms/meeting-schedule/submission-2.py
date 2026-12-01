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




# [(0,30), (5, 10), (15, 20)]

# check start time
# a1[0][0] < a2[1][0]
# if a1[0][1] < a2[1][0]:
#           True

# sort first by start time
# do for loop to check above
# just compare above between two

# nlogn, 1

