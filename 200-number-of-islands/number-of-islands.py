from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        m = len(grid)
        n = len(grid[0])
        seen = set()
        count = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] != '1' or (i, j) in seen:
                    continue
                # New island: flood-fill it with an explicit stack. A recursive
                # DFS could hit the recursion limit on a 300x300 all-land grid.
                count += 1
                seen.add((i, j))
                stack = [(i, j)]
                while stack:
                    r, c = stack.pop()
                    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                        if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == '1' and (nr, nc) not in seen:
                            seen.add((nr, nc))
                            stack.append((nr, nc))
        return count
