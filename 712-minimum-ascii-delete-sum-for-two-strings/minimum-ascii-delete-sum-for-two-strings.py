class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        # dp[j] = min delete cost to make s1[:i] and s2[:j] equal (rolling row over i)
        n = len(s2)
        dp = [0] * (n + 1)
        for j in range(1, n + 1):
            dp[j] = dp[j - 1] + ord(s2[j - 1])
        for a in s1:
            prev_diag = dp[0]
            dp[0] += ord(a)
            for j in range(1, n + 1):
                tmp = dp[j]
                if a == s2[j - 1]:
                    dp[j] = prev_diag
                else:
                    dp[j] = min(dp[j] + ord(a), dp[j - 1] + ord(s2[j - 1]))
                prev_diag = tmp
        return dp[n]
