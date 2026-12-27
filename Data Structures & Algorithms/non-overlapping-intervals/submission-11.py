"""
[1,2] [1,4], [2,4]

[1,3], [1,2] [2, 5], [6,7]; return 1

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
                if stack[-1][1] > end:
                    stack.pop
                    stack.append([start, end])
                #stack[-1][1] = min(stack[-1][1], end)
            else:
                stack.append([start,end])
            
        return cnt

        