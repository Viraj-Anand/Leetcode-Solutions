from collections import deque
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        q = deque()
        fresh = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1
        # Work on a local visited set so the caller's grid is untouched.
        rotten = set(q)
        minutes = 0
        while q and fresh:
            for _ in range(len(q)):
                i, j = q.popleft()
                for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    a, b = i + di, j + dj
                    if 0 <= a < m and 0 <= b < n and grid[a][b] == 1 and (a, b) not in rotten:
                        rotten.add((a, b))
                        fresh -= 1
                        q.append((a, b))
            minutes += 1
        return -1 if fresh else minutes
