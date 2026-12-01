class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        n = len(piles)

        l = 1
        r = max(piles)

        while l < r:
            m = (l+r) // 2

            total_h = 0
            for i in range(n):
                a,b = divmod(piles[i], m)
                total_h += a + (b > 0)
            
            if total_h > h:
                l = m+1
            else:
                r = m
        
        return l


        # if lower than equal to h
            # check it's the minimum hour
        # elif larger than h
            # update l
        # 