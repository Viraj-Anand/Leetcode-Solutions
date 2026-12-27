class Solution:
    def findDiagonalOrder(self, mat: List[List[int]]) -> List[int]:
        if not mat or not mat[0]:
            return []
        m, n = len(mat), len(mat[0])
        out = []
        for d in range(m + n - 1):
            # cells on anti-diagonal d, listed top-right to bottom-left
            lo, hi = max(0, d - n + 1), min(d, m - 1)
            cells = [mat[i][d - i] for i in range(lo, hi + 1)]
            # even d goes up-right (bottom-left to top-right), so reverse
            out.extend(cells[::-1] if d % 2 == 0 else cells)
        return out
