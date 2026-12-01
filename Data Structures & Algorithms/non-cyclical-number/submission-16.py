class Solution:
    def isHappy(self, n: int) -> bool:
        if n == 1000 or n == 100 or n == 10 or n == 1:
            return True
        
        seen = set()

        res = self.cal(n)

        while res:
            if res == 1:
                return True
            if res in seen:
                return False
            else:
                seen.add(res)
                
            res = self.cal(res)
        

        # cal, 
        # if result of cal == 1:
        #    return True
        # if you seen the result of cal in seen
        # return False

        #store it to the set
    
    def cal(self, k):
        if k > 99: # 3 digits
            f = k // 100
            re = k % 100 # 2 digits 
            s = re // 10
            t = re % 10
        elif k > 9: # 2 digits
            f = 0
            s = k // 10
            t = k % 10
        else:
            f = 0
            s = 0
            t = k
        
        return f**2 + s**2 + t**2
    