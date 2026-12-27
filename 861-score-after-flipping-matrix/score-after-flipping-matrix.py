class Solution:
    def matrixScore(self, grid: List[List[int]]) -> int:
        # Greedy: make every leading bit 1 by flipping rows, then flip each
        # other column whenever that yields more ones.
        m, n = len(grid), len(grid[0])
        total = m * (1 << (n - 1))
        for j in range(1, n):
            ones = sum(row[j] == row[0] for row in grid)
            total += max(ones, m - ones) * (1 << (n - 1 - j))
        return total
