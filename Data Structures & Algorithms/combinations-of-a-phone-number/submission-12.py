from collections import defaultdict
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
    
        nums = defaultdict(list)
    
        nums["2"] = ["a","b","c"]
        nums["3"] = ["d","e","f"]
        nums["4"] = ["g","h","i"]
        nums["5"] = ["j","k","l"]
        nums["6"] = ["m","n","o"]
        nums["7"] = ["p","q","r","s"]
        nums["8"] = ["t","u","v"]
        nums["9"] = ["w","x","y","z"]

        res = []
        n = len(digits)
        
        if n == 0:
            return res

        def dfs(i, subset):
            
            if i > n or len(subset) > n:
                return
            
            if i == n:
                res.append("".join(subset.copy()))
                return 
            
            for char in nums[digits[i]]:
                subset.append(char)
                dfs(i+1, subset)
                subset.pop()

            
        dfs(0, [])
        return res

"""
34

[dg, ]
i = 0
digit 3 d dfs(1, d)-> digit 4 g dfs(2, dg), digit 4 dh di d
"""















        #n = len(digits)
        #res = []
        #if not n:
        #    return res
#
        #for i in range(n):
        #    res.append(nums[int(digits[i])])
        #    
        #return ["".join(list(com)) for com in product(*res)]