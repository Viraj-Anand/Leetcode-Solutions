from collections import defaultdict
from typing import List


class Solution:
    def minAreaFreeRect(self, points: List[List[int]]) -> float:
        # Diagonals of a rectangle share a midpoint and a length, so group
        # every point pair by (sum of coordinates, squared length).
        groups = defaultdict(list)
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                key = (x1 + x2, y1 + y2, (x1 - x2) ** 2 + (y1 - y2) ** 2)
                groups[key].append((i, j))
        best = 0
        for pairs in groups.values():
            for a in range(len(pairs)):
                px, py = points[pairs[a][0]]
                for b in range(a + 1, len(pairs)):
                    rx, ry = points[pairs[b][0]]
                    sx, sy = points[pairs[b][1]]
                    # sides p->r and p->s are perpendicular; area is |cross|
                    area = abs((rx - px) * (sy - py) - (ry - py) * (sx - px))
                    if area and (best == 0 or area < best):
                        best = area
        return float(best)
