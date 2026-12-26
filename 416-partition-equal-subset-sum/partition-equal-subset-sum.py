from typing import List


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2
        # Bitset of reachable subset sums.
        reach = 1
        mask = (1 << (target + 1)) - 1
        for x in nums:
            reach |= (reach << x) & mask
        return bool(reach >> target & 1)
