from collections import Counter 

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        seen  = {}
        res = []

        for i in strs:
            key = "".join(sorted(i))

            if key not in seen:
                res.append([i])
                seen[key] = len(res) - 1 
            else:
                index = seen[key]
                res[index].append(i)
        return res
           
        

