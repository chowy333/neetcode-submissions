"""
a = 100
b = 111

a+b = 1011

carry(1000) = (a & b) << 1
xor (011)

carry = 0000
xor = 1011 


1
1

12 + 5

01100 (12)
00110 (5)

carry = 01000
xor =   01010

carry = 10000
xor = 00010

carry = 00000
xor = 10010

10010
"""

class Solution:
    def getSum(self, a: int, b: int) -> int:
       mask = 0xFFFFFFFF
       a &= mask
       b &= mask

       while b != 0:
            carry = (a&b) << 1
            a = (a^b) & mask
            b = carry & mask
       return a if a <= 0x7FFFFFFF else ~(a^mask)



