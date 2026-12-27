from typing import List


class Solution:
    def countRangeSum(self, nums: List[int], lower: int, upper: int) -> int:
        # prefix sums p; count pairs i < j with lower <= p[j] - p[i] <= upper via merge sort
        p = [0]
        for x in nums:
            p.append(p[-1] + x)

        def sort_count(lo, hi):
            """Sort p[lo:hi] in place and return the number of valid pairs inside it."""
            if hi - lo <= 1:
                return 0
            mid = (lo + hi) // 2
            count = sort_count(lo, mid) + sort_count(mid, hi)
            a = b = lo
            for j in range(mid, hi):
                while a < mid and p[j] - p[a] > upper:
                    a += 1
                while b < mid and p[j] - p[b] >= lower:
                    b += 1
                count += b - a
            p[lo:hi] = sorted(p[lo:hi])  # timsort merges the two sorted runs in linear time
            return count

        return sort_count(0, len(p))
