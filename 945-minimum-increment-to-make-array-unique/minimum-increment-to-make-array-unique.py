from typing import List


class Solution:
    def minIncrementForUnique(self, nums: List[int]) -> int:
        moves = 0
        nxt = None  # smallest value the next element may take
        for x in sorted(nums):
            if nxt is not None and x < nxt:
                moves += nxt - x
                x = nxt
            nxt = x + 1
        return moves
