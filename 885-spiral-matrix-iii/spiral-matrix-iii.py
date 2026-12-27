class Solution:
    def spiralMatrixIII(self, rows: int, cols: int, rStart: int, cStart: int) -> List[List[int]]:
        res = [[rStart, cStart]]
        r, c = rStart, cStart
        dr, dc = 0, 1  # east
        step = 1
        while len(res) < rows * cols:
            # segment lengths go 1, 1, 2, 2, 3, 3, ... turning clockwise after each
            for _ in range(2):
                for _ in range(step):
                    r, c = r + dr, c + dc
                    if 0 <= r < rows and 0 <= c < cols:
                        res.append([r, c])
                dr, dc = dc, -dr
            step += 1
        return res
