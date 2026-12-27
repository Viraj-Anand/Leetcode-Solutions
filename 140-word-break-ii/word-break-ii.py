from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        words = set(wordDict)
        max_len = max(map(len, words), default=0)
        memo = {}

        def go(start):
            # all sentences that can be built from s[start:]
            if start == len(s):
                return [""]
            if start in memo:
                return memo[start]
            out = []
            for end in range(start + 1, min(len(s), start + max_len) + 1):
                w = s[start:end]
                if w in words:
                    for rest in go(end):
                        out.append(w + (" " + rest if rest else ""))
            memo[start] = out
            return out

        return go(0)
