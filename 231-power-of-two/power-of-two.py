class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        # A power of two has exactly one set bit, so clearing the lowest set
        # bit (n & (n - 1)) leaves zero.
        return n > 0 and n & (n - 1) == 0
