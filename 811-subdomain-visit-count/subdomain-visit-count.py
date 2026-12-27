from collections import Counter
from typing import List


class Solution:
    def subdomainVisits(self, cpdomains: List[str]) -> List[str]:
        counts = Counter()
        for entry in cpdomains:
            n, domain = entry.split()
            parts = domain.split(".")
            for i in range(len(parts)):
                counts[".".join(parts[i:])] += int(n)
        return [f"{c} {d}" for d, c in counts.items()]
