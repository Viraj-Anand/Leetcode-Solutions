class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # Classic Levenshtein DP with two rolling rows: O(m*n) time, O(n) space.
        n = len(word2)
        prev = list(range(n + 1))  # turning "" into word2[:j] takes j inserts
        for i, c1 in enumerate(word1, 1):
            curr = [i] + [0] * n  # turning word1[:i] into "" takes i deletes
            for j in range(1, n + 1):
                if c1 == word2[j - 1]:
                    curr[j] = prev[j - 1]
                else:
                    # replace, delete, insert
                    curr[j] = 1 + min(prev[j - 1], prev[j], curr[j - 1])
            prev = curr
        return prev[n]
