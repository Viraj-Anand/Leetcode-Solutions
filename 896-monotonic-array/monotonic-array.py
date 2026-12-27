from typing import List


class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        inc = dec = True
        for a, b in zip(nums, nums[1:]):
            if a < b:
                dec = False
            elif a > b:
                inc = False
        return inc or dec
