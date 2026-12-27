class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        # n ^ (n >> 1) is all ones exactly when the bits alternate.
        x = n ^ (n >> 1)
        return x & (x + 1) == 0
