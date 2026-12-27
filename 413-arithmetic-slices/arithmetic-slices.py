from typing import List


class Solution:
    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
        total = cur = 0  # cur = arithmetic slices ending at the current index
        for i in range(2, len(nums)):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                cur += 1
                total += cur
            else:
                cur = 0
        return total
