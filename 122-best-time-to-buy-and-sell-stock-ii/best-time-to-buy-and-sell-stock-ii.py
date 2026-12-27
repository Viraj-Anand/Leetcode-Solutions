class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Greedy: collect every upward step between consecutive days.
        return sum(max(0, prices[i] - prices[i - 1]) for i in range(1, len(prices)))
