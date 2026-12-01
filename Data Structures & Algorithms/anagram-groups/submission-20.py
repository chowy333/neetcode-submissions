from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:      

        res = defaultdict(list)

        for w in strs:
            Counter = [0] * 26
            for c in w:
                Counter[ord(c)-ord("a")] += 1    #[1, 0, 1, 0 ... 1 ... 0]

            res[tuple(Counter)].append(w)
        
        return list(res.values()) 

"""
Input: strs = ["act","pots","tops","cat","stop","hat"]

Output: [["hat"],["act", "cat"],["stop", "pots", "tops"]]
"""

