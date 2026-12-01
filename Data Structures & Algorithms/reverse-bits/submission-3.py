class Solution:
    def reverseBits(self, n: int) -> int:
        
        # for loop 32 iterations

        # read each i element is 1 and multiply if it's one multiply 2**(31-i)

        # n & (1 << i) check i
                                    #   i 
        #00000000000000000000000000010101
        res = 0
        for i in range(32):
            if n & (1 << i):
                res += 2**(31-i)
        return res