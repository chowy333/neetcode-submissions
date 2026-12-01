class Solution:
    def myPow(self, x: float, n: int) -> float:
        
        if not n:
            return 1
        
        if x == 0 and n:
            return 0
        
        def recur(x, n):

            if n == 0:
                return 1

            if n < 0:
                return 1 / recur(x, -n)

            half = recur(x, n//2)

            if n % 2 == 0: 
                return half * half
            else:
                return x * half * half
        
        return recur(x,n)
"""
2**16 => 2**8 * 2**8 => 4 => 2 => 1 => 0 
"""
        
        
        