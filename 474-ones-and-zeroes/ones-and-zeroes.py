from typing import List


class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        # dp[i][j] = largest subset using at most i zeros and j ones (0/1 knapsack)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for s in strs:
            zeros = s.count("0")
            ones = len(s) - zeros
            for i in range(m, zeros - 1, -1):
                row, prev = dp[i], dp[i - zeros]
                for j in range(n, ones - 1, -1):
                    if prev[j - ones] + 1 > row[j]:
                        row[j] = prev[j - ones] + 1
        return dp[m][n]
