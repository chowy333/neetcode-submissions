class Solution:
    def getSum(self, a: int, b: int) -> int:
        
        carry = (a&b) << 1 
        res_no_carry = a^b

        return carry + res_no_carry

 