class Solution:
    def countSegments(self, s: str) -> int:
        # A segment starts wherever a non-space character follows a space (or the string start).
        # O(n) time, O(1) space.
        count = 0
        for i, ch in enumerate(s):
            if ch != " " and (i == 0 or s[i - 1] == " "):
                count += 1
        return count
