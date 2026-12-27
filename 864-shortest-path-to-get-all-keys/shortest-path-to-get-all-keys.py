from collections import deque


class Solution:
    def shortestPathAllKeys(self, grid: List[str]) -> int:
        # BFS over (row, col, keys bitmask).
        m, n = len(grid), len(grid[0])
        total = 0
        start = None
        for i in range(m):
            for j in range(n):
                c = grid[i][j]
                if c == '@':
                    start = (i, j)
                elif c.islower():
                    total |= 1 << (ord(c) - 97)
        seen = {(start[0], start[1], 0)}
        q = deque([(start[0], start[1], 0, 0)])
        while q:
            i, j, keys, d = q.popleft()
            if keys == total:
                return d
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                x, y = i + di, j + dj
                if not (0 <= x < m and 0 <= y < n):
                    continue
                c = grid[x][y]
                if c == '#':
                    continue
                nk = keys
                if c.islower():
                    nk |= 1 << (ord(c) - 97)
                elif c.isupper() and not keys >> (ord(c) - 65) & 1:
                    continue
                if (x, y, nk) not in seen:
                    seen.add((x, y, nk))
                    q.append((x, y, nk, d + 1))
        return -1
