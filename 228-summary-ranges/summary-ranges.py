from typing import List


class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        res = []
        i = 0
        while i < len(nums):
            start = i
            while i + 1 < len(nums) and nums[i + 1] == nums[i] + 1:
                i += 1
            res.append(str(nums[start]) if start == i else f"{nums[start]}->{nums[i]}")
            i += 1
        return res
