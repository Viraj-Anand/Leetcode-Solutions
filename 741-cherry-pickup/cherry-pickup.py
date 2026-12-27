from typing import List


class Solution:
    def cherryPickup(self, grid: List[List[int]]) -> int:
        # Two walkers go (0,0) -> (n-1,n-1) at once; after t steps walker 1 is at (r1, t-r1), walker 2 at (r2, t-r2).
        n = len(grid)
        NEG = float("-inf")
        dp = [[NEG] * n for _ in range(n)]  # dp[r1][r2] for the current step t
        dp[0][0] = grid[0][0]
        for t in range(1, 2 * n - 1):
            new = [[NEG] * n for _ in range(n)]
            for r1 in range(max(0, t - n + 1), min(n - 1, t) + 1):
                c1 = t - r1
                if grid[r1][c1] == -1:
                    continue
                for r2 in range(r1, min(n - 1, t) + 1):
                    c2 = t - r2
                    if grid[r2][c2] == -1:
                        continue
                    best = max(dp[r1][r2],
                               dp[r1 - 1][r2] if r1 else NEG,
                               dp[r1][r2 - 1] if r2 else NEG,
                               dp[r1 - 1][r2 - 1] if r1 and r2 else NEG)
                    if best == NEG:
                        continue
                    gain = grid[r1][c1] + (grid[r2][c2] if r1 != r2 else 0)
                    new[r1][r2] = best + gain
            dp = new
        return max(0, dp[n - 1][n - 1]) if dp[n - 1][n - 1] != NEG else 0
