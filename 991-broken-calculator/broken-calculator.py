class Solution:
    def brokenCalc(self, startValue: int, target: int) -> int:
        # Work backwards from target: halve when even, add one when odd.
        steps = 0
        while target > startValue:
            target = target // 2 if target % 2 == 0 else target + 1
            steps += 1
        return steps + startValue - target  # remaining gap is closed by decrements
