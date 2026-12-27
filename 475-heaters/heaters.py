from bisect import bisect_left
from typing import List


class Solution:
    def findRadius(self, houses: List[int], heaters: List[int]) -> int:
        heaters = sorted(heaters)
        radius = 0
        for h in houses:
            i = bisect_left(heaters, h)
            best = float("inf")
            if i < len(heaters):
                best = heaters[i] - h
            if i > 0:
                best = min(best, h - heaters[i - 1])
            radius = max(radius, best)
        return radius
