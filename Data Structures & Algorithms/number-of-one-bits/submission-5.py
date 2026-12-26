class Solution:
    def hammingWeight(self, n: int) -> int:
        
        binary_str = format(n, "032b")
        res = 0 
        for i in range(32):
            if binary_str[i] == "1":
                res += 1
        return res
       