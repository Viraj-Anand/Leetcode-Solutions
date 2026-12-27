class Solution:
    def findLUSlength(self, a: str, b: str) -> int:
        # If the strings differ, the longer one is not a subsequence of the other.
        return -1 if a == b else max(len(a), len(b))
