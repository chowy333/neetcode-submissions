class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        n = len(intervals)
        intervals.sort()


        i = 0
        while i < n and newInterval[0] > intervals[i][0]:
            i += 1
        
        intervals = intervals[0:i] + [newInterval] + intervals[i:]

        stack = []

        for interval in intervals:
            start = interval[0]
            end = interval[1] 

            if stack and start <= stack[-1][1]:
                stack[-1][1] = max(stack[-1][1], end)
            else:
                stack.append([start, end])

        return stack
"""
[1,3] [2,5], [6, 7] 
[1, 5] 

"""