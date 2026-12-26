from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]

        def line(arr: List[int]) -> int:
            prev = cur = 0
            for x in arr:
                prev, cur = cur, max(cur, prev + x)
            return cur

        # The first and last houses are adjacent: skip one of them.
        return max(line(nums[1:]), line(nums[:-1]))
