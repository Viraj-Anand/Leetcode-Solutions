from typing import List


class Solution:
    def maxCount(self, m: int, n: int, ops: List[List[int]]) -> int:
        # the maxima are the cells covered by every op: the smallest a times the smallest b
        for a, b in ops:
            m = min(m, a)
            n = min(n, b)
        return m * n
