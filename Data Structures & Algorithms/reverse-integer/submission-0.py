class Solution:
    def reverse(self, x: int) -> int:
        
        if x >= 0:
            s = str(x)[::-1]
            if int(s) > 2**31 - 1:
                return 0
            else:
                return int(s)
        else:
            s = str(x)[1:][::-1]

            if abs(int(s)) > 2**31:
                return 0
            else:
                return -int(s)
        
    # 7646324321 is outside of 31 bit integer range 