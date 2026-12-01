class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0

        n = len(prices)
        slow = 0

        for fast in range(1, n):
            if prices[fast] - prices[slow] <= 0: 
                slow = fast
            else:
                profit = max(profit, prices[fast] - prices[slow])
    
        return profit