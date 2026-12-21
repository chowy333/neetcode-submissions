class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)

        stack = []
        res = [0] * n
        for i, t in enumerate(temperatures):
            if not stack:
                stack.append((t, i))
                continue
            if stack[-1][0] >= t:
                stack.append((t, i))
            else:
                while stack and stack[-1][0] < t:
                    (prev_t, prev_i) = stack.pop()
                    res[prev_i] = i - prev_i
                stack.append((t, i))
        return res
            


"""
1    0 
[30, 30, 31 ]
"""