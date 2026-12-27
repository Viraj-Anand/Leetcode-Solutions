from typing import List


class Solution:
    def prisonAfterNDays(self, cells: List[int], n: int) -> List[int]:
        def step(c):
            return tuple(1 if 0 < i < 7 and c[i - 1] == c[i + 1] else 0 for i in range(8))

        cur = tuple(cells)
        seen = {}
        days = []
        day = 0
        while day < n:
            if cur in seen:
                start = seen[cur]
                period = day - start
                return list(days[start + (n - start) % period])
            seen[cur] = day
            days.append(cur)
            cur = step(cur)
            day += 1
        return list(cur)
