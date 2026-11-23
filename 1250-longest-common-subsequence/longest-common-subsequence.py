class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # Bottom-up DP with two rolling rows: O(m*n) time, O(n) space, no recursion.
        n = len(text2)
        prev = [0] * (n + 1)
        for ch1 in text1:
            curr = [0] * (n + 1)
            for j in range(1, n + 1):
                if ch1 == text2[j - 1]:
                    curr[j] = prev[j - 1] + 1
                else:
                    curr[j] = max(prev[j], curr[j - 1])
            prev = curr
        return prev[n]
