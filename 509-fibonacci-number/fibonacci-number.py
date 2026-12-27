class Solution:
    def fib(self, n: int) -> int:
        # Keep only the last two values: O(n) time, O(1) space.
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a
