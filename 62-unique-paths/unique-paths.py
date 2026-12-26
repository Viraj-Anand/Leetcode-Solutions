class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        row = [1] * n  # one way to reach every cell of the first row
        for _ in range(1, m):
            for j in range(1, n):
                row[j] += row[j - 1]  # from above (old row[j]) + from the left
        return row[-1]
