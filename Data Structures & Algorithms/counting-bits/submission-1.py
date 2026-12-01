class Solution:
    def countBits(self, n: int) -> List[int]:
        
        self.n = n

        res = [0]
        for i in range(1, n+1):
            e = self.count_1s(i)
            res.append(e)

        return res  
   
    def count_1s(self, k):
        self.k = k

        cnt = 0
        while k:
            k = k & (k-1)
            cnt += 1
        return cnt

4