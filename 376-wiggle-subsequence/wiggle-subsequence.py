from typing import List


class Solution:
    def wiggleMaxLength(self, nums: List[int]) -> int:
        if not nums:
            return 0
        up = down = 1  # best length ending with a rise / a fall
        for prev, cur in zip(nums, nums[1:]):
            if cur > prev:
                up = down + 1
            elif cur < prev:
                down = up + 1
        return max(up, down)
