class Solution:
    def racecar(self, target: int) -> int:
        dp = [0] * (target + 1)
        for t in range(1, target + 1):
            n = t.bit_length()
            if t == (1 << n) - 1:
                dp[t] = n  # n accelerations land exactly on t
                continue
            # overshoot to 2^n - 1, reverse, and cover the remaining distance
            dp[t] = n + 1 + dp[(1 << n) - 1 - t]
            # or stop short after n-1 accelerations, reverse, back up m steps, reverse again
            for m in range(n - 1):
                back = (1 << m) - 1
                dp[t] = min(dp[t], (n - 1) + 1 + m + 1 + dp[t - ((1 << (n - 1)) - 1) + back])
        return dp[target]
