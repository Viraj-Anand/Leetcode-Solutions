class Solution:
    def integerBreak(self, n: int) -> int:
        # dp[i] is the best product from breaking i into at least two positive integers.
        dp = [0] * (n + 1)
        for i in range(2, n + 1):
            for j in range(1, i):
                # the other part i - j is either kept whole or broken further
                dp[i] = max(dp[i], j * (i - j), j * dp[i - j])
        return dp[n]
