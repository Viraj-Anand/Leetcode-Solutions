class Solution:
    def findIntegers(self, n: int) -> int:
        # fib[i] = number of valid i-bit strings (no two adjacent ones).
        # Walk n's bits from the top; every set bit lets us place a 0 there and
        # take any valid suffix. Stop on "11" (n itself is invalid then).
        bits = n.bit_length()
        fib = [1, 2]
        for _ in range(bits):
            fib.append(fib[-1] + fib[-2])
        total = 0
        prev = 0
        for i in range(bits - 1, -1, -1):
            if n >> i & 1:
                total += fib[i]
                if prev:
                    return total
                prev = 1
            else:
                prev = 0
        return total + 1
