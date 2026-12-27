from typing import List


class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        # dp[c + 1] = side of the largest square whose bottom-right corner is
        # the current cell; it extends the min of its left, up and up-left squares.
        cols = len(matrix[0])
        dp = [0] * (cols + 1)
        best = 0
        for row in matrix:
            diag = 0  # dp value of the up-left cell
            for c in range(cols):
                up = dp[c + 1]
                if row[c] == "1":
                    dp[c + 1] = 1 + min(diag, up, dp[c])
                    best = max(best, dp[c + 1])
                else:
                    dp[c + 1] = 0
                diag = up
        return best * best
