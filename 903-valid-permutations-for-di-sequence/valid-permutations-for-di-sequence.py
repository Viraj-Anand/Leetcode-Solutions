class Solution:
    def numPermsDISequence(self, s: str) -> int:
        MOD = 10**9 + 7
        # dp[j]: ways for the prefix where the last element has relative rank j.
        dp = [1]
        for i, c in enumerate(s):
            n = i + 2
            new = [0] * n
            prefix = [0]
            for v in dp:
                prefix.append(prefix[-1] + v)
            for j in range(n):
                if c == 'I':
                    new[j] = prefix[j] % MOD          # previous rank < j
                else:
                    new[j] = (prefix[n - 1] - prefix[j]) % MOD  # previous rank >= j
            dp = new
        return sum(dp) % MOD
