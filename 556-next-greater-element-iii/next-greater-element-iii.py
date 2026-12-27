class Solution:
    def nextGreaterElement(self, n: int) -> int:
        # Next permutation of the digits.
        d = list(str(n))
        i = len(d) - 2
        while i >= 0 and d[i] >= d[i + 1]:
            i -= 1
        if i < 0:
            return -1
        j = len(d) - 1
        while d[j] <= d[i]:
            j -= 1
        d[i], d[j] = d[j], d[i]
        d[i + 1:] = reversed(d[i + 1:])
        res = int("".join(d))
        return res if res <= 2**31 - 1 else -1
