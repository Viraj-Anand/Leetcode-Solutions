from collections import deque
from typing import List


class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        dead = set(deadends)
        if "0000" in dead:
            return -1
        if target == "0000":
            return 0
        seen = {"0000"}
        q = deque([("0000", 0)])
        while q:
            code, d = q.popleft()
            for i in range(4):
                digit = int(code[i])
                for step in (1, -1):
                    nxt = code[:i] + str((digit + step) % 10) + code[i + 1:]
                    if nxt in seen or nxt in dead:
                        continue
                    if nxt == target:
                        return d + 1
                    seen.add(nxt)
                    q.append((nxt, d + 1))
        return -1
