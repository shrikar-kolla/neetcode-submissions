class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        max_profit = 0
        curr_profit = 0
        for r in range(len(prices)):
            curr_profit = prices[r] - prices[l]
            max_profit = max(max_profit, curr_profit)
            if prices[l] > prices[r]:
                l = r
        return max_profit
        