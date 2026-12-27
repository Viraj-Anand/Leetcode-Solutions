class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        # Scan from the right: skip trailing spaces, then count letters. O(n) time, O(1) space.
        i = len(s) - 1
        while i >= 0 and s[i] == " ":
            i -= 1
        n = 0
        while i >= 0 and s[i] != " ":
            n += 1
            i -= 1
        return n
