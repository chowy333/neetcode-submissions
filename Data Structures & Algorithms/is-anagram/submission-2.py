class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alpha_count_s = [0] * 26
        alpha_count_t = [0] * 26

        len_s = len(s)
        len_t = len(t)

        for char in s:
            i = ord(char)-ord("a")
            alpha_count_s[i] += 1
        
        for char in t:
            i = ord(char)-ord("a")
            alpha_count_t[i] += 1

        return True if alpha_count_t == alpha_count_s else False