class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        # change the list to the number
        # +1
        # make them to the list

        n = len(digits)
        num = 0
        for i in range(n):
            num += digits[i] * 10**(n-1-i)
        
        num += 1

        res = list(map(int, str(num)))

        return res




