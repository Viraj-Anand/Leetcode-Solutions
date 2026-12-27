from typing import List


class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        # Backtracking over the length (1-3) of each of the four parts.
        res = []
        parts = []

        def go(i):
            left = 4 - len(parts)
            if left == 0:
                if i == len(s):
                    res.append(".".join(parts))
                return
            remaining = len(s) - i
            if remaining < left or remaining > 3 * left:
                return
            for size in (1, 2, 3):
                seg = s[i:i + size]
                if len(seg) < size or (size > 1 and seg[0] == "0") or int(seg) > 255:
                    continue
                parts.append(seg)
                go(i + size)
                parts.pop()

        go(0)
        return res
