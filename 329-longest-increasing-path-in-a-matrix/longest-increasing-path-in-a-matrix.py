from typing import List


class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        m, n = len(matrix), len(matrix[0])
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
        # peel the DAG layer by layer (Kahn); the number of layers is the longest path.
        # Iterative, so a 200x200 snake does not hit the recursion limit.
        out_deg = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                for di, dj in dirs:
                    a, b = i + di, j + dj
                    if 0 <= a < m and 0 <= b < n and matrix[a][b] > matrix[i][j]:
                        out_deg[i][j] += 1
        layer = [(i, j) for i in range(m) for j in range(n) if out_deg[i][j] == 0]
        length = 0
        while layer:
            length += 1
            nxt = []
            for i, j in layer:
                for di, dj in dirs:
                    a, b = i + di, j + dj
                    if 0 <= a < m and 0 <= b < n and matrix[a][b] < matrix[i][j]:
                        out_deg[a][b] -= 1
                        if out_deg[a][b] == 0:
                            nxt.append((a, b))
            layer = nxt
        return length
