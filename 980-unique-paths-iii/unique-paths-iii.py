from typing import List


class Solution:
    def uniquePathsIII(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        free = 0
        start = (0, 0)
        for i in range(m):
            for j in range(n):
                if grid[i][j] != -1:
                    free += 1  # count every walkable square, including start and end
                if grid[i][j] == 1:
                    start = (i, j)

        def dfs(i: int, j: int, left: int) -> int:
            if grid[i][j] == 2:
                return 1 if left == 1 else 0  # must have visited every square
            saved = grid[i][j]
            grid[i][j] = -1  # mark visited
            total = 0
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                x, y = i + di, j + dj
                if 0 <= x < m and 0 <= y < n and grid[x][y] != -1:
                    total += dfs(x, y, left - 1)
            grid[i][j] = saved
            return total

        return dfs(start[0], start[1], free)
