class Solution:
    def hammingWeight(self, n: int) -> int:
        
        cnt = 0 


        #10111 & (10111 - 1) = 10110
        #10110 & (10110 - 1) = 10100
        #10100 & (10100 - 1) = 10000
        #10000 & (10000 - 1) = 00000

        while n != 0:
            n = n & (n-1)
            cnt +=1
        
        return cnt



        
        