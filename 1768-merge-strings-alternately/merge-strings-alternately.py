class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        out = []
        n = min(len(word1), len(word2))
        for i in range(n):
            out.append(word1[i])
            out.append(word2[i])
        out.append(word1[n:])
        out.append(word2[n:])
        return "".join(out)
