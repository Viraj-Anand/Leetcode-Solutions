from collections import deque
from typing import List


class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        # Reverse the edges and peel off nodes whose out-degree drops to 0 (Kahn's algorithm).
        n = len(graph)
        out_deg = [len(g) for g in graph]
        rev = [[] for _ in range(n)]
        for u, nbrs in enumerate(graph):
            for v in nbrs:
                rev[v].append(u)
        q = deque(i for i in range(n) if out_deg[i] == 0)
        safe = [False] * n
        while q:
            v = q.popleft()
            safe[v] = True
            for u in rev[v]:
                out_deg[u] -= 1
                if out_deg[u] == 0:
                    q.append(u)
        return [i for i in range(n) if safe[i]]
