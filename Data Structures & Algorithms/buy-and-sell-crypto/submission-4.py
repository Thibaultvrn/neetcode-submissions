class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        MaxP = 0
        minP = prices[0]

        for p in prices:
            MaxP = max(MaxP, p - minP)
            minP = min(p, minP)
        
        return MaxP