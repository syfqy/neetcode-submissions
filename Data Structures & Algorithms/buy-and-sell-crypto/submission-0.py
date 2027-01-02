class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        profit = 0

        while r < len(prices):
            b, s = prices[l], prices[r]
            if s <= b:
                l = r
            if s > b:
                profit = max(profit, s-b)
            r+=1
        
        return profit