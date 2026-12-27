from collections import defaultdict
from typing import List


class Solution:
    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
        # dp[i][d] = number of arithmetic subsequences (length >= 2) ending at i with difference d.
        # Extending one ending at j (< i) with the same difference gives a valid length >= 3 slice.
        # O(n^2) time and space.
        n = len(nums)
        dp = [defaultdict(int) for _ in range(n)]
        total = 0
        for i in range(n):
            for j in range(i):
                d = nums[i] - nums[j]
                prev = dp[j].get(d, 0)
                total += prev
                dp[i][d] += prev + 1
        return total
