class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        
        if n == 1:
            return True
            
        def squre(n):
            if n >= 100:
                first = n // 100
                f_rem = n % 100
                second = f_rem // 10
                s_rem = f_rem % 10
                final  = s_rem
            elif n >= 10 and n < 100:
                first = 0
                second = n // 10
                s_rem = n % 10
                final  = s_rem
            else:
                first = 0
                second = 0
                final = n


            return first**2 + second**2 + final**2 
        
        a = squre(n)

        while a not in seen: #doesn't matter to put n
            seen.add(a)
            if a == 1:
                return True
            a = squre(a)
        
        return False







