from typing import List


class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            mid -= mid & 1  # align to the even index of its pair
            if nums[mid] == nums[mid + 1]:
                lo = mid + 2  # pairs intact up to here: single is to the right
            else:
                hi = mid
        return nums[lo]
