from typing import List


class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        # Bottom-up DP in O(n) extra space; the input is not modified.
        dp = triangle[-1][:]
        for row in range(len(triangle) - 2, -1, -1):
            for i in range(row + 1):
                dp[i] = triangle[row][i] + min(dp[i], dp[i + 1])
        return dp[0]
