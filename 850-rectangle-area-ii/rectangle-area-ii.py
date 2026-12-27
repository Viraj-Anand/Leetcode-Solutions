from typing import List


class Solution:
    def rectangleArea(self, rectangles: List[List[int]]) -> int:
        MOD = 10**9 + 7
        xs = sorted({x for r in rectangles for x in (r[0], r[2])})
        total = 0
        # Sweep over vertical slabs; in each, merge the y-intervals of rectangles spanning it.
        for x1, x2 in zip(xs, xs[1:]):
            spans = sorted((r[1], r[3]) for r in rectangles if r[0] <= x1 and r[2] >= x2)
            covered = 0
            cur_lo = cur_hi = -1
            for lo, hi in spans:
                if lo > cur_hi:
                    covered += cur_hi - cur_lo if cur_hi > cur_lo else 0
                    cur_lo, cur_hi = lo, hi
                else:
                    cur_hi = max(cur_hi, hi)
            covered += cur_hi - cur_lo if cur_hi > cur_lo else 0
            total += covered * (x2 - x1)
        return total % MOD
