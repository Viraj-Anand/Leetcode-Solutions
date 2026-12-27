from typing import List


class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        """Do not return anything, modify board in-place instead."""
        m, n = len(board), len(board[0])
        # bit 0 = current state, bit 1 = next state; read neighbours with & 1
        for i in range(m):
            for j in range(n):
                live = 0
                for di in (-1, 0, 1):
                    for dj in (-1, 0, 1):
                        if di == 0 and dj == 0:
                            continue
                        r, c = i + di, j + dj
                        if 0 <= r < m and 0 <= c < n:
                            live += board[r][c] & 1
                if live == 3 or (board[i][j] == 1 and live == 2):
                    board[i][j] |= 2
        for i in range(m):
            for j in range(n):
                board[i][j] >>= 1
