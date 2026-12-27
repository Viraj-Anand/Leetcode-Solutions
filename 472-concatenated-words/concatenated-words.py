from typing import List


class Solution:
    def findAllConcatenatedWordsInADict(self, words: List[str]) -> List[str]:
        seen = set()
        res = []
        # shortest first: a word can only be built from shorter words
        for w in sorted(set(words), key=len):
            if w and self._can_form(w, seen):
                res.append(w)
            seen.add(w)
        return res

    @staticmethod
    def _can_form(w, seen):
        if not seen:
            return False
        n = len(w)
        dp = [False] * (n + 1)
        dp[0] = True
        for i in range(1, n + 1):
            for j in range(i):
                if dp[j] and w[j:i] in seen:
                    dp[i] = True
                    break
        return dp[n]
