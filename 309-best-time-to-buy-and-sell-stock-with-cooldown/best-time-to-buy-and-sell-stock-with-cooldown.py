from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        hold = float("-inf")  # best profit while holding a share
        sold = 0              # best profit having just sold today (cooldown next)
        rest = 0              # best profit holding nothing and free to buy
        for p in prices:
            prev_sold = sold
            sold = hold + p
            hold = max(hold, rest - p)
            rest = max(rest, prev_sold)
        return max(sold, rest)
