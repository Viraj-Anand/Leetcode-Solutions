class Solution:
    def minimumLengthEncoding(self, words: List[str]) -> int:
        # A word that is a suffix of another word needs no encoding of its own.
        keep = set(words)
        for w in words:
            for i in range(1, len(w)):
                keep.discard(w[i:])
        return sum(len(w) + 1 for w in keep)
