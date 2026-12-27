from typing import List


class Solution:
    def fallingSquares(self, positions: List[List[int]]) -> List[int]:
        # O(n^2): a new square rests on the tallest earlier square it overlaps (touching edges don't count).
        placed = []  # (left, right, top)
        ans = []
        best = 0
        for left, side in positions:
            right = left + side
            base = 0
            for l, r, top in placed:
                if l < right and left < r and top > base:
                    base = top
            top = base + side
            placed.append((left, right, top))
            best = max(best, top)
            ans.append(best)
        return ans
