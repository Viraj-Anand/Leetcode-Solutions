from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # XOR cancels every pair of equal values, leaving the unpaired one.
        res = 0
        for num in nums:
            res ^= num
        return res
