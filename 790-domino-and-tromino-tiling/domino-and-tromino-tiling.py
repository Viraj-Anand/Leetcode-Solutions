class Solution:
    def numTilings(self, n: int) -> int:
        MOD = 10**9 + 7
        # f(n) = 2 f(n-1) + f(n-3)
        f = [1, 1, 2]
        for i in range(3, n + 1):
            f.append((2 * f[-1] + f[-3]) % MOD)
        return f[n] % MOD
