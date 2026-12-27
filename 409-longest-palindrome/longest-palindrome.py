from collections import Counter


class Solution:
    def longestPalindrome(self, s: str) -> int:
        # every pair of equal letters goes on both sides; one leftover letter may sit in the middle
        length = 0
        has_odd = False
        for c in Counter(s).values():
            length += c - (c % 2)
            if c % 2:
                has_odd = True
        return length + (1 if has_odd else 0)
