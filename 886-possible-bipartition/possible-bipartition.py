class Solution:
    def possibleBipartition(self, n: int, dislikes: List[List[int]]) -> bool:
        graph = [[] for _ in range(n + 1)]
        for a, b in dislikes:
            graph[a].append(b)
            graph[b].append(a)
        color = [0] * (n + 1)  # 0 = unvisited, otherwise 1 or -1
        for start in range(1, n + 1):
            if color[start]:
                continue
            color[start] = 1
            stack = [start]
            while stack:
                u = stack.pop()
                for v in graph[u]:
                    if color[v] == color[u]:
                        return False
                    if not color[v]:
                        color[v] = -color[u]
                        stack.append(v)
        return True
