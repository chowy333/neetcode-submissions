class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        n = len(temperatures)
        res = [0] * n
        
        #for i in range(n):
        #    j = i + 1
        #    while j < n:
        #        if temperatures[i] < temperatures[j]:
        #            j += 1
        #        else:
        #            break
        #    res[i] = j-i

        s = []
        n = len(temperatures)

        for i, t in enumerate(temperatures):
            while s and t > s[-1][0]:
                tem, index = s.pop()
                res[index] = i - index
                
            s.append((t,i))
        return res


        [30,38,30,36,35,40,28]

        (30,0), 


        #for i, t in enumerate(temperatures):
        #    while stack and t > stack[-1][0]:
        #        stackT, stackInd = stack.pop()
        #        res[stackInd] = i - stackInd
        #    stack.append((t, i))
        #return res

