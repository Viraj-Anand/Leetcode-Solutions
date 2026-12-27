from typing import List


class Solution:
    def countBattleships(self, board: List[List[str]]) -> int:
        count = 0
        for i, row in enumerate(board):
            for j, c in enumerate(row):
                if c == "X" and (i == 0 or board[i - 1][j] != "X") and (j == 0 or row[j - 1] != "X"):
                    count += 1
        return count
