import heapq
from collections import Counter
from typing import List


class Solution:
    def topKFrequentWords(self, words: List[str], k: int) -> List[str]:
        return self.topKFrequent(words, k)

    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        # Smallest (-count, word) keys are the highest counts, ties broken alphabetically.
        counts = Counter(words)
        return heapq.nsmallest(k, counts, key=lambda w: (-counts[w], w))
