class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        # Backtracking with increasing choices; stop early when too few numbers remain.
        res, cur = [], []

        def go(start):
            if len(cur) == k:
                res.append(cur[:])
                return
            for x in range(start, n - (k - len(cur)) + 2):
                cur.append(x)
                go(x + 1)
                cur.pop()

        go(1)
        return res
