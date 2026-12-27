from typing import List


class Solution:
    def palindromePairs(self, words: List[str]) -> List[List[int]]:
        index = {w: i for i, w in enumerate(words)}
        res = []
        for i, w in enumerate(words):
            for cut in range(len(w) + 1):
                pre, suf = w[:cut], w[cut:]
                if pre == pre[::-1]:  # reversed suffix goes in front of w
                    j = index.get(suf[::-1])
                    if j is not None and j != i:
                        res.append([j, i])
                # cut == len(w) would repeat the pair found above when suf is empty
                if suf and suf == suf[::-1]:  # reversed prefix goes behind w
                    j = index.get(pre[::-1])
                    if j is not None and j != i:
                        res.append([i, j])
        return res
