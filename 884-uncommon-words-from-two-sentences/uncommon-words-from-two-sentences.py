from collections import Counter


class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        # a word is uncommon iff it occurs exactly once across both sentences combined
        counts = Counter(s1.split()) + Counter(s2.split())
        return [w for w, c in counts.items() if c == 1]
