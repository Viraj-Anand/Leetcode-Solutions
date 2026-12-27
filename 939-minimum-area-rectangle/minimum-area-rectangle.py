from typing import List


class Solution:
    def minAreaRect(self, points: List[List[int]]) -> int:
        seen = set()
        best = float("inf")
        for x1, y1 in points:
            # (x1, y1) is the top-right corner; try every earlier point as the opposite corner
            for x2, y2 in seen:
                if x1 != x2 and y1 != y2 and (x1, y2) in seen and (x2, y1) in seen:
                    best = min(best, abs(x1 - x2) * abs(y1 - y2))
            seen.add((x1, y1))
        return 0 if best == float("inf") else best
