class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        # Each land cell adds 4 edges; every shared edge between two land cells removes 2. O(rows * cols).
        perimeter = 0
        for r, row in enumerate(grid):
            for c, cell in enumerate(row):
                if cell == 1:
                    perimeter += 4
                    if r > 0 and grid[r - 1][c] == 1:
                        perimeter -= 2
                    if c > 0 and row[c - 1] == 1:
                        perimeter -= 2
        return perimeter
