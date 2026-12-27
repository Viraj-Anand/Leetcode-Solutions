class Solution:
    def numTrees(self, n: int) -> int:
        # Catalan numbers: dp[i] = sum of dp[left] * dp[i - 1 - left]. O(n^2).
        dp = [1] + [0] * n
        for nodes in range(1, n + 1):
            for left in range(nodes):
                dp[nodes] += dp[left] * dp[nodes - 1 - left]
        return dp[n]
