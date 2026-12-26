from collections import defaultdict
from typing import List


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        ways = {0: 1}  # reachable sum -> number of ways to reach it
        for num in nums:
            nxt = defaultdict(int)
            for total, count in ways.items():
                nxt[total + num] += count
                nxt[total - num] += count
            ways = nxt
        return ways.get(target, 0)
