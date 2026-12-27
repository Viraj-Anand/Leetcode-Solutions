from typing import List


class Solution:
    def diStringMatch(self, s: str) -> List[int]:
        lo, hi = 0, len(s)
        out = []
        for ch in s:
            if ch == "I":
                out.append(lo)
                lo += 1
            else:
                out.append(hi)
                hi -= 1
        out.append(lo)  # lo == hi here
        return out
