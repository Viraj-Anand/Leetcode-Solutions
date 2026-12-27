from typing import List


class Solution:
    def isRectangleCover(self, rectangles: List[List[int]]) -> bool:
        corners = set()
        area = 0
        x1 = y1 = float("inf")
        x2 = y2 = float("-inf")
        for a, b, c, d in rectangles:
            x1, y1, x2, y2 = min(x1, a), min(y1, b), max(x2, c), max(y2, d)
            area += (c - a) * (d - b)
            for p in ((a, b), (a, d), (c, b), (c, d)):
                corners ^= {p}  # a corner shared by an even number of rectangles cancels
        outer = {(x1, y1), (x1, y2), (x2, y1), (x2, y2)}
        return corners == outer and area == (x2 - x1) * (y2 - y1)
