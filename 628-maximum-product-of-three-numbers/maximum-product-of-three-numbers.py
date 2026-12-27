from typing import List


class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums = sorted(nums)
        # Either the three largest, or the two most negative times the largest.
        return max(nums[-1] * nums[-2] * nums[-3], nums[0] * nums[1] * nums[-1])
