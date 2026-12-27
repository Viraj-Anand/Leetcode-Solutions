from typing import List


class Solution:
    def xorGame(self, nums: List[int]) -> bool:
        # Alice wins at once if the xor is 0. With an even count she always wins: if the xor x is non-zero,
        # some number differs from x, and removing a suitable one never leaves xor 0 (a known result).
        # With an odd count and a non-zero xor she loses.
        x = 0
        for v in nums:
            x ^= v
        return x == 0 or len(nums) % 2 == 0
