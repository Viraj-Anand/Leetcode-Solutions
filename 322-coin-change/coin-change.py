class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # Bottom-up DP: dp[a] is the fewest coins that sum to a (inf if impossible).
        # Iterative, so a large amount cannot exceed Python's recursion limit.
        INF = float('inf')
        dp = [0] + [INF] * amount
        for a in range(1, amount + 1):
            for c in coins:
                if c <= a and dp[a - c] + 1 < dp[a]:
                    dp[a] = dp[a - c] + 1
        return dp[amount] if dp[amount] != INF else -1

        