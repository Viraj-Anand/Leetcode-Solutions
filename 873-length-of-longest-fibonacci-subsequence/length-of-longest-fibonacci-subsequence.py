from typing import List


class Solution:
    def lenLongestFibSubseq(self, arr: List[int]) -> int:
        # dp[(j, k)] = length of the longest fib-like chain ending with arr[j], arr[k].
        index = {v: i for i, v in enumerate(arr)}
        dp = {}
        best = 0
        for k in range(len(arr)):
            for j in range(k):
                i = index.get(arr[k] - arr[j], -1)
                if 0 <= i < j:
                    dp[(j, k)] = dp.get((i, j), 2) + 1
                    best = max(best, dp[(j, k)])
        return best
