class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Expand around every centre (odd and even length): O(n^2) time, O(1) space.
        if not s:
            return ""
        start, best = 0, 1
        for c in range(len(s)):
            for l, r in ((c, c), (c, c + 1)):
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    l -= 1
                    r += 1
                if r - l - 1 > best:
                    best = r - l - 1
                    start = l + 1
        return s[start:start + best]
