class Solution:
    def minSteps(self, n: int) -> int:
        # The answer is the sum of the prime factors of n (with multiplicity).
        steps, p = 0, 2
        while n > 1:
            while n % p == 0:
                steps += p
                n //= p
            p += 1
        return steps
