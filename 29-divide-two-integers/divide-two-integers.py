class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MAX, INT_MIN = 2**31 - 1, -(2**31)
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX
        negative = (dividend < 0) != (divisor < 0)
        a, b = abs(dividend), abs(divisor)
        quotient = 0
        # subtract the largest shifted divisor that still fits, from high bits down
        for shift in range(31, -1, -1):
            if (b << shift) <= a:
                a -= b << shift
                quotient += 1 << shift
        return -quotient if negative else quotient
