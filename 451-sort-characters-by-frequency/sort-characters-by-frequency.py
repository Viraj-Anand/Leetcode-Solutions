from collections import Counter


class Solution:
    def frequencySort(self, s: str) -> str:
        # Count characters, then emit each one repeated by its count, most frequent first. O(n log k) time.
        return "".join(ch * n for ch, n in Counter(s).most_common())
