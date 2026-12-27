from math import gcd


class Solution:
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:
        # Binary search x; count of magical numbers <= x by inclusion-exclusion.
        l = a * b // gcd(a, b)
        lo, hi = min(a, b), n * min(a, b)
        while lo < hi:
            mid = (lo + hi) // 2
            if mid // a + mid // b - mid // l >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo % (10**9 + 7)
