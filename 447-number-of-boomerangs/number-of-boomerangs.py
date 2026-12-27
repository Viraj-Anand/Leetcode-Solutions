from collections import Counter
from typing import List


class Solution:
    def numberOfBoomerangs(self, points: List[List[int]]) -> int:
        # For each point as the "middle" i, group the others by squared distance; a group of size m
        # yields m * (m - 1) ordered pairs (j, k). O(n^2) time.
        total = 0
        for xi, yi in points:
            dist = Counter((xi - xj) ** 2 + (yi - yj) ** 2 for xj, yj in points)
            dist[0] -= 1  # remove the point itself (distance 0); points are distinct
            for m in dist.values():
                total += m * (m - 1)
        return total
