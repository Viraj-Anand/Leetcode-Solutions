from typing import List


class Solution:
    def numSubarrayBoundedMax(self, nums: List[int], left: int, right: int) -> int:
        res = 0
        last_bad = -1   # index of the latest element > right
        last_good = -1  # index of the latest element in [left, right]
        for i, v in enumerate(nums):
            if v > right:
                last_bad = i
                last_good = -1
            elif v >= left:
                last_good = i
            if last_good != -1:
                res += last_good - last_bad
        return res
