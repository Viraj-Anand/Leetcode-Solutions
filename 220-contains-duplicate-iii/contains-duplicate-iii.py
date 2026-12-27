from typing import List


class Solution:
    def containsNearbyAlmostDuplicate(self, nums: List[int], indexDiff: int, valueDiff: int) -> bool:
        # Bucket sort: buckets of width valueDiff + 1 hold at most one value of the
        # current window, and only the same or adjacent buckets can contain a match.
        width = valueDiff + 1
        buckets = {}  # bucket id -> the one value of the window in it
        for i, num in enumerate(nums):
            b = num // width  # floor division keeps negatives in consistent buckets
            if b in buckets:
                return True
            if b - 1 in buckets and num - buckets[b - 1] <= valueDiff:
                return True
            if b + 1 in buckets and buckets[b + 1] - num <= valueDiff:
                return True
            buckets[b] = num
            if i >= indexDiff:  # slide the window: drop nums[i - indexDiff]
                del buckets[nums[i - indexDiff] // width]
        return False
