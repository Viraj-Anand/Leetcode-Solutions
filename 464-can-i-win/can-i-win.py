class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:
        n = maxChoosableInteger
        if desiredTotal <= 0:
            return True
        if n * (n + 1) // 2 < desiredTotal:
            return False
        memo = {}  # bitmask of used numbers -> can the player to move win?

        def win(used, remaining):
            if used in memo:
                return memo[used]
            res = False
            for i in range(n):
                bit = 1 << i
                if used & bit:
                    continue
                if i + 1 >= remaining or not win(used | bit, remaining - i - 1):
                    res = True
                    break
            memo[used] = res
            return res

        return win(0, desiredTotal)
