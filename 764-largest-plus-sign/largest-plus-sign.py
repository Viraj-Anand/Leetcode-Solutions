class Solution:
    def orderOfLargestPlusSign(self, n: int, mines: List[List[int]]) -> int:
        banned = {(r, c) for r, c in mines}
        dp = [[n] * n for _ in range(n)]  # dp[r][c] = min arm length over 4 directions
        for r in range(n):
            run = 0
            for c in range(n):  # left to right
                run = 0 if (r, c) in banned else run + 1
                dp[r][c] = min(dp[r][c], run)
            run = 0
            for c in range(n - 1, -1, -1):  # right to left
                run = 0 if (r, c) in banned else run + 1
                dp[r][c] = min(dp[r][c], run)
        best = 0
        for c in range(n):
            run = 0
            for r in range(n):  # top to bottom
                run = 0 if (r, c) in banned else run + 1
                dp[r][c] = min(dp[r][c], run)
            run = 0
            for r in range(n - 1, -1, -1):  # bottom to top
                run = 0 if (r, c) in banned else run + 1
                dp[r][c] = min(dp[r][c], run)
                best = max(best, dp[r][c])
        return best
