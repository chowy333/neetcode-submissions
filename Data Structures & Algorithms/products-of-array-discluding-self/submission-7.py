class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)

        prefix = [1]
        postfix = []

        temp = 1
        for i in range(n):
            temp *= nums[i]
            prefix.append(temp)

        nums_r = nums[::-1]

        temp = 1
        for i in range(n):
            temp *= nums_r[i]
            postfix.append(temp)
        
        postfix = postfix[::-1]
        postfix.append(1)

        res = []
    
        for i in range(n):
            e = prefix[i] * postfix[i+1]
            res.append(e)
        
        return res
        #[1,2,4,6]
        #[1, 1, 2, 8, 48]
        #[48,48,24,6, 1]
        #48 24, 24, 8

# [-1,0,1,2,3]

# [ 1,-1,0,0,0,0]
# [ 0,0,6,6,3,1] 

