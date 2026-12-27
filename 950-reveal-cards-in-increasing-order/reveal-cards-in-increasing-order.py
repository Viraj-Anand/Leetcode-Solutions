from collections import deque
from typing import List


class Solution:
    def deckRevealedIncreasing(self, deck: List[int]) -> List[int]:
        # Simulate the reveal on positions, then drop the sorted cards into them.
        idx = deque(range(len(deck)))
        res = [0] * len(deck)
        for card in sorted(deck):
            res[idx.popleft()] = card
            if idx:
                idx.append(idx.popleft())
        return res
