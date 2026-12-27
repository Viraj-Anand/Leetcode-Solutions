from typing import List


class Solution:
    def longestWord(self, words: List[str]) -> str:
        # sorted order guarantees a word's prefix is decided before the word itself,
        # and among equal lengths the lexicographically smaller word comes first
        built = {""}
        best = ""
        for w in sorted(words):
            if w[:-1] in built:
                built.add(w)
                if len(w) > len(best):
                    best = w
        return best
