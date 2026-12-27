from collections import defaultdict
from typing import List


class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        n = len(ring)
        pos = defaultdict(list)
        for i, c in enumerate(ring):
            pos[c].append(i)
        # cost[i] = fewest steps so far with ring position i at 12:00 after
        # spelling the previous key character. O(len(key) * n^2) worst case.
        cost = {0: 0}
        for c in key:
            nxt = {}
            for j in pos[c]:
                nxt[j] = min(
                    v + min(abs(i - j), n - abs(i - j)) for i, v in cost.items()
                )
            cost = nxt
        return min(cost.values()) + len(key)
