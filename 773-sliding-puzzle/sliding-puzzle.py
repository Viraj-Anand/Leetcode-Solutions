from collections import deque
from typing import List


class Solution:
    def slidingPuzzle(self, board: List[List[int]]) -> int:
        # neighbours of each index in the flattened 2x3 board
        moves = [(1, 3), (0, 2, 4), (1, 5), (0, 4), (1, 3, 5), (2, 4)]
        start = "".join(str(v) for row in board for v in row)
        goal = "123450"
        seen = {start}
        q = deque([(start, 0)])
        while q:
            state, d = q.popleft()
            if state == goal:
                return d
            z = state.index("0")
            for j in moves[z]:
                s = list(state)
                s[z], s[j] = s[j], s[z]
                nxt = "".join(s)
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, d + 1))
        return -1
