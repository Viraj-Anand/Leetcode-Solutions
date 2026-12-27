from functools import lru_cache
from itertools import product


class Solution:
    def pyramidTransition(self, bottom: str, allowed: List[str]) -> bool:
        tops = {}
        for t in allowed:
            tops.setdefault(t[:2], []).append(t[2])

        @lru_cache(maxsize=None)
        def build(row):
            if len(row) == 1:
                return True
            options = []
            for i in range(len(row) - 1):
                c = tops.get(row[i:i + 2])
                if not c:
                    return False
                options.append(c)
            return any(build("".join(nxt)) for nxt in product(*options))

        return build(bottom)
