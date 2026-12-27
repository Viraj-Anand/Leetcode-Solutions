from collections import Counter


class Solution:
    def reorderedPowerOf2(self, n: int) -> bool:
        # Two numbers are digit-permutations of each other iff their digit
        # multisets match, so compare against every power of two below 10^9.
        target = Counter(str(n))
        return any(Counter(str(1 << i)) == target for i in range(30))
