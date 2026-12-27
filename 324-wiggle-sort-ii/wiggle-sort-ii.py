from typing import List


class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        """Do not return anything, modify nums in-place instead."""
        s = sorted(nums)
        half = (len(s) + 1) // 2
        # small half into even slots, large half into odd slots, both reversed so equal values stay apart
        nums[::2] = s[:half][::-1]
        nums[1::2] = s[half:][::-1]
