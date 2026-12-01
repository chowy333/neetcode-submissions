class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        j = 0
        max_pro = 0
        for i in range(1, n):
            if prices[j] >= prices[i]:
                j = i
            else:
                max_pro = max(max_pro, prices[i]-prices[j])
        return max_pro
