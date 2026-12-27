from typing import List


class Solution:
    def findAndReplacePattern(self, words: List[str], pattern: str) -> List[str]:
        # A word matches iff there is a bijection between its letters and the
        # pattern's letters; check both directions.
        def matches(word):
            w2p, p2w = {}, {}
            for w, p in zip(word, pattern):
                if w2p.setdefault(w, p) != p or p2w.setdefault(p, w) != w:
                    return False
            return True

        return [w for w in words if matches(w)]
