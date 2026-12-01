class Solution:
    def reverseBits(self, n: int) -> int:
        
        l = []

        for i in range(32):
            e = n & (1 << i)
            if e:
                l.append(1)
            else:
                l.append(0)
        
        res = 0
        for i, j in enumerate(l[::-1]):
            res += j * 2**i

        return res
