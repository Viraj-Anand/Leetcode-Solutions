class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:
        total = 1  # just 0
        ways = 9   # choices for the leading digit
        avail = 9  # digits left for the next position
        for _ in range(min(n, 10)):
            total += ways
            ways *= avail
            avail -= 1
        return total
