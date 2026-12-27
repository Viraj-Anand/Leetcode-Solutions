class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        # Factorial number system: each leading digit fixes (n-1)! permutations. O(n^2).
        digits = [str(d) for d in range(1, n + 1)]
        fact = [1] * n
        for i in range(1, n):
            fact[i] = fact[i - 1] * i
        k -= 1
        out = []
        for i in range(n - 1, -1, -1):
            idx, k = divmod(k, fact[i])
            out.append(digits.pop(idx))
        return "".join(out)
