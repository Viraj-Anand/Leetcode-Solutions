class Solution:
    def mySqrt(self, x: int) -> int:
        # Binary search for the largest r with r * r <= x.
        lo, hi = 0, x
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid * mid <= x:
                lo = mid
            else:
                hi = mid - 1
        return lo
