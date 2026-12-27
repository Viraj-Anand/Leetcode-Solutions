from collections import deque
from typing import List


class Solution:
    def updateBoard(self, board: List[List[str]], click: List[int]) -> List[List[str]]:
        r, c = click
        if board[r][c] == 'M':
            board[r][c] = 'X'
            return board
        m, n = len(board), len(board[0])
        dirs = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        board[r][c] = 'B'  # mark as revealed when enqueued so each cell is queued once
        q = deque([(r, c)])
        while q:
            x, y = q.popleft()
            nbrs = [(x + dx, y + dy) for dx, dy in dirs if 0 <= x + dx < m and 0 <= y + dy < n]
            mines = sum(board[i][j] == 'M' for i, j in nbrs)
            if mines:
                board[x][y] = str(mines)
                continue
            for i, j in nbrs:
                if board[i][j] == 'E':
                    board[i][j] = 'B'
                    q.append((i, j))
        return board
