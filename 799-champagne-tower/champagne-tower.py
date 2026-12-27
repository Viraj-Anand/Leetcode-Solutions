class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        row = [float(poured)]  # amount flowing into each glass of the current row
        for _ in range(query_row):
            nxt = [0.0] * (len(row) + 1)
            for j, amount in enumerate(row):
                overflow = (amount - 1) / 2
                if overflow > 0:
                    nxt[j] += overflow
                    nxt[j + 1] += overflow
            row = nxt
        return min(1.0, row[query_glass])
