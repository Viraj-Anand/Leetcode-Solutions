class Solution:
    def numMagicSquaresInside(self, grid: List[List[int]]) -> int:
        def magic(r, c):
            if grid[r + 1][c + 1] != 5:  # the centre of any 3x3 magic square is 5
                return False
            vals = [grid[r + i][c + j] for i in range(3) for j in range(3)]
            if sorted(vals) != list(range(1, 10)):
                return False
            g = grid
            rows = all(sum(g[r + i][c:c + 3]) == 15 for i in range(3))
            cols = all(sum(g[r + i][c + j] for i in range(3)) == 15 for j in range(3))
            diag = (g[r][c] + g[r + 1][c + 1] + g[r + 2][c + 2] == 15
                    and g[r][c + 2] + g[r + 1][c + 1] + g[r + 2][c] == 15)
            return rows and cols and diag

        m, n = len(grid), len(grid[0])
        return sum(magic(r, c) for r in range(m - 2) for c in range(n - 2))
