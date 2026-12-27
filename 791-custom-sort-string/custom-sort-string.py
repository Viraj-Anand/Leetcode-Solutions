from collections import Counter


class Solution:
    def customSortString(self, order: str, s: str) -> str:
        cnt = Counter(s)
        out = [c * cnt.pop(c) for c in order if c in cnt]
        out.extend(c * m for c, m in cnt.items())
        return "".join(out)
