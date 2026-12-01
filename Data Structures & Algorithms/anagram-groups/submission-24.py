from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:      

        res = defaultdict(list)
        ans = []

        for i in range(len(strs)):
            cnt = [0] * 26
            word = strs[i]
            for char in word:
                cnt[ord(char)-ord("a")] += 1
            
            res[tuple(cnt)].append(word)
        
        for i in res.values():
            ans.append(i)

        return ans
"""
Input: strs = ["act","pots","tops","cat","stop","hat"]

Output: [["hat"],["act", "cat"],["stop", "pots", "tops"]]
"""

