from typing import List


class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        total = 0
        cur_max = cur_min = 0
        best_max = best_min = nums[0]
        for x in nums:
            total += x
            cur_max = max(cur_max + x, x)
            best_max = max(best_max, cur_max)
            cur_min = min(cur_min + x, x)
            best_min = min(best_min, cur_min)
        # If every element is negative, total - best_min would be an empty subarray.
        if best_max < 0:
            return best_max
        return max(best_max, total - best_min)
