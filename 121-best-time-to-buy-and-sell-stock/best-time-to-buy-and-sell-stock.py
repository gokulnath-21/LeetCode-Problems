class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        low, best = float('inf'), 0
        for x in prices:
            best = max(best, x-low)
            low = min(low, x)
        return best