class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        # list -> str -> int -> +1 -> str -> list

        n = len(digits)
        a = ""
        for i in range(n):
            a += str(digits[i])
        
        num = int(a) + 1

        txt = str(num)

        result = []

        for c in txt:
            result.append(int(c))

        return result