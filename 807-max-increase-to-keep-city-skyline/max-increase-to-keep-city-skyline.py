from typing import List


class Solution:
    def maxIncreaseKeepingSkyline(self, grid: List[List[int]]) -> int:
        row_max = [max(r) for r in grid]
        col_max = [max(c) for c in zip(*grid)]
        # each building can grow to the lower of its row and column maxima
        return sum(min(row_max[i], col_max[j]) - h
                   for i, r in enumerate(grid) for j, h in enumerate(r))
