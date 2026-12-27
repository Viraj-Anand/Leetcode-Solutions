from typing import List


class Solution:
    def shortestSuperstring(self, words: List[str]) -> str:
        n = len(words)
        # overlap[i][j]: longest suffix of words[i] that is a prefix of words[j]
        overlap = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i != j:
                    for k in range(min(len(words[i]), len(words[j])), 0, -1):
                        if words[i].endswith(words[j][:k]):
                            overlap[i][j] = k
                            break
        full = 1 << n
        # dp[mask][i]: max total overlap using the words in mask, ending with word i
        dp = [[-1] * n for _ in range(full)]
        parent = [[-1] * n for _ in range(full)]
        for i in range(n):
            dp[1 << i][i] = 0
        for mask in range(full):
            for i in range(n):
                if dp[mask][i] < 0:
                    continue
                for j in range(n):
                    if mask >> j & 1:
                        continue
                    nm = mask | 1 << j
                    val = dp[mask][i] + overlap[i][j]
                    if val > dp[nm][j]:
                        dp[nm][j] = val
                        parent[nm][j] = i
        mask = full - 1
        last = max(range(n), key=lambda i: dp[mask][i])
        order = []
        while last != -1:
            order.append(last)
            mask, last = mask ^ (1 << last), parent[mask][last]
        order.reverse()
        res = words[order[0]]
        for a, b in zip(order, order[1:]):
            res += words[b][overlap[a][b]:]
        return res
