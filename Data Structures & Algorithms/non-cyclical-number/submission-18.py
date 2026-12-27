class Solution:
    def isHappy(self, n: int) -> bool:
        
        res = n
        chk = set()
        while res:
            # get square sum
            res = self.Happy_num(res)

            if res == 1:
                return True
            
            if res in chk:
                return False
            chk.add(res)

    def Happy_num(self, n:int)->int:
        string = str(n)
        res = 0

        for s in string:
            res += int(s)**2
        
        return res
