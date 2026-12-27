class Solution:
    def addDigits(self, num: int) -> int:
        # digital root: num mod 9, with multiples of 9 mapping to 9 (and 0 to 0)
        if num == 0:
            return 0
        return 1 + (num - 1) % 9
