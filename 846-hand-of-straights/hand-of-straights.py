from collections import Counter
from typing import List


class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False
        count = Counter(hand)
        # Greedy: the smallest remaining card must start a group.
        for card in sorted(count):
            need = count[card]
            if need:
                for c in range(card, card + groupSize):
                    if count.get(c, 0) < need:
                        return False
                    count[c] -= need
        return True
