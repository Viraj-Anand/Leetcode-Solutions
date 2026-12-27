class Solution:
    def atMostNGivenDigitSet(self, digits: List[str], n: int) -> int:
        s = str(n)
        k, m = len(s), len(digits)
        # all numbers shorter than n
        total = sum(m ** i for i in range(1, k))
        for i, c in enumerate(s):
            smaller = sum(d < c for d in digits)
            total += smaller * m ** (k - i - 1)
            if c not in digits:
                return total
        # every digit of n matched, so n itself is constructible
        return total + 1
