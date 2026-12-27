from collections import deque
from typing import List


class Solution:
    def shortestPathLength(self, graph: List[List[int]]) -> int:
        n = len(graph)
        full = (1 << n) - 1
        # Multi-source BFS over states (node, visited-mask).
        queue = deque((i, 1 << i) for i in range(n))
        seen = set(queue)
        steps = 0
        while queue:
            for _ in range(len(queue)):
                node, mask = queue.popleft()
                if mask == full:
                    return steps
                for nxt in graph[node]:
                    state = (nxt, mask | (1 << nxt))
                    if state not in seen:
                        seen.add(state)
                        queue.append(state)
            steps += 1
        return 0
