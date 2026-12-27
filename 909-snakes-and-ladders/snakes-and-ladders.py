from collections import deque


class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:
        n = len(board)

        def cell(s):
            r, c = divmod(s - 1, n)
            row = n - 1 - r
            col = c if r % 2 == 0 else n - 1 - c
            return board[row][col]

        target = n * n
        seen = {1}
        q = deque([(1, 0)])
        while q:
            s, d = q.popleft()
            if s == target:
                return d
            for nxt in range(s + 1, min(s + 6, target) + 1):
                dest = cell(nxt)
                if dest != -1:
                    nxt = dest
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, d + 1))
        return -1
