import heapq
from collections import Counter


class Solution:
    def reorganizeString(self, s: str) -> str:
        heap = [(-n, ch) for ch, n in Counter(s).items()]
        heapq.heapify(heap)
        out = []
        prev = (0, "")  # character held back so it is not placed twice in a row
        while heap:
            n, ch = heapq.heappop(heap)
            out.append(ch)
            if prev[0] < 0:
                heapq.heappush(heap, prev)
            prev = (n + 1, ch)
        return "".join(out) if len(out) == len(s) else ""
