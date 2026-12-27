from typing import List


class Solution:
    def findLUSlength(self, strs: List[str]) -> int:
        def is_subseq(s: str, t: str) -> bool:
            it = iter(t)
            return all(c in it for c in s)

        # The answer, if any, is one of the strings itself: try longest first.
        strs = sorted(strs, key=len, reverse=True)
        for i, s in enumerate(strs):
            if all(i == j or not is_subseq(s, t) for j, t in enumerate(strs)):
                return len(s)
        return -1
