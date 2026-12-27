from typing import List


class Solution:
    def maxRotateFunction(self, nums: List[int]) -> int:
        n, total = len(nums), sum(nums)
        f = sum(i * v for i, v in enumerate(nums))
        best = f
        # F(k) = F(k-1) + total - n * nums[n-k]
        for k in range(1, n):
            f += total - n * nums[n - k]
            best = max(best, f)
        return best
