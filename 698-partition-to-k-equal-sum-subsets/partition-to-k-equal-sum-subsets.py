from typing import List


class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if total % k:
            return False
        target = total // k
        if max(nums) > target:
            return False
        n = len(nums)
        # fill[mask] = sum of the partly filled bucket after using the items in mask (-1 = unreachable).
        fill = [-1] * (1 << n)
        fill[0] = 0
        for mask in range(1 << n):
            if fill[mask] < 0:
                continue
            for i in range(n):
                if mask >> i & 1:
                    continue
                s = fill[mask] + nums[i]
                if s <= target:
                    fill[mask | 1 << i] = s % target
        return fill[-1] == 0
