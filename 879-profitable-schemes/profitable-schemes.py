class Solution:
    def profitableSchemes(self, n: int, minProfit: int, group: List[int], profit: List[int]) -> int:
        MOD = 10**9 + 7
        # dp[m][p] = schemes using at most m members with profit >= p (profit capped at minProfit)
        dp = [[0] * (minProfit + 1) for _ in range(n + 1)]
        for m in range(n + 1):
            dp[m][0] = 1
        for g, pr in zip(group, profit):
            # iterate members downwards so each crime is used at most once (0/1 knapsack)
            for m in range(n, g - 1, -1):
                for p in range(minProfit, -1, -1):
                    dp[m][p] = (dp[m][p] + dp[m - g][max(0, p - pr)]) % MOD
        return dp[n][minProfit]
