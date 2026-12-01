class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        res = 0

        while l <= r:
            m = (l+r) // 2
            total = 0
            for p in piles:
                a,b = divmod(p,m)
                if b != 0:
                    total += a +1
                else:
                    total += a
            if total > h :
                l = m + 1
            else:
                res = m
                r = m-1
        
        return res

        