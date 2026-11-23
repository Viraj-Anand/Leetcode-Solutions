from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        least_so_far = float('inf')
        profit = 0

        for price in prices:
            least_so_far = min(least_so_far, price)
            profit = max(profit, price - least_so_far)

        return profit
