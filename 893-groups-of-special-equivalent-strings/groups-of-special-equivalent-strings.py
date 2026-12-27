from typing import List


class Solution:
    def numSpecialEquivGroups(self, words: List[str]) -> int:
        # Swaps only within even indices or within odd indices, so a canonical
        # form is (sorted even-index chars, sorted odd-index chars).
        return len({"".join(sorted(w[0::2])) + "|" + "".join(sorted(w[1::2])) for w in words})
