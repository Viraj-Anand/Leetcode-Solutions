import heapq
from typing import List


class Solution:
    def getSkyline(self, buildings: List[List[int]]) -> List[List[int]]:
        # sweep over every x where a building starts or ends
        xs = sorted({x for l, r, _ in buildings for x in (l, r)})
        heap = []  # (-height, right edge) of buildings that have started
        res = []
        i = 0
        for x in xs:
            while i < len(buildings) and buildings[i][0] <= x:
                heapq.heappush(heap, (-buildings[i][2], buildings[i][1]))
                i += 1
            while heap and heap[0][1] <= x:  # lazily drop buildings that ended
                heapq.heappop(heap)
            h = -heap[0][0] if heap else 0
            if not res or res[-1][1] != h:
                res.append([x, h])
        return res
