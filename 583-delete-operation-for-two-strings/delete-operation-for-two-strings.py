class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # Keep the longest common subsequence; delete everything else from both words.
        if len(word2) > len(word1):
            word1, word2 = word2, word1
        prev = [0] * (len(word2) + 1)
        for a in word1:
            cur = [0] * (len(word2) + 1)
            for j, b in enumerate(word2, 1):
                cur[j] = prev[j - 1] + 1 if a == b else max(prev[j], cur[j - 1])
            prev = cur
        return len(word1) + len(word2) - 2 * prev[-1]
