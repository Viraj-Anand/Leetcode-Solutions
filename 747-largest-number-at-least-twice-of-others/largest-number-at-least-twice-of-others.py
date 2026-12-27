from typing import List


class Solution:
    def dominantIndex(self, nums: List[int]) -> int:
        top = max(range(len(nums)), key=nums.__getitem__)
        for i, x in enumerate(nums):
            if i != top and x * 2 > nums[top]:
                return -1
        return top
