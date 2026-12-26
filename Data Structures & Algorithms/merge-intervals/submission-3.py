class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals.sort()
        stack = []
        for interval in intervals:
            cur_start = interval[0]
            cur_end = interval[1]

            if stack and cur_start <= stack[-1][1]:
                stack[-1][1] = max(stack[-1][1], cur_end)
            else:
                stack.append([cur_start, cur_end])
        
        return stack