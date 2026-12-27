from typing import List


class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        # The graph is a DAG, so plain backtracking from 0 needs no visited set.
        target = len(graph) - 1
        res = []
        path = [0]

        def dfs(u):
            if u == target:
                res.append(path[:])
                return
            for v in graph[u]:
                path.append(v)
                dfs(v)
                path.pop()

        dfs(0)
        return res
