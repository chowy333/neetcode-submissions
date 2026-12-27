class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        integer = int("".join(list(map(str, digits)))) + 1
        chars = list(str(integer))
        return list(map(int, chars))
        