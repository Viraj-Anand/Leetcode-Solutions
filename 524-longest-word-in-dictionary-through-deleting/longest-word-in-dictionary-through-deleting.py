class Solution:
    def findLongestWord(self, s: str, dictionary: List[str]) -> str:
        best = ""
        for w in dictionary:
            # cheap prune: only words that beat the current best can matter
            if len(w) < len(best) or (len(w) == len(best) and w >= best):
                continue
            it = iter(s)
            if all(c in it for c in w):  # w is a subsequence of s
                best = w
        return best
