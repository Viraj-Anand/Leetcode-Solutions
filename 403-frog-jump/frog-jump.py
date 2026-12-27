from typing import List


class Solution:
    def canCross(self, stones: List[int]) -> bool:
        if len(stones) < 2 or stones[1] != 1:
            return False
        jumps = {s: set() for s in stones}  # stone -> jump sizes that can land on it
        jumps[0].add(0)
        for s in stones:
            for k in jumps[s]:
                for step in (k - 1, k, k + 1):
                    if step > 0 and s + step in jumps:
                        jumps[s + step].add(step)
        return bool(jumps[stones[-1]])
