class Solution:
    def hammingWeight(self, n: int) -> int:
        

        10111 # how much while loop

        # calculate how many k iteration


        cnt = 0
        for i in range(32): 
             if n  & (1 << i):
                cnt += 1
        return cnt