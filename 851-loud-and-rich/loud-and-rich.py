from collections import defaultdict
from typing import List


class Solution:
    def loudAndRich(self, richer: List[List[int]], quiet: List[int]) -> List[int]:
        n = len(quiet)
        richer_than = defaultdict(list)  # richer_than[b] = people directly richer than b
        for a, b in richer:
            richer_than[b].append(a)
        ans = [-1] * n

        def dfs(x):
            if ans[x] == -1:
                ans[x] = x
                for y in richer_than[x]:
                    cand = dfs(y)
                    if quiet[cand] < quiet[ans[x]]:
                        ans[x] = cand
            return ans[x]

        return [dfs(x) for x in range(n)]
