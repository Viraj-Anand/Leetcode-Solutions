class Solution:
    def findPaths(self, m: int, n: int, maxMove: int, startRow: int, startColumn: int) -> int:
        MOD = 10**9 + 7
        # cur[r][c] = number of ways to be at (r, c) after the moves made so far.
        cur = [[0] * n for _ in range(m)]
        cur[startRow][startColumn] = 1
        total = 0
        for _ in range(maxMove):
            nxt = [[0] * n for _ in range(m)]
            for r in range(m):
                for c in range(n):
                    ways = cur[r][c]
                    if not ways:
                        continue
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < m and 0 <= nc < n:
                            nxt[nr][nc] = (nxt[nr][nc] + ways) % MOD
                        else:
                            total = (total + ways) % MOD
            cur = nxt
        return total
