from typing import List


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Binary search the speed; hours needed is non-increasing in speed.
        lo, hi = 1, max(piles)
        while lo < hi:
            mid = (lo + hi) // 2
            if sum((p + mid - 1) // mid for p in piles) <= h:
                hi = mid
            else:
                lo = mid + 1
        return lo
