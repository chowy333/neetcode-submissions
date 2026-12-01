class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        l = 0
        r = l+1
        m = 0

        while r<n:
            if prices[l] < prices[r]:
                profit = prices[r]-prices[l]
                m = max(profit, m)
                
            else:
                l = r
            r += 1

        return m 

    