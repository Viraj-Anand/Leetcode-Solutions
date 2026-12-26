class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # Backtrack row by row; sets of used columns and both diagonals make each check O(1).
        res = []
        cols, diag, anti = set(), set(), set()
        placed = []  # placed[r] = column of the queen in row r

        def place(r):
            if r == n:
                res.append(["." * c + "Q" + "." * (n - c - 1) for c in placed])
                return
            for c in range(n):
                if c in cols or r - c in diag or r + c in anti:
                    continue
                cols.add(c)
                diag.add(r - c)
                anti.add(r + c)
                placed.append(c)
                place(r + 1)
                placed.pop()
                cols.remove(c)
                diag.remove(r - c)
                anti.remove(r + c)

        place(0)
        return res
