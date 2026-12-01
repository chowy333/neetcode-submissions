from collections import Counter 

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        n = len(strs)
        seen = {}
        res = []

        for i in strs:
            key = "".join(sorted(i))
            if key not in seen:
                res.append([i])
                index = len(res) - 1
                seen[key] = index
            else:
                index = seen[key]
                res[index].append(i)
            
        return res

    
        
           
        

