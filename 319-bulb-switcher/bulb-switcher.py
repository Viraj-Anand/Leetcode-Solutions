import math


class Solution:
    def bulbSwitch(self, n: int) -> int:
        # bulb k is toggled once per divisor of k, so it ends on only if k is a perfect square
        return math.isqrt(n)
