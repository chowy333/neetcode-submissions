class Solution:
    def maxProfit(self, prices: List[int]) -> int:
       
        n = len(prices)
        l = 0 
        r = 1
        result = 0

        while l<r and r < n:
            if prices[l] < prices[r]:
                result = max(result, prices[r]-prices[l])
                r += 1
            else:
                l = r
                r += 1
            
        return result
