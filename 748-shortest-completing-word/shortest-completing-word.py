from collections import Counter
from typing import List


class Solution:
    def shortestCompletingWord(self, licensePlate: str, words: List[str]) -> str:
        need = Counter(c.lower() for c in licensePlate if c.isalpha())
        best = None
        for w in words:
            if best is not None and len(w) >= len(best):
                continue  # strict < keeps the earliest word on ties
            have = Counter(w.lower())
            if all(have[c] >= k for c, k in need.items()):
                best = w
        return best
