class Solution:
    def canWinNim(self, n: int) -> bool:
        # whoever faces a multiple of 4 loses: the opponent can always restore a multiple of 4
        return n % 4 != 0
