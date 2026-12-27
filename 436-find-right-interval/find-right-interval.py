from bisect import bisect_left
from typing import List


class Solution:
    def findRightInterval(self, intervals: List[List[int]]) -> List[int]:
        starts = sorted((s, i) for i, (s, _) in enumerate(intervals))
        keys = [s for s, _ in starts]
        res = []
        for _, end in intervals:
            k = bisect_left(keys, end)
            res.append(starts[k][1] if k < len(starts) else -1)
        return res
