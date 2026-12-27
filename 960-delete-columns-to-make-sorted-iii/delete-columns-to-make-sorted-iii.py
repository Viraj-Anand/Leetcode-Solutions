from typing import List


class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        m = len(strs[0])
        # dp[j] = longest set of kept columns ending at column j, every row non-decreasing.
        dp = [1] * m
        for j in range(m):
            for i in range(j):
                if all(s[i] <= s[j] for s in strs):
                    dp[j] = max(dp[j], dp[i] + 1)
        return m - max(dp)
