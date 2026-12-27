from typing import List


class Solution:
    def surfaceArea(self, grid: List[List[int]]) -> int:
        # Each non-empty tower has 2 faces (top+bottom) plus 4 side faces per
        # cube; subtract the 2*min overlap with the neighbour above and left.
        n = len(grid)
        area = 0
        for i in range(n):
            for j in range(n):
                v = grid[i][j]
                if v:
                    area += 4 * v + 2
                if i:
                    area -= 2 * min(v, grid[i - 1][j])
                if j:
                    area -= 2 * min(v, grid[i][j - 1])
        return area
