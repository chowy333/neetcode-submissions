from collections import defaultdict
from itertools import product
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        nums = defaultdict(list)
    
        nums[2] = ["a","b","c"]
        nums[3] = ["d","e","f"]
        nums[4] = ["g","h","i"]
        nums[5] = ["j","k","l"]
        nums[6] = ["m","n","o"]
        nums[7] = ["p","q","r","s"]
        nums[8] = ["t","u","v"]
        nums[9] = ["w","x","y","z"]

        n = len(digits)
        res = []
        if not n:
            return res

        for i in range(n):
            res.append(nums[int(digits[i])])
            
        return ["".join(list(com)) for com in product(*res)]