from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Track both the max and min product ending here: a negative can flip the min into the max.
        best = cur_max = cur_min = nums[0]
        for x in nums[1:]:
            candidates = (x, cur_max * x, cur_min * x)
            cur_max = max(candidates)
            cur_min = min(candidates)
            best = max(best, cur_max)
        return best
