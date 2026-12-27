class Solution:
    def superpalindromesInRange(self, left: str, right: str) -> int:
        lo, hi = int(left), int(right)
        count = 0

        def is_pal(n):
            s = str(n)
            return s == s[::-1]

        # root r with r*r <= 1e18 means r < 1e9; r is a palindrome built from a half of at most 5 digits.
        for half in range(1, 100000):
            s = str(half)
            for root_str in (s + s[::-1], s + s[-2::-1]):
                sq = int(root_str) ** 2
                if sq > hi:
                    continue
                if sq >= lo and is_pal(sq):
                    count += 1
        return count
