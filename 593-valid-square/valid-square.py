from typing import List


class Solution:
    def validSquare(self, p1: List[int], p2: List[int], p3: List[int], p4: List[int]) -> bool:
        pts = [p1, p2, p3, p4]
        d = sorted((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
                   for i, a in enumerate(pts) for b in pts[i + 1:])
        # a square has 4 equal sides, 2 equal (longer) diagonals, and side > 0
        return d[0] > 0 and d[0] == d[3] and d[4] == d[5] and d[4] == 2 * d[0]
