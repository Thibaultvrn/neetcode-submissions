class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        lowestsofar = prices[0]

        for price in prices:
            lowestsofar = min(lowestsofar, price)
            maxprofit = max(maxprofit, price - lowestsofar)
        return maxprofit