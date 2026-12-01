class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        n = len(temperatures)
        res = [0] * n
        
        #for i in range(n):
        #    for j in range(i+1, n):
        #        if temperatures[i] < temperatures[j]:
        #            res[i] = j-i
        #            break
        #        else:
        #            continue
        #return res

        s = []
        n = len(temperatures)
        for i in range(n):
            while s and s[-1][0] < temperatures[i]:
                t, index = s.pop()
                res[index] = i-index
            s.append((temperatures[i], i))
        
        return res





        #s = []
        #n = len(temperatures)
#
        #for i, t in enumerate(temperatures):
        #    while s and t > s[-1][0]:
        #        tem, index = s.pop()
        #        res[index] = i - index              
        #    s.append((t,i)) # to put the res list later
        #return res

