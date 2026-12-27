from typing import List


class Solution:
    def minPatches(self, nums: List[int], n: int) -> int:
        reach = 1  # every value in [1, reach) is formable
        i = patches = 0
        while reach <= n:
            if i < len(nums) and nums[i] <= reach:
                reach += nums[i]
                i += 1
            else:
                reach += reach  # patch `reach`
                patches += 1
        return patches
