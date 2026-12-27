from typing import List


class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # Binary search the capacity: it must fit the heaviest package and
        # never needs to exceed the total weight.
        lo, hi = max(weights), sum(weights)
        while lo < hi:
            cap = (lo + hi) // 2
            needed, load = 1, 0
            for w in weights:
                if load + w > cap:
                    needed += 1
                    load = 0
                load += w
            if needed <= days:
                hi = cap
            else:
                lo = cap + 1
        return lo
