class Solution:
    def sumOfDistancesInTree(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        parent = [-1] * n
        order = []
        stack = [0]
        seen = [False] * n
        seen[0] = True
        while stack:
            u = stack.pop()
            order.append(u)
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    parent[v] = u
                    stack.append(v)
        size = [1] * n
        down = [0] * n
        for u in reversed(order):
            p = parent[u]
            if p >= 0:
                size[p] += size[u]
                down[p] += down[u] + size[u]
        ans = [0] * n
        ans[0] = down[0]
        for u in order[1:]:
            ans[u] = ans[parent[u]] + n - 2 * size[u]
        return ans
