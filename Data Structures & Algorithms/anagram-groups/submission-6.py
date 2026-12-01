from collections import Counter 

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        n = len(strs)

        seen = {}

        for i in strs:
            cnt = Counter(i)
            key = frozenset(cnt.items())
            if key not in seen:
                seen[key] = [i]
            else:
                seen[key].append(i)

        return list(seen.values())
