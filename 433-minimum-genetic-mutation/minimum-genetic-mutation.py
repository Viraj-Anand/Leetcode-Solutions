from collections import deque
from typing import List


class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        # BFS over genes; each step changes exactly one character and must land in the bank.
        # O(|bank| * 8 * 4) time: every gene is expanded once.
        if startGene == endGene:
            return 0
        valid = set(bank)
        if endGene not in valid:
            return -1
        seen = {startGene}
        queue = deque([(startGene, 0)])
        while queue:
            gene, steps = queue.popleft()
            for i in range(len(gene)):
                for c in "ACGT":
                    if c == gene[i]:
                        continue
                    nxt = gene[:i] + c + gene[i + 1:]
                    if nxt == endGene:
                        return steps + 1
                    if nxt in valid and nxt not in seen:
                        seen.add(nxt)
                        queue.append((nxt, steps + 1))
        return -1
