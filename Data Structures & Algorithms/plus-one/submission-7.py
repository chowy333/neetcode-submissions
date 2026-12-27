class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        # integer list to single integer
        res = int("".join(list(map(str, digits))))
        # plus one
        res += 1
        # single integer to integer list
        return list(map(int, list(str(res))))