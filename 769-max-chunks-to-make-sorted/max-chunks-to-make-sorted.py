class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        # A chunk can end at i exactly when the max of the prefix equals i
        # (the prefix is then a permutation of 0..i).
        chunks = 0
        hi = 0
        for i, x in enumerate(arr):
            hi = max(hi, x)
            if hi == i:
                chunks += 1
        return chunks
