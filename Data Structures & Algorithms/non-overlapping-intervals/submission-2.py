class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        intervals.sort()

        res = 0
        res_list = []

        for start, end in intervals:

            if res_list and res_list[-1][1] > start:
                res_list[-1][1] = min(res_list[-1][1], end)
                res += 1 
            else:
                res_list.append([start,end])

        return res