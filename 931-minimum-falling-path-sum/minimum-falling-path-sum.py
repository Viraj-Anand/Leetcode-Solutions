class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        prev = list(matrix[0])
        n = len(matrix)
        for r in range(1, n):
            cur = []
            for c in range(n):
                best = prev[c]
                if c > 0:
                    best = min(best, prev[c - 1])
                if c < n - 1:
                    best = min(best, prev[c + 1])
                cur.append(matrix[r][c] + best)
            prev = cur
        return min(prev)
