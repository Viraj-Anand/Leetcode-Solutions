from typing import List


class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        if not prices:
            return 0
        cash = 0  # best profit holding no stock
        hold = -prices[0]  # best profit holding a stock
        for p in prices[1:]:
            cash = max(cash, hold + p - fee)  # pay the fee on the sell
            hold = max(hold, cash - p)
        return cash
