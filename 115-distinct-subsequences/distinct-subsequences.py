class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # dp[j] = ways to form t[:j] from the prefix of s seen so far.
        # Iterate j downwards so each character of s is used at most once.
        if len(t) > len(s):
            return 0
        dp = [1] + [0] * len(t)
        for ch in s:
            for j in range(len(t), 0, -1):
                if t[j - 1] == ch:
                    dp[j] += dp[j - 1]
        return dp[len(t)]
