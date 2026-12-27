class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        # 3**19 is the largest power of three below 2**31, and 3 is prime,
        # so every power of three divides it
        return n > 0 and 3**19 % n == 0
