class Solution:

    def encode(self, strs: List[str]) -> str:
        n = len(strs)
        
        res = []
        for w in strs:
            n = len(w)
            res.append(str(str(n) + "#" + w))

        return "".join(res)

    def decode(self, s: str) -> List[str]:
        
        res = []

        n = len(s)

        start = 0
        p = 0
        while start < n:

            while s[p] != "#":
                p += 1 
    
            n_c = s[start:p]
            num = int(n_c)
            
            res.append(s[p+1:p+1+num])

            start = p = p+1+num

        return res

        "5#Hello5#World"