from typing import List


class Solution:
    def maxProduct(self, words: List[str]) -> int:
        # one bitmask of letters per word; keep only the longest word per mask
        best = {}
        for w in words:
            mask = 0
            for c in w:
                mask |= 1 << (ord(c) - 97)
            if len(w) > best.get(mask, 0):
                best[mask] = len(w)
        items = list(best.items())
        ans = 0
        for i in range(len(items)):
            m1, l1 = items[i]
            for j in range(i + 1, len(items)):
                m2, l2 = items[j]
                if m1 & m2 == 0 and l1 * l2 > ans:
                    ans = l1 * l2
        return ans
