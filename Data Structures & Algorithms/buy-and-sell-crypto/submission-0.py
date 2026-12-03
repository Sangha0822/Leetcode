class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        profit = 0
        lowest = max(prices)
        for price in prices:
            result = price - lowest
            if result > profit:
                profit = result
            if lowest > price:
                lowest = price
        return profit