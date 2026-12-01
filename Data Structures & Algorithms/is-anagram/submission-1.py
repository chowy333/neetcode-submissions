class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        def counter(s2):
            Hash = {}
            for i in s2:
                Hash[i] = Hash.get(i,0) + 1
            return Hash

        H1 = counter(s)
        H2 = counter(t)

        return H1.items() == H2.items()