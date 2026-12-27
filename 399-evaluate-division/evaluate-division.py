from typing import List


class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float],
                     queries: List[List[str]]) -> List[float]:
        # Weighted union-find: ratio[x] = x / parent[x].
        parent = {}
        ratio = {}

        def find_iter(x):
            path = []
            while parent[x] != x:
                path.append(x)
                x = parent[x]
            root = x
            # walk back from the node nearest the root so each ratio becomes x / root
            for node in reversed(path):
                p = parent[node]
                if p != root:
                    ratio[node] *= ratio[p]
                parent[node] = root
            return root

        for (a, b), v in zip(equations, values):
            for x in (a, b):
                if x not in parent:
                    parent[x] = x
                    ratio[x] = 1.0
            ra, rb = find_iter(a), find_iter(b)
            if ra != rb:
                # a/ra * ra/rb = a/b * b/rb  ->  ra/rb = v * ratio[b] / ratio[a]
                parent[ra] = rb
                ratio[ra] = v * ratio[b] / ratio[a]

        out = []
        for c, d in queries:
            if c not in parent or d not in parent or find_iter(c) != find_iter(d):
                out.append(-1.0)
            else:
                out.append(ratio[c] / ratio[d])
        return out
