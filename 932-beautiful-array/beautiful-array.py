class Solution:
    def beautifulArray(self, n: int) -> List[int]:
        # odds and evens kept apart: an odd + an even sum is never twice an integer
        res = [1]
        while len(res) < n:
            res = [2 * x - 1 for x in res if 2 * x - 1 <= n] + [2 * x for x in res if 2 * x <= n]
        return res
