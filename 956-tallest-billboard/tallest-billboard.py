from typing import List


class Solution:
    def tallestBillboard(self, rods: List[int]) -> int:
        # dp[diff] = tallest shorter-support height achievable with height difference diff.
        dp = {0: 0}
        for r in rods:
            nxt = dict(dp)
            for d, shorter in dp.items():
                # add to the taller side
                nd = d + r
                nxt[nd] = max(nxt.get(nd, 0), shorter)
                # add to the shorter side
                nd = abs(d - r)
                ns = shorter + min(d, r)
                nxt[nd] = max(nxt.get(nd, 0), ns)
            dp = nxt
        return dp[0]
