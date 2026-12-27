from typing import List


class Solution:
    def validTicTacToe(self, board: List[str]) -> bool:
        x = sum(row.count("X") for row in board)
        o = sum(row.count("O") for row in board)
        if o > x or x > o + 1:
            return False

        lines = [list(r) for r in board]
        lines += [[board[r][c] for r in range(3)] for c in range(3)]
        lines.append([board[i][i] for i in range(3)])
        lines.append([board[i][2 - i] for i in range(3)])

        def wins(p):
            return any(line == [p] * 3 for line in lines)

        # X moves first: if X won it must have made the last move, and O's win needs equal counts.
        if wins("X") and x != o + 1:
            return False
        if wins("O") and x != o:
            return False
        return True
