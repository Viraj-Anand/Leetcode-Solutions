from typing import List


class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # Unbounded knapsack counting combinations: coins in the outer loop so each
        # multiset is counted once, regardless of order. O(amount * len(coins)) time, O(amount) space.
        dp = [0] * (amount + 1)
        dp[0] = 1
        for coin in coins:
            for a in range(coin, amount + 1):
                dp[a] += dp[a - coin]
        return dp[amount]
