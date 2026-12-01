class Solution:
    def isPalindrome(self, x: int) -> bool:
        
        s = str(x)
        n = len(s)
        l = 0
        r = n-1

        while l<r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        
        return True
        # int-> str
        # len(x) = n 
        # -121 is palindromes? False
        # 1111