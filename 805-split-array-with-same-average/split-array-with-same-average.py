from typing import List


class Solution:
    def splitArraySameAverage(self, nums: List[int]) -> bool:
        n, total = len(nums), sum(nums)
        half = n // 2
        # A and B share the overall average, so some subset of size k (k <= n/2) has sum total * k / n
        if not any(total * k % n == 0 for k in range(1, half + 1)):
            return False
        # sums[k] = every sum reachable with exactly k chosen elements
        sums = [set() for _ in range(half + 1)]
        sums[0].add(0)
        for x in nums:
            for k in range(half, 0, -1):
                if sums[k - 1]:
                    sums[k] |= {s + x for s in sums[k - 1]}
        return any(total * k % n == 0 and total * k // n in sums[k] for k in range(1, half + 1))
