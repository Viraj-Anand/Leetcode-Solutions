from collections import Counter
from math import isqrt
from typing import List


class Solution:
    def numSquarefulPerms(self, nums: List[int]) -> int:
        count = Counter(nums)
        n = len(nums)

        def square(a: int, b: int) -> bool:
            s = a + b
            r = isqrt(s)
            return r * r == s

        ok = {a: [b for b in count if square(a, b)] for a in count}

        def dfs(last: int, remaining: int) -> int:
            if remaining == 0:
                return 1
            total = 0
            for b in ok[last]:
                if count[b]:
                    count[b] -= 1
                    total += dfs(b, remaining - 1)
                    count[b] += 1
            return total

        # Picking distinct values (not indices) at each step avoids counting duplicates.
        res = 0
        for a in list(count):
            count[a] -= 1
            res += dfs(a, n - 1)
            count[a] += 1
        return res
