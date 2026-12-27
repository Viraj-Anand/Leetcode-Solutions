import heapq
from typing import List


class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        # Greedy: always take the most profitable project we can currently afford.
        # Sort projects by required capital; move newly affordable ones into a
        # max-heap of profits. O(n log n).
        projects = sorted(zip(capital, profits))
        heap, i, n = [], 0, len(projects)
        for _ in range(k):
            while i < n and projects[i][0] <= w:
                heapq.heappush(heap, -projects[i][1])
                i += 1
            if not heap:
                break
            w -= heapq.heappop(heap)
        return w
