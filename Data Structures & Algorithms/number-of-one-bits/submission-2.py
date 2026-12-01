class Solution:
    def hammingWeight(self, n: int) -> int:
        
        # calculate how many k iteration
        cnt = 0
        

        while n:
            n = n & (n-1)
            cnt += 1
        return cnt

        #for i in range(32): 
        #     if n  & (1 << i):
        #        cnt += 1
        #return cnt