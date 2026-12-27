from typing import List


class Solution:
    def fairCandySwap(self, aliceSizes: List[int], bobSizes: List[int]) -> List[int]:
        # Swapping a for b must equalize totals: sumA - a + b == sumB - b + a
        # => b = a + (sumB - sumA) / 2.
        diff = (sum(bobSizes) - sum(aliceSizes)) // 2
        bob = set(bobSizes)
        for a in aliceSizes:
            if a + diff in bob:
                return [a, a + diff]
        return []
