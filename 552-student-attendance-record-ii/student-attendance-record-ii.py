class Solution:
    def checkRecord(self, n: int) -> int:
        # dp[a][l]: records so far with a absences (0..1) and a trailing run of l lates (0..2).
        MOD = 10**9 + 7
        dp = [[1, 0, 0], [0, 0, 0]]
        for _ in range(n):
            new = [[0] * 3 for _ in range(2)]
            for a in range(2):
                for l in range(3):
                    v = dp[a][l]
                    if not v:
                        continue
                    new[a][0] = (new[a][0] + v) % MOD          # P
                    if l < 2:
                        new[a][l + 1] = (new[a][l + 1] + v) % MOD  # L
                    if a == 0:
                        new[1][0] = (new[1][0] + v) % MOD      # A
            dp = new
        return sum(sum(row) for row in dp) % MOD
