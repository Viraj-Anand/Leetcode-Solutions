class Solution:
    def kInversePairs(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        # dp[j] = permutations of the current size with exactly j inverse pairs.
        dp = [1] + [0] * k
        for i in range(2, n + 1):
            new = [0] * (k + 1)
            window = 0  # sliding sum of dp[j - i + 1 .. j]
            for j in range(k + 1):
                window += dp[j]
                if j >= i:
                    window -= dp[j - i]
                new[j] = window % MOD
            dp = new
        return dp[k] % MOD
