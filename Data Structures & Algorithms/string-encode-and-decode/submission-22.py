class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            l = len(word)
            res += str(l) + "#" + word
        return res

    def decode(self, s: str) -> List[str]:
        
        res = []

        i = start = 0
        l = len(s)

        while i < l:

            if s[i] == "#":
                word_l = int(s[start:i])
                res.append(s[i+1: i+1+word_l])
                start = i+1+word_l
                i = i+1+word_l
            else:
                i += 1
        
        return res
        