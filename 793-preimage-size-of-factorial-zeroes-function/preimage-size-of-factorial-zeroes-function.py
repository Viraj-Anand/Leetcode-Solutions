class Solution:
    def preimageSizeFZF(self, k: int) -> int:
        def zeros(x):
            count = 0
            while x:
                x //= 5
                count += x
            return count

        # zeros() is non-decreasing, so the answer is 0 or 5: find the first x with zeros(x) >= k.
        lo, hi = 0, 5 * (k + 1)
        while lo < hi:
            mid = (lo + hi) // 2
            if zeros(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return 5 if zeros(lo) == k else 0
