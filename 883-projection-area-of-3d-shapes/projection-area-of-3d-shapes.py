class Solution:
    def projectionArea(self, grid: List[List[int]]) -> int:
        top = sum(v > 0 for row in grid for v in row)
        side = sum(max(row) for row in grid)
        front = sum(max(col) for col in zip(*grid))
        return top + side + front
