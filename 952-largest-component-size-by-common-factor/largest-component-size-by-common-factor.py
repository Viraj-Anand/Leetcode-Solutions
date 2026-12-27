from collections import Counter
from typing import List


class Solution:
    def largestComponentSize(self, nums: List[int]) -> int:
        # Union every number with each of its prime factors, then count roots.
        parent = {}

        def find(x):
            parent.setdefault(x, x)
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for n in nums:
            m, p = n, 2
            while p * p <= m:
                if m % p == 0:
                    parent[find(n)] = find(p)
                    while m % p == 0:
                        m //= p
                p += 1
            if m > 1:
                parent[find(n)] = find(m)
        return max(Counter(find(n) for n in nums).values())
