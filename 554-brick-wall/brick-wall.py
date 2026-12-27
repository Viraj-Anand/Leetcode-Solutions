from collections import Counter
from typing import List


class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        # Count internal edge positions; the best line passes the most edges.
        edges = Counter()
        for row in wall:
            pos = 0
            for brick in row[:-1]:
                pos += brick
                edges[pos] += 1
        return len(wall) - max(edges.values(), default=0)
