from typing import List


class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        res, path = [], []

        def dfs(start, remaining):
            if len(path) == k:
                if remaining == 0:
                    res.append(path[:])
                return
            for d in range(start, 10):
                if d > remaining:
                    break  # digits only grow, so nothing further fits
                path.append(d)
                dfs(d + 1, remaining - d)
                path.pop()

        dfs(1, n)
        return res
