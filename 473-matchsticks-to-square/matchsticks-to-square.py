from typing import List


class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        if len(matchsticks) < 4 or total % 4:
            return False
        side = total // 4
        sticks = sorted(matchsticks, reverse=True)
        if sticks[0] > side:
            return False
        sides = [0] * 4

        def place(i):
            if i == len(sticks):
                return True
            tried = set()
            for k in range(4):
                if sides[k] + sticks[i] > side or sides[k] in tried:
                    continue
                tried.add(sides[k])  # equal-length sides are interchangeable
                sides[k] += sticks[i]
                if place(i + 1):
                    return True
                sides[k] -= sticks[i]
            return False

        return place(0)
