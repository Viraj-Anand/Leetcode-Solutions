class Solution:
    def judgeCircle(self, moves: str) -> bool:
        # Back at the origin iff vertical and horizontal moves each cancel out.
        return moves.count("U") == moves.count("D") and moves.count("L") == moves.count("R")
