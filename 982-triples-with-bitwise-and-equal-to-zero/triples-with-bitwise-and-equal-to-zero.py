from collections import Counter
from typing import List


class Solution:
    def countTriplets(self, nums: List[int]) -> int:
        # Count every value of a & b over all pairs, then combine with each c.
        pairs = Counter(a & b for a in nums for b in nums)
        total = 0
        for c in nums:
            for value, count in pairs.items():
                if value & c == 0:
                    total += count
        return total
