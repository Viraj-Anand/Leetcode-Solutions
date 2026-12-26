from collections import Counter


class Solution:
    def firstUniqChar(self, s: str) -> int:
        # Count every character, then return the first index whose count is 1: O(n) time.
        counts = Counter(s)
        for i, ch in enumerate(s):
            if counts[ch] == 1:
                return i
        return -1
