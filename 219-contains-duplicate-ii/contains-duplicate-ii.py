from typing import List


class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        last = {}  # value -> most recent index
        for i, num in enumerate(nums):
            j = last.get(num)
            if j is not None and i - j <= k:
                return True
            last[num] = i
        return False
