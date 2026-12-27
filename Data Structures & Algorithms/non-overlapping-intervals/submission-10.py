"""
[1,2] [1,4], [2,4]

[1,4], [2, 3] [2, 5], [6,7]; return 1

[1,3] 

"""


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        intervals.sort()
        stack = []
        cnt = 0

        for interval in intervals:
            start = interval[0]
            end = interval[1]

            if stack and start < stack[-1][1]:
                cnt += 1
                stack[-1][1] = min(stack[-1][1], end)
            else:
                stack.append([start,end])
            
        return cnt

        