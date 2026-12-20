class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l = 1
        r = max(piles)

        
        while l < r:
            mid = (l+r) // 2

            # calculate the eating hour using mid
            eating_h = 0
            for p in piles:
                a,b = divmod(p, mid)
                if b:
                    eating_h += a+1 
                else:
                    eating_h += a

            if eating_h > h:
                l = mid + 1
            else:
                r = mid
        
        return l




























       