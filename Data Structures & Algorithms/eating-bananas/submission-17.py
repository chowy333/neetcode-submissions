class Solution:
    #def minEatingSpeed(self, piles: List[int], h: int) -> int:
#
    #    l = 1
    #    r = max(piles)
#
    #    while l <= r:
    #        m = (l+r) // 2
    #        total = 0
    #        for i in piles:
    #            a, b = divmod(i, m)
    #            if b != 0:
    #                total += a + 1
    #            else:
    #                total += a
    #                
    #        if total > h:
    #            l = m + 1
    #        else:
    #            r = m - 1
    #        
    #    return l

   
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = 0

        while l <= r:
            k = (l + r) // 2

            total = 0
            for p in piles:
                a, b = divmod(p, k)
                if b != 0:
                    total += a + 1
                else:
                    total += a
                    
            if total <= h:
                res = k
                r = k - 1
            else:

                l = k + 1
        return res