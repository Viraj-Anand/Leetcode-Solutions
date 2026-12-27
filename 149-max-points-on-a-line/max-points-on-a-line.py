from math import gcd
from typing import List


class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        if n <= 2:
            return n
        best = 0
        for i in range(n):
            xi, yi = points[i]
            slopes = {}
            for j in range(i + 1, n):
                dx, dy = points[j][0] - xi, points[j][1] - yi
                g = gcd(dx, dy)
                dx, dy = dx // g, dy // g
                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = -dx, -dy
                slopes[(dx, dy)] = slopes.get((dx, dy), 0) + 1
            if slopes:
                best = max(best, max(slopes.values()) + 1)
        return best
