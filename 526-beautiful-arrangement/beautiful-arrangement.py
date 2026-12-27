from functools import lru_cache


class Solution:
    def countArrangement(self, n: int) -> int:
        # Fill positions n..1 (the most constrained first); mask = numbers already used.
        @lru_cache(maxsize=None)
        def go(pos: int, mask: int) -> int:
            if pos == 0:
                return 1
            total = 0
            for v in range(1, n + 1):
                if not mask >> v & 1 and (v % pos == 0 or pos % v == 0):
                    total += go(pos - 1, mask | 1 << v)
            return total

        return go(n, 0)
