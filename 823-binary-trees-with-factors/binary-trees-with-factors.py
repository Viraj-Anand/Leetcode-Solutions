class Solution:
    def numFactoredBinaryTrees(self, arr: List[int]) -> int:
        MOD = 10**9 + 7
        arr.sort()
        dp = {}  # dp[x] = number of trees whose root is x
        for i, x in enumerate(arr):
            total = 1
            for a in arr[:i]:
                if a * a > x:
                    break
                if x % a == 0 and x // a in dp:
                    b = x // a
                    total += dp[a] * dp[b] * (1 if a == b else 2)
            dp[x] = total % MOD
        return sum(dp.values()) % MOD
