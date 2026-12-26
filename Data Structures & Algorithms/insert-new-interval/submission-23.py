class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        n = len(intervals)
        
        if n == 0:
            return [newInterval]

        # new_interval is first
        i = 0
        while i < n and intervals[i][0] < newInterval[0]:
            i += 1 

        intervals = intervals[:i] + [newInterval] + intervals[i:]

        # newInterval starts earlier
        stack = []
        for interval in intervals:
            start = interval[0]
            end  = interval[1]

            if stack and start <= stack[-1][1]:
                stack[-1][1] = max(end, stack[-1][1])
                continue

            stack.append([start, end])
    
        return stack