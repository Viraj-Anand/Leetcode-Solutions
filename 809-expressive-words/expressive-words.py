from itertools import groupby
from typing import List


class Solution:
    def expressiveWords(self, s: str, words: List[str]) -> int:
        def groups(t):
            return [(c, len(list(g))) for c, g in groupby(t)]

        target = groups(s)

        def stretchy(w):
            g = groups(w)
            if len(g) != len(target):
                return False
            for (c1, n1), (c2, n2) in zip(target, g):
                if c1 != c2 or n1 < n2 or (n1 != n2 and n1 < 3):
                    return False
            return True

        return sum(stretchy(w) for w in words)
