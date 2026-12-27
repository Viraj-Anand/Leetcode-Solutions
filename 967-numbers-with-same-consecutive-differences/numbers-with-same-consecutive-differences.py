from typing import List


class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> List[int]:
        level = list(range(1, 10)) if n > 1 else list(range(10))
        for _ in range(n - 1):
            nxt = []
            for num in level:
                last = num % 10
                for d in {last - k, last + k}:  # set avoids duplicates when k == 0
                    if 0 <= d <= 9:
                        nxt.append(num * 10 + d)
            level = nxt
        return level
