import re
from collections import Counter
from typing import List


class Solution:
    def mostCommonWord(self, paragraph: str, banned: List[str]) -> str:
        skip = set(banned)
        counts = Counter(w for w in re.findall(r"[a-z]+", paragraph.lower()) if w not in skip)
        return counts.most_common(1)[0][0]
