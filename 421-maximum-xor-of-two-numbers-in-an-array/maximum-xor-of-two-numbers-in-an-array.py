from typing import List


class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        best = 0
        for bit in range(max(nums).bit_length() - 1, -1, -1):
            best <<= 1
            prefixes = {x >> bit for x in nums}
            candidate = best | 1
            # candidate = p1 ^ p2  <=>  candidate ^ p1 = p2
            if any(candidate ^ p in prefixes for p in prefixes):
                best = candidate
        return best
